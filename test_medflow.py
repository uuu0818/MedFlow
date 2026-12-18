import unittest
from unittest.mock import patch
from medflow import plan, review, run
class TestMedFlow(unittest.TestCase):
    def test_plan(self): self.assertEqual(len(plan('nursing education')),2)
    def test_empty(self):
        with self.assertRaises(ValueError): plan(' ')
    def test_dedup(self): self.assertEqual([s['ref'] for s in review([{'id':'1'},{'id':'1'},{'id':'2'}])],['S1','S2'])
    def test_demo(self):
        r=run('demo',True); self.assertEqual(len(r['sources']),2); self.assertIn('虚构',r['report']); self.assertEqual(len(r['steps']),4)
    @patch('medflow.pubmed',side_effect=OSError('offline'))
    def test_failure(self,_):
        r=run('test'); self.assertFalse(r['sources']); self.assertIn('不能生成证据结论',r['report'])
if __name__=='__main__': unittest.main()
