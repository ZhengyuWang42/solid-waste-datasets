import copy
import csv
import io
import json
import unittest
import quality_profile as qp

class QualityMatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ds=qp.load('datasets.json')
        cls.groups=qp.load('business_scenarios.json')
        cls.targets=qp.load('priority-gaps.json')
        cls.lookup={d['id']:d for d in cls.ds}

    def test_quality_independent_of_access_and_evidence(self):
        qp.validate(self.ds,self.groups,self.targets)
        a=self.lookup['hk-landfill-h2s']
        self.assertEqual(a['engineering_grade'],'E1')
        self.assertEqual(a['verification_grade'],'V1')
        self.assertIsNone(a['acquisition_interval'])
        self.assertEqual(self.lookup['agpga-waste-grasp']['verification_grade'],'V2')
        self.assertEqual(self.lookup['agpga-waste-grasp']['engineering_grade'],'E4')
        self.assertEqual(self.lookup['china-food-ad-7']['verification_grade'],'V3')

    def test_invalid_grade_rejected(self):
        ds=copy.deepcopy(self.ds)
        ds[0]['verification_grade']='V3'
        with self.assertRaises(AssertionError):
            qp.validate(ds,self.groups,self.targets)

    def test_matrix_and_flat_export(self):
        outputs=qp.coverage(self.ds,self.groups,self.targets)
        matrix=json.loads(outputs['data/coverage-matrix.json'])
        rows=list(csv.DictReader(io.StringIO(outputs['data/coverage-matrix.csv'])))
        self.assertEqual(matrix['area_count'],6)
        self.assertEqual(len(rows),matrix['scenario_count'])
        self.assertEqual(matrix['resource_count'],len(self.ds))
        self.assertEqual({i for r in matrix['scenarios'] for i in r['dataset_ids']},set(self.lookup))
        for row in rows:
            self.assertEqual(int(row['resource_count']),sum(int(row[g]) for g in qp.GRADE_LABELS))
            self.assertEqual(int(row['resource_count']),sum(int(row[g]) for g in qp.VERIFICATION_LABELS))

    def test_no_false_priority_matches(self):
        for t in self.targets:
            if t['priority']=='P0':
                self.assertEqual(t['status'],'gap')
                self.assertFalse(t['direct_ids'])
        targets=copy.deepcopy(self.targets)
        targets[0]['direct_ids']=['ecotrace-kiambu']
        with self.assertRaises(AssertionError):qp.validate(self.ds,self.groups,targets)

    def test_git_object_audit_scope(self):
        a=qp.load('file-digest-audit-v0.7.0.json')
        self.assertEqual(a['object_count'],sum(a['directories'].values()))
        self.assertEqual(a['object_count'],self.lookup[a['dataset_id']]['file_count'])
        self.assertEqual(a['independent_payload_sha256_count'],0)
        self.assertFalse(a['truncated'])
        self.assertLess(a['small_objects_lt_250_bytes'],a['object_count'])

if __name__=='__main__':unittest.main()
