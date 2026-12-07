#!/usr/bin/env python3
"""Calculate shade cloth area and purchase quantity."""
import argparse,json
def calculate(length,width,overlap):
    if min(length,width)<=0 or not 0<=overlap<1: raise ValueError("Dimensions must be positive and overlap must be in [0,1).")
    area=length*width
    return {"covered_area_m2":area,"purchase_area_m2":area*(1+overlap),"overlap_allowance_m2":area*overlap}
def main():
    p=argparse.ArgumentParser(description="Shade cloth material estimator")
    p.add_argument("--length",type=float,default=12); p.add_argument("--width",type=float,default=4); p.add_argument("--overlap",type=float,default=.15)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert calculate(12,4,.15)["purchase_area_m2"]==55.2; print("Self-test passed."); return
        print(json.dumps(calculate(a.length,a.width,a.overlap),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
