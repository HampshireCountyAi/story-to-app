"""Read-only checks for VibePlay CLI 0.4.4 releases with source sharing off.
Run with Python 3.11+ in the game directory. Local reads files only.
Compare and verify use curl for public Market reads. No login or uploads.
"""
import argparse, hashlib, io, json, re, subprocess, tarfile, tomllib
from pathlib import Path

API = 'https://api.vibeplay.korekore.ai'
def need(ok, why):
    if not ok:
        raise ValueError(why)

def get(path):
    need(re.fullmatch(r'[a-zA-Z0-9._/-]+', path) and not path.startswith('/')
         and '..' not in path, 'Unexpected Market path')
    return subprocess.check_output(['curl','-q','-fsS','--max-time','45',
                                    '-H','Cache-Control: no-cache', API+'/'+path])

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

def contents(blob):
    files = {}
    total = 0
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as tar:
        for item in tar:
            need(item.isfile() and item.name not in files, 'Unexpected archive member')
            total += item.size
            need(total <= 128 * 1024 * 1024, 'Exceeds this checker’s in-memory limit')
            need(not Path(item.name).is_absolute() and '..' not in Path(item.name).parts,
                 'Unexpected file path')
            files[item.name] = digest(tar.extractfile(item).read())
    return files

def metadata():
    doc = tomllib.loads(Path('app.toml').read_text(encoding='utf8'))
    a = doc['app']
    name = a['name']
    need(re.fullmatch('[a-z][a-z0-9-]*',name), 'Invalid app name')
    need(re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',a['version']), 'Use x.y.z')
    reserved = 'qing market settings agenda list family duck vibebuddy vibeplay full-block'.split()
    need(name not in reserved,'Reserved Market name')
    need(a.get('rate_hz')==60 and a.get('screen')=='full','Check rate_hz and screen')
    need(a.get('command','').startswith('bin/') and a['command'].endswith('.cwasm'),
         'Use a bin/*.cwasm command')
    if 'langs' in a:
        langs = a['langs']
        need(isinstance(langs,list) and langs and all(x in ('en','zh') for x in langs),
             'Invalid language list')
    for field in ('title','description'):
        need(any(str(a.get(field+suffix,'')).strip() for suffix in ('','_en','_zh')),
             'Missing '+field)
    cover = Path(a['cover'])
    need(cover.parts and cover.parts[0]=='assets' and '..' not in cover.parts and cover.suffix=='.png'
         and cover.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), 'Invalid PNG cover')
    need(not a.get('mcu') and 'agent' not in doc, 'Unsupported Market capability')
    need(not a.get('network') or a.get('hosts'), 'Missing allowed hosts')
    print(name, a['version'], 'network',bool(a.get('network')),flush=True)
    return a

def reviewed(a):
    name = a['name']
    files = contents(Path('dist',name+'.vp').read_bytes())
    native = a['command']
    wasm = native.removesuffix('.cwasm')+'.wasm'
    need(native.endswith('.cwasm') and native in files and wasm in files,
         'Check cartridge format and CLI version')
    del files[native]
    need(files.get('app.toml')==digest(Path('app.toml').read_bytes()), 'Stale manifest')
    need(files.get(a['cover'])==digest(Path(a['cover']).read_bytes()), 'Stale cover')
    assets = {p.as_posix():digest(p.read_bytes()) for p in Path('assets').rglob('*')
              if p.is_file() and not any(part.startswith('.') for part in p.parts)}
    need(files=={'app.toml':files['app.toml'],wasm:files[wasm],**assets},
         'Unexpected package contents or stale assets')
    shots = []
    for i in (60, 180, 420):
        png = Path('previews',f'market-{i}.png').read_bytes()
        need(png.startswith(b'\x89PNG\r\n\x1a\n'), f'Invalid capture at frame {i}')
        shots.append(digest(png))
    if len(set(shots))<3:
        print('Review repeated captures. An idle sequence is optional.')
    return files, shots

def listing(a, owner, fetch=get):
    matches = [e for e in json.loads(fetch('list.json'))['apps'] if e['name']==a['name']]
    need(len(matches)<=1,'Ambiguous listing')
    if not matches:
        return None
    e = matches[0]
    need(e['author'].casefold()==owner.casefold(),'Different publisher owns this name')
    return e

def newer(a,e):
    if e:
        version = lambda v: tuple(map(int,v.split('.')))
        need(version(a['version'])>version(e['version']),
             'Already listed or older. Check status before any upload.')

def verify(a,owner,fetch=get):
    e = listing(a,owner,fetch)
    need(e and e['version']==a['version'], 'Expected version is not visible yet')
    need(not e.get('source'), 'Source is shared. Review immediately.')
    for field in ('title','description'):
        for lang in ('en','zh'):
            text = a.get(field+'_'+lang) or (a.get(field) if lang=='en' else None)
            if text:
                need(e[field].get(lang)==text, field+' differs in '+lang)
    print('Public permissions',e.get('permissions',{}))
    if not a.get('network'):
        need(e['permissions']['network'] is False,'Network permission differs')
    files, shots = reviewed(a)
    pkg = fetch(e['package'])
    need(len(pkg)==e['size'] and digest(pkg)==e['sha256'], 'Market checksum mismatch')
    need(contents(pkg)==files, 'Game, manifest or asset differs')
    need(digest(fetch(e['cover']))==files[a['cover']], 'Public cover differs')
    need(len(e['shots'])==3 and [digest(fetch(p)) for p in e['shots']]==shots,
         'Public screenshots or order differ')
    print('Verified',e['author'],e['version'],e['sha256'])
    print('https://vibeplay.korekore.ai/market/'+a['name'])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['local','compare','verify'])
    parser.add_argument('--owner',help='Expected publisher for compare or verify')
    args=parser.parse_args()
    if args.mode!='local' and not args.owner:
        parser.error('Specify --owner for Market checks')
    try:
        app=metadata()
        if args.mode=='local':
            files,shots=reviewed(app)
            print('Review each asset and all three screens:',*files,sep='\n')
        elif args.mode=='compare':
            newer(app,listing(app,args.owner))
            print('Public catalog check passed. Also check private version history.')
        else:
            verify(app,args.owner)
    except (ValueError,KeyError,TypeError,AttributeError,IndexError,OSError,tarfile.TarError,subprocess.CalledProcessError) as exc:
        raise SystemExit('Check incomplete: '+str(exc))
