import tempfile
import unittest
import zipfile
from pathlib import Path
from audit_dataset_files import scan

class DeduplicationTests(unittest.TestCase):
    def test_byte_hash_renamed_and_zip_member(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for name in ['primary','companion','other']:
                (root/name).mkdir()
            (root/'primary'/'run.csv').write_bytes(b'a,b\n1,2\n')
            (root/'companion'/'renamed.csv').write_bytes(b'a,b\n1,2\n')
            (root/'other'/'run.csv').write_bytes(b'a,b\n3,4\n')
            with zipfile.ZipFile(root/'other'/'data.zip','w') as z:
                z.writestr('nested/member.csv',b'a,b\n1,2\n')
            report=scan(root)
            self.assertEqual(report['errors'],[])
            self.assertEqual(report['scanned_files'],5)
            self.assertEqual(len(report['cross_release_duplicate_groups']),1)
            self.assertEqual(len(report['cross_release_duplicate_groups'][0]['files']),3)
            self.assertEqual(len(report['same_name_different_hash']),1)
            self.assertEqual(report,scan(root))
            self.assertEqual((root/'other'/'run.csv').read_bytes(),b'a,b\n3,4\n')

    def test_no_zip_members(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'A').mkdir()
            with zipfile.ZipFile(root/'A'/'a.zip','w') as z:z.writestr('x.txt',b'hello')
            self.assertEqual(scan(root,include_zip=False)['scanned_files'],1)
            self.assertEqual(scan(root)['scanned_files'],2)

    def test_broken_archive_reports_error(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'A').mkdir()
            (root/'A'/'broken.zip').write_bytes(b'not a zip')
            result=scan(root)
            self.assertEqual(len(result['errors']),1)
            self.assertEqual(result['scanned_files'],1)

if __name__=='__main__':
    unittest.main()
