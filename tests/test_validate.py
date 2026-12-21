import unittest,copy,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate,load
class Tests(unittest.TestCase):
    def test_examples(self):
        for f in (ROOT/'examples').glob('*.json'): validate(load(f))
    def test_invalid(self):
        base=load(ROOT/'examples/static.json')
        for field,value in [('gain',2),('version',3),('unknown',1),('id','factory-test')]:
            d=copy.deepcopy(base); d['scene'][field]=value
            with self.assertRaises(Exception): validate(d)
        for field,value in [('targets',['absent']),('attack',9999),('trigger','midi'),('minimum',128)]:
            d=copy.deepcopy(base); d['scene']['base'][field]=value
            with self.assertRaises(Exception): validate(d)
if __name__=='__main__': unittest.main()
