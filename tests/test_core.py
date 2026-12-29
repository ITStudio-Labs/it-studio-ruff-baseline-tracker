import unittest, tempfile, json, hashlib
from pathlib import Path
from core import *
class Test(unittest.TestCase):
 def test_multiset(self):
  with tempfile.TemporaryDirectory() as d:
   d=Path(d);a=d/'a';b=d/'b'
   x={'filename':'x.py','code':'F401','message':'unused','location':{'row':1}}
   a.write_text(json.dumps([x]));b.write_text(json.dumps([dict(x,location={'row':99}),x,{'filename':'y.py','code':'E1','message':'bad'}]))
   r=run(a,b);self.assertEqual(sum(v['count'] for v in r['new']),2);self.assertEqual(r['unchanged_count'],1)
 def test_removed(self):
  with tempfile.TemporaryDirectory() as d:
   d=Path(d);a=d/'a';b=d/'b';a.write_text('[{"filename":"a","code":"X","message":"m"}]');b.write_text('[]')
   self.assertEqual(len(run(a,b)['resolved']),1)
