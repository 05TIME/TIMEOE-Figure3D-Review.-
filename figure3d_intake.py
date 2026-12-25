#!/usr/bin/env python3
"""Validate CSV schema and governance only; not scientific correctness."""
import argparse, csv, math
from pathlib import Path
REQUIRED={'pass_id','reviewer_id','trace_id','series_style','series_role','pixel_x','pixel_y','pixel_sigma_x','pixel_sigma_y','flag','note'}
STYLES={'black_solid','red_dashed'}
def validate(path):
    with Path(path).open(newline='',encoding='utf-8-sig') as f:
        r=csv.DictReader(f); missing=REQUIRED-set(r.fieldnames or [])
        if missing: raise ValueError('missing columns: '+', '.join(sorted(missing)))
        rows=list(r)
    if not rows: raise ValueError('CSV contains no rows')
    ids=set(); seen=set(); points=0; blanks=0
    for line,row in enumerate(rows,2):
        for k in ('pass_id','reviewer_id','trace_id'):
            if not row[k].strip(): raise ValueError(f'line {line}: {k} blank')
        ids.add((row['reviewer_id'].strip(),row['pass_id'].strip()))
        if row['series_role'].strip()!='unresolved': raise ValueError(f'line {line}: series_role must remain unresolved')
        if row['series_style'].strip() not in STYLES: raise ValueError(f'line {line}: invalid series_style')
        vals=[row[k].strip() for k in ('pixel_x','pixel_y','pixel_sigma_x','pixel_sigma_y')]
        if not vals[0] and not vals[1]:
            if not row['flag'].strip() or not row['note'].strip(): raise ValueError(f'line {line}: blank coordinates require flag and note')
            blanks+=1; continue
        if not all(vals): raise ValueError(f'line {line}: coordinates and uncertainties required together')
        x,y,sx,sy=map(float,vals)
        if not all(map(math.isfinite,(x,y,sx,sy))): raise ValueError(f'line {line}: values must be finite')
        if not (0<=x<570 and 0<=y<500): raise ValueError(f'line {line}: coordinates outside 570x500 crop')
        if sx<=0 or sy<=0: raise ValueError(f'line {line}: uncertainties must be positive')
        key=(row['trace_id'].strip(),row['series_style'].strip(),x)
        if key in seen: raise ValueError(f'line {line}: duplicate trace/style/x sample {key}')
        seen.add(key); points+=1
    if len(ids)!=1: raise ValueError('one reviewer/pass identity per file required')
    reviewer,pass_id=next(iter(ids))
    return {'valid':True,'reviewer_id':reviewer,'pass_id':pass_id,'rows':len(rows),'coordinate_rows':points,'flagged_blank_rows':blanks,'scope':'schema/governance only'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('csv_file');a=p.parse_args();print(validate(a.csv_file))
