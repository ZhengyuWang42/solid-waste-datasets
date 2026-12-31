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
        cls.lookup={d['id']:d for d in cls.ds}

    def test_quality_independent_of_access_and_evidence(self):
        qp.validate(self.ds,self.groups)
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
            qp.validate(ds,self.groups)

    def test_matrix_and_flat_export(self):
        outputs=qp.coverage(self.ds,self.groups)
        matrix=json.loads(outputs['data/coverage-matrix.json'])
        rows=list(csv.DictReader(io.StringIO(outputs['data/coverage-matrix.csv'])))
        self.assertEqual(matrix['area_count'],6)
        self.assertEqual(len(rows),matrix['scenario_count'])
        self.assertEqual(matrix['resource_count'],len(self.ds))
        self.assertEqual({i for r in matrix['scenarios'] for i in r['dataset_ids']},set(self.lookup))
        for row in rows:
            self.assertEqual(int(row['resource_count']),sum(int(row[g]) for g in qp.GRADE_LABELS))
            self.assertEqual(int(row['resource_count']),sum(int(row[g]) for g in qp.VERIFICATION_LABELS))

    def test_new_engineering_sources_and_public_coverage(self):
        self.assertEqual(self.lookup['synergy-biogas-ny']['engineering_grade'],'E1')
        self.assertIn('1 h',self.lookup['synergy-biogas-ny']['released_interval'])
        self.assertEqual(self.lookup['ste-sophie-landfill-temperature-settlement']['engineering_grade'],'E2')
        self.assertEqual(self.lookup['ste-sophie-landfill-temperature-settlement']['verification_grade'],'V2')
        self.assertIsNone(self.lookup['ste-sophie-landfill-temperature-settlement']['acquisition_interval'])
        self.assertEqual(self.lookup['nir-mfco']['engineering_grade'],'E3')
        self.assertIsNone(self.lookup['nir-mfco']['acquisition_interval'])
        matrix=json.loads(qp.coverage(self.ds,self.groups)['data/coverage-matrix.json'])
        self.assertEqual(set(matrix),{'version','resource_count','area_count','scenario_count','area_summary','scenarios','level_definitions_path'})
        self.assertEqual(len(self.lookup),len(self.ds))

    def test_multilingual_level_glossary_and_derived_labels(self):
        qp.validate_levels()
        glossary=list(csv.DictReader(io.StringIO(qp.glossary_csv())))
        self.assertEqual(glossary,qp.LEVELS)
        self.assertEqual(len(glossary),9)
        for d in self.ds:
            self.assertEqual(d['engineering_type_label'],qp.LEVEL_BY_CODE[d['engineering_grade']]['label_en'])
            self.assertEqual(d['verification_level_label'],qp.LEVEL_BY_CODE[d['verification_grade']]['label_en'])
        modified=copy.deepcopy(self.ds)
        modified[0]['engineering_type_label']='incorrect'
        with self.assertRaises(AssertionError):
            qp.validate(modified,self.groups)

    def test_git_object_audit_scope(self):
        a=qp.load('file-digest-audit-v0.7.0.json')
        self.assertEqual(a['object_count'],sum(a['directories'].values()))
        self.assertEqual(a['object_count'],self.lookup[a['dataset_id']]['file_count'])
        self.assertEqual(a['independent_payload_sha256_count'],0)
        self.assertFalse(a['truncated'])
        self.assertLess(a['small_objects_lt_250_bytes'],a['object_count'])

if __name__=='__main__':unittest.main()
