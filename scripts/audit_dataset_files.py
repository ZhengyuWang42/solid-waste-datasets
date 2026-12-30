#!/usr/bin/env python3
"""Read-only local byte-level audit for legitimately retrieved release archives."""
import argparse
import hashlib
import json
import os
import zipfile
from collections import defaultdict
from pathlib import Path

CHUNK = 1024 * 1024

def digest(stream):
    sha = hashlib.sha256()
    size = 0
    while block := stream.read(CHUNK):
        sha.update(block)
        size += len(block)
    return sha.hexdigest(), size

def scan(root, include_zip=True):
    """Return manifest and cross-release exact matches; never extract or delete."""
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError('root must be a directory')
    records, errors = [], []
    for current, dirs, filenames in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if not (Path(current) / d).is_symlink())
        for filename in sorted(filenames):
            path = Path(current) / filename
            if path.is_symlink() or not path.is_file():
                continue
            relative = path.relative_to(root)
            release = relative.parts[0] if len(relative.parts) > 1 else '(root)'
            relative = relative.as_posix()
            try:
                with path.open('rb') as stream:
                    fingerprint, size = digest(stream)
                records.append(dict(release=release,path=relative,member=None,size_bytes=size,sha256=fingerprint))
                if include_zip and path.suffix.lower() == '.zip':
                    with zipfile.ZipFile(path) as archive:
                        for info in sorted(archive.infolist(),key=lambda z: (z.filename,z.header_offset)):
                            if info.is_dir():
                                continue
                            # ZIP entries are streamed without extraction. The file path
                            # is evidence only, including a duplicate-name member offset.
                            with archive.open(info) as stream:
                                h, member_size = digest(stream)
                            records.append(dict(release=release,path=relative,member=info.filename,member_offset=info.header_offset,size_bytes=member_size,sha256=h))
            except (OSError,RuntimeError,zipfile.BadZipFile,NotImplementedError) as exc:
                errors.append(dict(path=relative,error=str(exc)))
    by_hash = defaultdict(list)
    by_name = defaultdict(list)
    for r in records:
        by_hash[r['sha256']].append(r)
        name = (r['member'] or r['path']).replace('\\','/').rsplit('/',1)[-1].casefold()
        by_name[name].append(r)
    cross = [dict(sha256=h,files=v) for h,v in sorted(by_hash.items()) if len({r['release'] for r in v})>1]
    collisions = [dict(basename=n,files=v) for n,v in sorted(by_name.items())
                  if len({r['release'] for r in v})>1 and len({r['sha256'] for r in v})>1]
    return dict(algorithm='sha256',scope='byte equality; ZIP member bytes included; no record-level comparison',
                scanned_files=len(records),unique_hashes=len(by_hash),
                cross_release_duplicate_groups=cross,same_name_different_hash=collisions,
                errors=errors,files=records)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path,help='local folder of release-ID subfolders')
    p.add_argument('--output',type=Path,required=True,help='new JSON report; must not already exist')
    p.add_argument('--no-zip-members',action='store_true',help='hash outer archive files only')
    a=p.parse_args()
    if a.output.exists():
        p.error('output already exists; choose a new path')
    result=scan(a.root,not a.no_zip_members)
    with a.output.open('x',encoding='utf-8') as stream:
        json.dump(result,stream,ensure_ascii=False,indent=2)
        stream.write('\n')
    print(f"Examined {result['scanned_files']} files/members; {len(result['cross_release_duplicate_groups'])} cross-release duplicate groups; {len(result['errors'])} read errors. No files deleted.")
    return 1 if result['errors'] else 0

if __name__=='__main__':
    raise SystemExit(main())
