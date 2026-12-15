import concurrent.futures, requests, subprocess, sys, pathlib
root = pathlib.Path('literature/sources')
def get(line):
    name,url=line.split()
    try:
        r=requests.get(url,timeout=30)
        p=root/name
        if not (r.content.startswith(b'%PDF') if name.endswith('.pdf') else r.content.startswith(b'\x1f\x8b')):
            print(name,r.status_code,len(r.content),r.content[:45])
            return
        if p.exists() and p.read_bytes()!=r.content: raise ValueError('different version')
        p.write_bytes(r.content)
        if name.endswith('.pdf'): subprocess.run(['pdftotext','-layout',p,p.with_suffix('.txt')],check=True)
        print(name,len(r.content))
        with (root/'urls.tsv').open('a') as out: print(name,url,sep='\t',file=out)
    except Exception as e: print(name,e)
with concurrent.futures.ThreadPoolExecutor(12) as pool:
    list(pool.map(get,sys.stdin))
