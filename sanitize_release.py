"""Redact developer source paths without changing binary length, code or filenames.
Run on a staging copy. Only known hashes of audio binaries, or the single RSDS PDB
path of the Rescue application, are accepted. Original binaries are not overwritten.
"""
import argparse, hashlib, json, pathlib, re, struct
P=pathlib.Path
NAMES=['ffmpeg.exe','ffprobe.exe','libmp3lame-0.dll']
KNOWN={
'rt': ['2c687f8ecbbc733737d70eb3b1e33f8f3b9cc0b82a96f9c15350c2483827e492','ff4b1ac38d38b13e8f4a15f9baae1b41934b2b47ff1f5f8e4b6170977b452180','21b3c816ed0212473438a65313a5aa90d4cf99fb5764e54c95e783be4e2ee254'],
'usum':['b14275c6bd7d06afa3ccb0a7fc76dca7d252b4a96ebbcbaa0133545acb5eda99','6e52d4d22b58bb94a7325dd28468dbbb9c84fb804ff14cd2c799ab543902fcbd','35c5e8d47ef0274c071c5ad929da6a89d247c2c6e9255768068b66667aa4be2c']}
EXPECTED={'rt':[106,97,16],'usum':[105,96,16]}
PAT=re.compile(rb'(?i)[a-z]:[/\\]Users[/\\][\x20-\x21\x23-\x3b\x3d\x3f-\x7e]{1,350}')
def sha(d): return hashlib.sha256(d).hexdigest()
def redact(d,pdb=False):
 matches=list(PAT.finditer(d))
 if pdb: assert len(matches)==1
 out=bytearray(d)
 for m in matches:
  s=m.group()
  # No writes beyond a standalone NUL-terminated path. For RSDS, ensure the
  # signature and GUID/age immediately precede the path.
  assert d[m.end():m.end()+1]==b'\0'
  if pdb:
   assert d[m.start()-24:m.start()-20]==b'RSDS'
   assert s.endswith(b'.pdb')
  else:
   assert s.endswith((b'.c',b'.h',b'.S',b'.asm'))
  filename=re.split(rb'[/\\]',s)[-1]
  pad=len(s)-len(filename)-5
  assert pad>=1
  new=b'src/'+b'_'*pad+b'/'+filename
  assert len(new)==len(s)
  out[m.start():m.end()]=new
 assert not PAT.search(out)
 # Assert all modified bytes are inside original path strings.
 mask=bytearray(len(d))
 for m in matches: mask[m.start():m.end()]=b'\1'*(m.end()-m.start())
 assert all(x==y or m for x,y,m in zip(d,out,mask))
 return bytes(out),len(matches)
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['rt','usum']);p.add_argument('runtime',type=P);p.add_argument('output',type=P)
 p.add_argument('--audio-only',action='store_true'); a=p.parse_args(); a.output.mkdir(parents=True,exist_ok=True); rows=[]
 dirpath=P('tools') if a.mode=='rt' else P('_internal/ffmpeg/bin')
 names=[str(dirpath/n) for n in NAMES]
 if a.mode=='rt' and not a.audio_only: names+=['PMD_Rescue_Jukebox_Converter.dll']
 for i,name in enumerate(names):
  src=a.runtime/name; dest=a.output/name; old=src.read_bytes()
  if i<3: assert sha(old)==KNOWN[a.mode][i],f'unexpected source hash: {name}'
  new,count=redact(old,i==3)
  if i<3: assert count==EXPECTED[a.mode][i]
  dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(new)
  rows.append(dict(file=name,bytes=len(new),paths_redacted=count,original_sha256=sha(old),sha256=sha(new)))
 (a.output/'privacy-binaries.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
 for row in rows: print(row['file'],row['paths_redacted'],row['sha256'][:16])
if __name__=='__main__': main()
