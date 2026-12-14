#!/usr/bin/env python3
"""Checks the chain: demonstrate == starter in every DT, and every DT's starter == the previous DT's final.
Run from the top folder:  python3 tools/verify_chain.py"""
import os,glob,hashlib,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tree(d):
    r={}
    for base,_,fs in os.walk(d):
        for f in fs:
            p=os.path.join(base,f); r[os.path.relpath(p,d)]=hashlib.md5(open(p,"rb").read()).hexdigest()
    return r
dts=sorted(glob.glob(os.path.join(root,"LP*","DT*")),key=lambda p:(int(os.path.basename(os.path.dirname(p))[2:]),os.path.basename(p)))
bad=0; prev=None
for d in dts:
    s,dm,f=[tree(os.path.join(d,x)) for x in ("starter","demonstrate","final")]
    name=os.path.basename(d)
    if s!=dm: print("DIFF demonstrate != starter:",name); bad+=1
    if prev is not None and s!=prev: print("BREAK starter != previous final:",name); bad+=1
    prev=f
print("Chain OK" if not bad else f"{bad} problem(s)")
sys.exit(1 if bad else 0)
