import json,struct,sys,numpy as np
b=bytearray(open(sys.argv[1],'rb').read()); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); bin0=20+L+8
n=0
for a in j['accessors']:
  if any(v is None for v in (a.get('min') or [])+(a.get('max') or [])):
    bv=j['bufferViews'][a['bufferView']]; off=bin0+bv.get('byteOffset',0)+a.get('byteOffset',0); k={'VEC4':4,'VEC3':3,'SCALAR':1}[a['type']]
    arr=np.frombuffer(b,dtype='<f4',count=a['count']*k,offset=off).copy().reshape(-1,k)
    badr=~np.isfinite(arr).all(1); arr[badr]=[0,0,0,1][:k] if k==4 else 0; n+=badr.sum()
    b[off:off+arr.nbytes]=arr.astype('<f4').tobytes(); a['min']=arr.min(0).tolist(); a['max']=arr.max(0).tolist()
js=json.dumps(j).encode(); js+=b' '*((4-len(js)%4)%4)
out=bytearray(b[:12])+struct.pack('<I',len(js))+b'JSON'+js+b[20+L:]; struct.pack_into('<I',out,8,len(out))
open(sys.argv[2],'wb').write(out); print('fixed rows',n)
