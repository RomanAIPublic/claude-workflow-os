#!/usr/bin/env python3
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
from score_quality import evaluate
assert evaluate({'category':'software','critical_gates_passed':None})['status']=='BLOCKED_OR_UNKNOWN_GATES'
assert evaluate({'category':'software','critical_gates_passed':True,'scores':{}})['status']=='INSUFFICIENT_EVIDENCE'
w={'correctness':30,'requirements':20,'regression_security':20,'maintainability':15,'efficiency':15}
assert evaluate({'category':'software','critical_gates_passed':True,'scores':{k:5 for k in w},'evidence':{k:'test #'+k for k in w}})['score_out_of_100']==100
assert evaluate({'category':'software','critical_gates_passed':True,'scores':{k:0 for k in w},'evidence':{k:'failed test' for k in w}})['score_out_of_100']==0
print('PASS: no fabricated score on unknowns, weighted scoring only with evidence')
