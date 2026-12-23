import json,struct,urllib.request,sys,collections
U="https://ml-site.cdn-apple.com/datasets/egodex/test.zip"
def rng(a,b):
    return urllib.request.urlopen(urllib.request.Request(U,headers={"Range":f"bytes={a}-{b}"}),timeout=60).read()
n=17304529397; tail=rng(n-70000,n-1)
i=tail.rfind(b"PK\x06\x06"); assert i>=0,"no zip64 end record"
cnt,size,off=struct.unpack("<QQQ",tail[i+32:i+56]); cd=rng(off,off+size-1); p=0; out=[]
while cd[p:p+4]==b"PK\x01\x02":
    m,=struct.unpack("<H",cd[p+10:p+12]); cs,us=struct.unpack("<II",cd[p+20:p+28]); nl,xl,cl=struct.unpack("<HHH",cd[p+28:p+34]); lo,=struct.unpack("<I",cd[p+42:p+46])
    name=cd[p+46:p+46+nl].decode(); x=cd[p+46+nl:p+46+nl+xl]; q=0
    while q<len(x):
        t,l=struct.unpack("<HH",x[q:q+4]); d=x[q+4:q+4+l]
        if t==1:
            k=0
            if us==0xFFFFFFFF: us,=struct.unpack("<Q",d[k:k+8]); k+=8
            if cs==0xFFFFFFFF: cs,=struct.unpack("<Q",d[k:k+8]); k+=8
            if lo==0xFFFFFFFF: lo,=struct.unpack("<Q",d[k:k+8])
        q+=4+l
    out.append((name,m,cs,us,lo)); p+=46+nl+xl+cl
json.dump(out,open("index.json","w")); h=[o for o in out if o[0].endswith(".hdf5") and "__MACOSX" not in o[0]]
T=collections.Counter(o[0].split("/")[-2] for o in h); print("entries",len(out),"hdf5",len(h),"tasks",len(T),"method",collections.Counter(o[1] for o in h),"GB",round(sum(o[2] for o in h)/1e9,2)); print("episodes per task",sorted(T.values())[:5],sorted(T.values())[-5:],"tasks with >=4:",sum(v>=4 for v in T.values())); print(list(T.items())[:12]); s=sorted(o[3] for o in h); print("size MB quartiles",[round(s[int(len(s)*q)]/1e6,1) for q in(.1,.25,.5,.75,.9)])
