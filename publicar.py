"""Arma la guía y la deja cifrada, lista para subir.

  python3 publicar.py          arma, cifra el sitio (docs/) y las fuentes (fuente.cif)
  python3 publicar.py abrir    recupera src/ desde fuente.cif en otra computadora

La clave va en clave.txt, palabras en minúscula y sin acentos separadas por guiones.
clave.txt, src/ y salida/ nunca se suben (ver .gitignore).
"""
import base64,hashlib,io,os,re,sys,zipfile,zlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
os.chdir(os.path.dirname(os.path.abspath(__file__)))
r=lambda f:open(f,encoding='utf-8').read()
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
clave=r('clave.txt').strip()
assert re.fullmatch(r'[a-z]+(-[a-z]+)*',clave),'La clave lleva solo letras minúsculas y guiones'
llave=lambda sal:hashlib.pbkdf2_hmac('sha256',clave.encode(),sal,600000,32)
def cifrar(datos,dst):
    # se conserva la sal, así los teléfonos que ya abrieron la guía no piden la clave de nuevo
    sal=open(dst,'rb').read(16) if os.path.exists(dst) else os.urandom(16)
    iv=os.urandom(12);open(dst,'wb').write(sal+iv+AESGCM(llave(sal)).encrypt(iv,datos,None))
if sys.argv[1:]==['abrir']:
    d=open('fuente.cif','rb').read()
    zipfile.ZipFile(io.BytesIO(AESGCM(llave(d[:16])).decrypt(d[16:28],d[28:],None))).extractall('src')
    sys.exit('Listo, las fuentes están en src/')
h=r('src/plantilla.html').replace('__TITULOS__',b('fuentes/titulos.woff2')).replace('__CURSIVA__',b('fuentes/cursiva.woff2')).replace('__TEXTO__',b('fuentes/texto.woff2')).replace('__GEO__',r('src/geo.json')).replace('__DATOS__',r('src/datos.js')+r('src/sugerencias.js')+r('src/eventos.js')+r('src/info.js')+r('src/caravaggio.js')+"const PLANOS=JSON.parse(document.getElementById('plj').textContent);\n").replace('__PLANOS__',r('src/planos.json')).replace('__APP__',r('src/dibujos.js')+r('src/app.js').replace('/*GASTOS*/',r('src/gastos.js')))
os.makedirs('salida',exist_ok=True);open('salida/italia.html','w',encoding='utf-8').write(h)
h=h.replace('<!--HEAD-->','<meta name="robots" content="noindex"><meta name="theme-color" content="#d5e3e8"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="mosaico-192.png"><link rel="apple-touch-icon" href="mosaico-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Italia">')
ver=hashlib.sha256(h.encode()).hexdigest()[:12]
h=h.replace('/*PWA*/',"""const bi=$('#inst'),mues=()=>{bi.hidden=!(window.__ev||IOS&&!APP&&!S.noi)};mues();addEventListener('beforeinstallprompt',e=>{e.preventDefault();window.__ev=e;mues()});bi.onclick=()=>{if(!window.__ev){act('inst');return}window.__ev.prompt();window.__ev=null;mues()};addEventListener('appinstalled',()=>{window.__ev=null;mues()});
const VER='%s',nueva=async()=>{try{const v=(await(await fetch('version.txt?'+Date.now(),{cache:'no-store'})).text()).trim();if(/^[0-9a-f]{12}$/.test(v)&&v!==VER){bi.hidden=false;bi.textContent='Hay una versión nueva. Tocar para actualizar';bi.onclick=()=>location.reload()}}catch(e){}};
nueva();document.addEventListener('visibilitychange',()=>document.hidden||nueva());setInterval(nueva,6e5);"""%ver)
t=h.encode();c=zlib.compressobj(9,zlib.DEFLATED,-15);cifrar(len(t).to_bytes(4,'little')+c.compress(t)+c.flush(),'docs/guia.bin');open('docs/version.txt','w').write(ver)
z=io.BytesIO()
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
    for n in sorted(os.listdir('src')):
        if os.path.isfile('src/'+n):f.write('src/'+n,n)
cifrar(z.getvalue(),'fuente.cif')
print('Versión',ver,'·',os.path.getsize('docs/guia.bin')//1024,'KB')
