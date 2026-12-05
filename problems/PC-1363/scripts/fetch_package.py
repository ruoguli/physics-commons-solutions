"""Download the official task using the user's existing authorized HF access.

Set HF_TOKEN or authenticate with the Hugging Face client first. Credentials
are never printed or written to the research directory. This script does not
request dataset access or accept terms on the user's behalf.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from datetime import datetime,timezone
import json,os

ROOT=Path(__file__).resolve().parents[1]
REPO='OpenPhysics-Bench/physics-commons-tasks'
PREFIX='tasks/PC-001363/'


def main():
    token=os.getenv('HF_TOKEN') or os.getenv('HUGGING_FACE_HUB_TOKEN') or os.getenv('HUGGINGFACE_TOKEN')
    if not token:
        cache=Path(os.getenv('HF_HOME',str(Path.home()/'.cache/huggingface')))
        cached=cache/'token'
        if cached.is_file():token=cached.read_text().strip()
    headers={'User-Agent':'PC-1363-research'}
    if token:headers['Authorization']='Bearer '+token
    tree_url=f'https://huggingface.co/api/datasets/{REPO}/tree/main/{PREFIX.rstrip("/")}?recursive=true'
    tree=json.load(urlopen(Request(tree_url,headers=headers),timeout=30))
    def get(item):
        path=item['path']
        if item['type']!='file' or not path.startswith(PREFIX):return None
        rel=Path(path[len(PREFIX):])
        if '..' in rel.parts or rel.is_absolute():raise ValueError('Unexpected package path')
        url=f'https://huggingface.co/datasets/{REPO}/resolve/main/{path}'
        try:
            data=urlopen(Request(url,headers=headers),timeout=40).read()
            target=ROOT/'package'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
            return {'path':str(rel),'status':200,'bytes':len(data)}
        except HTTPError as e:return {'path':str(rel),'status':e.code}
        except Exception as e:return {'path':str(rel),'status':type(e).__name__}
    with ThreadPoolExecutor(max_workers=6) as ex:
        results=[r for r in ex.map(get,tree) if r is not None]
    report={'checked_at':datetime.now(timezone.utc).isoformat(),'authenticated_request':bool(token),
            'repository':REPO,'prefix':PREFIX,'files':results,
            'complete':bool(results) and all(r['status']==200 for r in results)}
    (ROOT/'results/package_access.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['complete']:raise SystemExit(2)

if __name__=='__main__':main()
