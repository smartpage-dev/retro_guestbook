#!/usr/bin/env python3
"""Read-only post-event media audit. Run on exported/USB videos, not on production storage.
The output report includes file names/hashes but no video bytes or QR/device credentials.
An ffprobe pass is metadata/frame evidence, not proof that every frame decodes or sounds good.
"""
from pathlib import Path
import argparse, collections, hashlib, json, math, shutil, statistics, subprocess, sys

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def number(x):
    try:
        n=float(x);return n if math.isfinite(n) and n>0 else None
    except (TypeError,ValueError):return None

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('folder',type=Path);a.add_argument('--manifest',type=Path,help='RC safe metadata manifest for ACTIVE event, exported outside video folder');a.add_argument('--expected-count',type=int);a.add_argument('--target-height',type=int,default=360);a.add_argument('--min-fps',type=float,default=22.0);a.add_argument('--report',type=Path,required=True);a.add_argument('--ffprobe',default='ffprobe');args=a.parse_args()
    if not args.folder.is_dir():a.error('Folder does not exist')
    if not shutil.which(args.ffprobe):a.error('ffprobe not found. Install FFmpeg or pass --ffprobe.')
    folder=args.folder.resolve();output=args.report.resolve()
    if output==folder or folder in output.parents:a.error('Write report outside the selected video folder to preserve inventory')
    if output.exists():a.error('Report already exists; choose a new name')
    issues=[];rows=[];expected=None
    if args.manifest:
        data=json.loads(args.manifest.read_text(encoding='utf-8'));clips=[c for c in data.get('clips',[]) if c.get('kind')=='real'];ids={c.get('eventId') for c in clips}
        if not clips or len(ids)!=1 or None in ids or '' in ids:issues.append('Manifest is empty, mixed-event or unassigned')
        expected=collections.Counter()
        for c in clips:
            h=c.get('sha256');size=c.get('sizeBytes');valid=isinstance(h,str) and len(h)==64 and all(v in '0123456789abcdef' for v in h) and isinstance(size,int) and size>0
            if not valid or c.get('interrupted') or c.get('quarantined') or c.get('validation')!='metadata_readable':issues.append('Manifest contains unverified or interrupted clip: '+str(c.get('id','unknown')))
            if valid:expected[(h,size)]+=1
    actual=collections.Counter();files=sorted(folder.iterdir())
    for p in files:
        if not p.is_file() or p.is_symlink() or p.name.startswith(('INCOMPLETE_','RB_PROBE_')) or p.suffix.lower() not in ('.webm','.mp4'):
            issues.append('Unexpected/incomplete folder item: '+p.name);continue
        row={'file':p.name,'bytes':p.stat().st_size,'sha256':digest(p)};actual[(row['sha256'],row['bytes'])]+=1
        try:
            r=subprocess.run([args.ffprobe,'-v','error','-count_frames','-show_entries','stream=codec_type,codec_name,width,height,nb_read_frames,duration:format=duration','-of','json',str(p)],capture_output=True,text=True,timeout=180,check=True)
            j=json.loads(r.stdout);v=next(x for x in j['streams'] if x.get('codec_type')=='video');audio=next((x for x in j['streams'] if x.get('codec_type')=='audio'),None);duration=number(v.get('duration')) or number(j.get('format',{}).get('duration'));frames=number(v.get('nb_read_frames'));fps=frames/duration if frames and duration else None
            row.update(videoCodec=v.get('codec_name'),audioCodec=(audio or {}).get('codec_name'),width=v.get('width'),height=v.get('height'),durationSeconds=duration,frames=frames,measuredAverageFps=round(fps,3) if fps else None)
            if not audio or not frames or not duration or r.stderr.strip():issues.append('Missing/unreadable video or audio: '+p.name)
            if v.get('height')!=args.target_height:issues.append('Unexpected height: '+p.name)
            if fps is None or fps<args.min_fps:issues.append('Average FPS below test floor: '+p.name)
        except Exception as exc:row['probeError']=type(exc).__name__;issues.append('ffprobe failed: '+p.name)
        rows.append(row)
    if not rows:issues.append('No recordings found')
    if args.expected_count is not None and len(rows)!=args.expected_count:issues.append('Expected count mismatch')
    if expected is not None:
        missing=sum((expected-actual).values());extra=sum((actual-expected).values())
        if missing or extra:issues.append(f'Manifest mismatch: {missing} missing or changed, {extra} unexpected/duplicate')
    rates=[r['measuredAverageFps'] for r in rows if r.get('measuredAverageFps') is not None]
    result={'scope':'read-only exported media check; manually listen/view sample and verify event consent','manifestChecked':expected is not None,'count':len(rows),'medianAverageFps':statistics.median(rates) if rates else None,'minFps':min(rates) if rates else None,'issues':issues,'passed':not issues,'files':rows}
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='files'},indent=2,ensure_ascii=False));return int(bool(issues))
if __name__=='__main__':sys.exit(main())
