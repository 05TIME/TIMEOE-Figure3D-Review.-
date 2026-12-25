#!/usr/bin/env python3
"""Compare two frozen reviewer CSVs; agreement diagnostics only."""
import argparse,csv,math
REQ={'reviewer_id','pass_id','trace_id','series_style','series_role','pixel_x','pixel_y','pixel_sigma_y'}
def load(path):
    with open(path,newline='',encoding='utf-8-sig') as f:
        r=csv.DictReader(f); miss=REQ-set(r.fieldnames or [])
        if miss: raise ValueError('missing columns: '+', '.join(sorted(miss)))
        rows=list(r)
    if not rows: raise ValueError(f'no rows: {path}')
    ids={(x['reviewer_id'],x['pass_id']) for x in rows}
    if len(ids)!=1: raise ValueError('each file must contain one reviewer/pass')
    d={}
    for x in rows:
        if x['series_role']!='unresolved' or x['series_style'] not in {'black_solid','red_dashed'}: raise ValueError('neutral labels required')
        k=(x['trace_id'],x['series_style'],float(x['pixel_x']))
        if k in d: raise ValueError('duplicate trace/style/x sample')
        if not x['pixel_y'] or float(x['pixel_sigma_y'])<=0: raise ValueError('finite coordinate and positive sigma required')
        d[k]=x
    return next(iter(ids)),d
def compare(a,b,out):
    ia,da=load(a);ib,db=load(b)
    if ia[0]==ib[0]: raise ValueError('two distinct reviewer IDs required')
    keys=sorted(set(da)&set(db))
    if not keys: raise ValueError('no exact shared trace/style/x samples')
    fields=['trace_id','series_style','pixel_x','reviewer_a','reviewer_b','y_a_px','y_b_px','delta_y_px','combined_sigma_y_px','normalized_difference']
    rows=[]
    for k in keys:
        x,y=da[k],db[k]; ya,yb=float(x['pixel_y']),float(y['pixel_y']); s=math.hypot(float(x['pixel_sigma_y']),float(y['pixel_sigma_y']))
        rows.append(dict(zip(fields,[k[0],k[1],k[2],ia[0],ib[0],ya,yb,ya-yb,s,abs(ya-yb)/s])))
    with open(out,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    dif=sorted(abs(r['delta_y_px']) for r in rows)
    return {'matched_samples':len(rows),'mean_absolute_difference_px':sum(dif)/len(dif),'median_absolute_difference_px':dif[len(dif)//2],'maximum_absolute_difference_px':max(dif),'output':str(out),'scope':'agreement diagnostics only; no pass/fail threshold'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('reviewer_a');p.add_argument('reviewer_b');p.add_argument('--output',default='figure3d_interreview_comparison.csv');a=p.parse_args();print(compare(a.reviewer_a,a.reviewer_b,a.output))
