var hd=0,Fh=1,ud=2;var _f=1,Ul=2,Li=3,is=0,Tn=1,un=2;var Qi=0,lr=1,fr=2,Oh=3,Bh=4,fd=5,ys=100,dd=101,pd=102,zh=103,kh=104,md=200,gd=201,_d=202,xd=203,Gc=204,Vc=205,vd=206,yd=207,Md=208,Sd=209,bd=210,Ed=211,wd=212,Td=213,Ad=214,Rd=0,Cd=1,Pd=2,na=3,Id=4,Ld=5,Ud=6,Dd=7,xf=0,Nd=1,Fd=2,ts=0,Od=1,Bd=2,zd=3,Dl=4,kd=5,Hd=6;var vf=300,dr=301,pr=302,Wc=303,Xc=304,Da=306,ws=1e3,Un=1001,qc=1002,Ln=1003,Hh=1004;var cc=1005;var Jn=1006,Gd=1007;var Yr=1008;var es=1009,Vd=1010,Wd=1011,Nl=1012,yf=1013,Ki=1014,ji=1015,Zr=1016,Mf=1017,Sf=1018,Ss=1020,Xd=1021,li=1023,qd=1024,Yd=1025,bs=1026,mr=1027,Zd=1028,bf=1029,$d=1030,Ef=1031,wf=1033,lc=33776,hc=33777,uc=33778,fc=33779,Gh=35840,Vh=35841,Wh=35842,Xh=35843,Tf=36196,qh=37492,Yh=37496,Zh=37808,$h=37809,Jh=37810,Kh=37811,jh=37812,Qh=37813,tu=37814,eu=37815,nu=37816,iu=37817,su=37818,ru=37819,ou=37820,au=37821,dc=36492,cu=36494,lu=36495,Jd=36283,hu=36284,uu=36285,fu=36286;var ia=2300,sa=2301,pc=2302,du=2400,pu=2401,mu=2402;var Af=3e3,Es=3001,Kd=3200,jd=3201,Rf=0,Fl=1,Kn="",an="srgb",Fi="srgb-linear",Ol="display-p3",Na="display-p3-linear",ra="linear",Ye="srgb",oa="rec709",aa="p3";var Hs=7680;var gu=519,Qd=512,tp=513,ep=514,Cf=515,np=516,ip=517,sp=518,rp=519,_u=35044;var xu="300 es",Yc=1035,Di=2e3,ca=2001,ss=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){if(this._listeners===void 0)return!1;let n=this._listeners;return n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){if(this._listeners===void 0)return;let s=this._listeners[t];if(s!==void 0){let r=s.indexOf(e);r!==-1&&s.splice(r,1)}}dispatchEvent(t){if(this._listeners===void 0)return;let n=this._listeners[t.type];if(n!==void 0){t.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,t);t.target=null}}},bn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],vu=1234567,Hr=Math.PI/180,$r=180/Math.PI;function Us(){let i=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(bn[i&255]+bn[i>>8&255]+bn[i>>16&255]+bn[i>>24&255]+"-"+bn[t&255]+bn[t>>8&255]+"-"+bn[t>>16&15|64]+bn[t>>24&255]+"-"+bn[e&63|128]+bn[e>>8&255]+"-"+bn[e>>16&255]+bn[e>>24&255]+bn[n&255]+bn[n>>8&255]+bn[n>>16&255]+bn[n>>24&255]).toLowerCase()}function gn(i,t,e){return Math.max(t,Math.min(e,i))}function Bl(i,t){return(i%t+t)%t}function op(i,t,e,n,s){return n+(i-t)*(s-n)/(e-t)}function ap(i,t,e){return i!==t?(e-i)/(t-i):0}function Gr(i,t,e){return(1-e)*i+e*t}function cp(i,t,e,n){return Gr(i,t,1-Math.exp(-e*n))}function lp(i,t=1){return t-Math.abs(Bl(i,t*2)-t)}function hp(i,t,e){return i<=t?0:i>=e?1:(i=(i-t)/(e-t),i*i*(3-2*i))}function up(i,t,e){return i<=t?0:i>=e?1:(i=(i-t)/(e-t),i*i*i*(i*(i*6-15)+10))}function fp(i,t){return i+Math.floor(Math.random()*(t-i+1))}function dp(i,t){return i+Math.random()*(t-i)}function pp(i){return i*(.5-Math.random())}function mp(i){i!==void 0&&(vu=i);let t=vu+=1831565813;return t=Math.imul(t^t>>>15,t|1),t^=t+Math.imul(t^t>>>7,t|61),((t^t>>>14)>>>0)/4294967296}function gp(i){return i*Hr}function _p(i){return i*$r}function Zc(i){return(i&i-1)===0&&i!==0}function xp(i){return Math.pow(2,Math.ceil(Math.log(i)/Math.LN2))}function la(i){return Math.pow(2,Math.floor(Math.log(i)/Math.LN2))}function vp(i,t,e,n,s){let r=Math.cos,a=Math.sin,o=r(e/2),c=a(e/2),l=r((t+n)/2),u=a((t+n)/2),f=r((t-n)/2),p=a((t-n)/2),m=r((n-t)/2),v=a((n-t)/2);switch(s){case"XYX":i.set(o*u,c*f,c*p,o*l);break;case"YZY":i.set(c*p,o*u,c*f,o*l);break;case"ZXZ":i.set(c*f,c*p,o*u,o*l);break;case"XZX":i.set(o*u,c*v,c*m,o*l);break;case"YXY":i.set(c*m,o*u,c*v,o*l);break;case"ZYZ":i.set(c*v,c*m,o*u,o*l);break;default:console.warn("THREE.MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+s)}}function sr(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return i/4294967295;case Uint16Array:return i/65535;case Uint8Array:return i/255;case Int32Array:return Math.max(i/2147483647,-1);case Int16Array:return Math.max(i/32767,-1);case Int8Array:return Math.max(i/127,-1);default:throw new Error("Invalid component type.")}}function Pn(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return Math.round(i*4294967295);case Uint16Array:return Math.round(i*65535);case Uint8Array:return Math.round(i*255);case Int32Array:return Math.round(i*2147483647);case Int16Array:return Math.round(i*32767);case Int8Array:return Math.round(i*127);default:throw new Error("Invalid component type.")}}var Hi={DEG2RAD:Hr,RAD2DEG:$r,generateUUID:Us,clamp:gn,euclideanModulo:Bl,mapLinear:op,inverseLerp:ap,lerp:Gr,damp:cp,pingpong:lp,smoothstep:hp,smootherstep:up,randInt:fp,randFloat:dp,randFloatSpread:pp,seededRandom:mp,degToRad:gp,radToDeg:_p,isPowerOfTwo:Zc,ceilPowerOfTwo:xp,floorPowerOfTwo:la,setQuaternionFromProperEuler:vp,normalize:Pn,denormalize:sr},St=class i{constructor(t=0,e=0){i.prototype.isVector2=!0,this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,s=t.elements;return this.x=s[0]*e+s[3]*n+s[6],this.y=s[1]*e+s[4]*n+s[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(gn(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),s=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*n-a*s+t.x,this.y=r*s+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Te=class i{constructor(t,e,n,s,r,a,o,c,l){i.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l)}set(t,e,n,s,r,a,o,c,l){let u=this.elements;return u[0]=t,u[1]=s,u[2]=o,u[3]=e,u[4]=r,u[5]=c,u[6]=n,u[7]=a,u[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],u=n[4],f=n[7],p=n[2],m=n[5],v=n[8],S=s[0],_=s[3],g=s[6],A=s[1],M=s[4],N=s[7],V=s[2],O=s[5],k=s[8];return r[0]=a*S+o*A+c*V,r[3]=a*_+o*M+c*O,r[6]=a*g+o*N+c*k,r[1]=l*S+u*A+f*V,r[4]=l*_+u*M+f*O,r[7]=l*g+u*N+f*k,r[2]=p*S+m*A+v*V,r[5]=p*_+m*M+v*O,r[8]=p*g+m*N+v*k,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8];return e*a*u-e*o*l-n*r*u+n*o*c+s*r*l-s*a*c}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8],f=u*a-o*l,p=o*c-u*r,m=l*r-a*c,v=e*f+n*p+s*m;if(v===0)return this.set(0,0,0,0,0,0,0,0,0);let S=1/v;return t[0]=f*S,t[1]=(s*l-u*n)*S,t[2]=(o*n-s*a)*S,t[3]=p*S,t[4]=(u*e-s*c)*S,t[5]=(s*r-o*e)*S,t[6]=m*S,t[7]=(n*c-l*e)*S,t[8]=(a*e-n*r)*S,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,s,r,a,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*a+l*o)+a+t,-s*l,s*c,-s*(-l*a+c*o)+o+e,0,0,1),this}scale(t,e){return this.premultiply(mc.makeScale(t,e)),this}rotate(t){return this.premultiply(mc.makeRotation(-t)),this}translate(t,e){return this.premultiply(mc.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<9;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},mc=new Te;function Pf(i){for(let t=i.length-1;t>=0;--t)if(i[t]>=65535)return!0;return!1}function Jr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function yp(){let i=Jr("canvas");return i.style.display="block",i}var yu={};function Vr(i){i in yu||(yu[i]=!0,console.warn(i))}var Mu=new Te().set(.8224621,.177538,0,.0331941,.9668058,0,.0170827,.0723974,.9105199),Su=new Te().set(1.2249401,-.2249404,0,-.0420569,1.0420571,0,-.0196376,-.0786361,1.0982735),Ao={[Fi]:{transfer:ra,primaries:oa,toReference:i=>i,fromReference:i=>i},[an]:{transfer:Ye,primaries:oa,toReference:i=>i.convertSRGBToLinear(),fromReference:i=>i.convertLinearToSRGB()},[Na]:{transfer:ra,primaries:aa,toReference:i=>i.applyMatrix3(Su),fromReference:i=>i.applyMatrix3(Mu)},[Ol]:{transfer:Ye,primaries:aa,toReference:i=>i.convertSRGBToLinear().applyMatrix3(Su),fromReference:i=>i.applyMatrix3(Mu).convertLinearToSRGB()}},Mp=new Set([Fi,Na]),Ge={enabled:!0,_workingColorSpace:Fi,get workingColorSpace(){return this._workingColorSpace},set workingColorSpace(i){if(!Mp.has(i))throw new Error(`Unsupported working color space, "${i}".`);this._workingColorSpace=i},convert:function(i,t,e){if(this.enabled===!1||t===e||!t||!e)return i;let n=Ao[t].toReference,s=Ao[e].fromReference;return s(n(i))},fromWorkingColorSpace:function(i,t){return this.convert(i,this._workingColorSpace,t)},toWorkingColorSpace:function(i,t){return this.convert(i,t,this._workingColorSpace)},getPrimaries:function(i){return Ao[i].primaries},getTransfer:function(i){return i===Kn?ra:Ao[i].transfer}};function hr(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function gc(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Gs,ha=class{static getDataURL(t){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let e;if(t instanceof HTMLCanvasElement)e=t;else{Gs===void 0&&(Gs=Jr("canvas")),Gs.width=t.width,Gs.height=t.height;let n=Gs.getContext("2d");t instanceof ImageData?n.putImageData(t,0,0):n.drawImage(t,0,0,t.width,t.height),e=Gs}return e.width>2048||e.height>2048?(console.warn("THREE.ImageUtils.getDataURL: Image converted to jpg for performance reasons",t),e.toDataURL("image/jpeg",.6)):e.toDataURL("image/png")}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=Jr("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let s=n.getImageData(0,0,t.width,t.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=hr(r[a]/255)*255;return n.putImageData(s,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(hr(e[n]/255)*255):e[n]=hr(e[n]);return{data:e,width:t.width,height:t.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Sp=0,ua=class{constructor(t=null){this.isSource=!0,Object.defineProperty(this,"id",{value:Sp++}),this.uuid=Us(),this.data=t,this.version=0}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(_c(s[a].image)):r.push(_c(s[a]))}else r=_c(s);n.url=r}return e||(t.images[this.uuid]=n),n}};function _c(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?ha.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var bp=0,Hn=class i extends ss{constructor(t=i.DEFAULT_IMAGE,e=i.DEFAULT_MAPPING,n=Un,s=Un,r=Jn,a=Yr,o=li,c=es,l=i.DEFAULT_ANISOTROPY,u=Kn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:bp++}),this.uuid=Us(),this.name="",this.source=new ua(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new St(0,0),this.repeat=new St(1,1),this.center=new St(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Te,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,typeof u=="string"?this.colorSpace=u:(Vr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=u===Es?an:Kn),this.userData={},this.version=0,this.onUpdate=null,this.isRenderTargetTexture=!1,this.needsPMREMUpdate=!1}get image(){return this.source.data}set image(t=null){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.6,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==vf)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case ws:t.x=t.x-Math.floor(t.x);break;case Un:t.x=t.x<0?0:1;break;case qc:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case ws:t.y=t.y-Math.floor(t.y);break;case Un:t.y=t.y<0?0:1;break;case qc:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}get encoding(){return Vr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace===an?Es:Af}set encoding(t){Vr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=t===Es?an:Kn}};Hn.DEFAULT_IMAGE=null;Hn.DEFAULT_MAPPING=vf;Hn.DEFAULT_ANISOTROPY=1;var Ke=class i{constructor(t=0,e=0,n=0,s=1){i.prototype.isVector4=!0,this.x=t,this.y=e,this.z=n,this.w=s}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,s){return this.x=t,this.y=e,this.z=n,this.w=s,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*e+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*e+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*e+a[7]*n+a[11]*s+a[15]*r,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){this.w=2*Math.acos(t.w);let e=Math.sqrt(1-t.w*t.w);return e<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/e,this.y=t.y/e,this.z=t.z/e),this}setAxisAngleFromRotationMatrix(t){let e,n,s,r,c=t.elements,l=c[0],u=c[4],f=c[8],p=c[1],m=c[5],v=c[9],S=c[2],_=c[6],g=c[10];if(Math.abs(u-p)<.01&&Math.abs(f-S)<.01&&Math.abs(v-_)<.01){if(Math.abs(u+p)<.1&&Math.abs(f+S)<.1&&Math.abs(v+_)<.1&&Math.abs(l+m+g-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let M=(l+1)/2,N=(m+1)/2,V=(g+1)/2,O=(u+p)/4,k=(f+S)/4,J=(v+_)/4;return M>N&&M>V?M<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(M),s=O/n,r=k/n):N>V?N<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(N),n=O/s,r=J/s):V<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(V),n=k/r,s=J/r),this.set(n,s,r,e),this}let A=Math.sqrt((_-v)*(_-v)+(f-S)*(f-S)+(p-u)*(p-u));return Math.abs(A)<.001&&(A=1),this.x=(_-v)/A,this.y=(f-S)/A,this.z=(p-u)/A,this.w=Math.acos((l+m+g-1)/2),this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this.w=Math.max(t.w,Math.min(e.w,this.w)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this.w=Math.max(t,Math.min(e,this.w)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},$c=class extends ss{constructor(t=1,e=1,n={}){super(),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=1,this.scissor=new Ke(0,0,t,e),this.scissorTest=!1,this.viewport=new Ke(0,0,t,e);let s={width:t,height:e,depth:1};n.encoding!==void 0&&(Vr("THREE.WebGLRenderTarget: option.encoding has been replaced by option.colorSpace."),n.colorSpace=n.encoding===Es?an:Kn),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Jn,depthBuffer:!0,stencilBuffer:!1,depthTexture:null,samples:0},n),this.texture=new Hn(s,n.mapping,n.wrapS,n.wrapT,n.magFilter,n.minFilter,n.format,n.type,n.anisotropy,n.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.flipY=!1,this.texture.generateMipmaps=n.generateMipmaps,this.texture.internalFormat=n.internalFormat,this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.depthTexture=n.depthTexture,this.samples=n.samples}setSize(t,e,n=1){(this.width!==t||this.height!==e||this.depth!==n)&&(this.width=t,this.height=e,this.depth=n,this.texture.image.width=t,this.texture.image.height=e,this.texture.image.depth=n,this.dispose()),this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.texture=t.texture.clone(),this.texture.isRenderTargetTexture=!0;let e=Object.assign({},t.texture.image);return this.texture.source=new ua(e),this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,t.depthTexture!==null&&(this.depthTexture=t.depthTexture.clone()),this.samples=t.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},Oi=class extends $c{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},fa=class extends Hn{constructor(t=null,e=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ln,this.minFilter=Ln,this.wrapR=Un,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Jc=class extends Hn{constructor(t=null,e=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ln,this.minFilter=Ln,this.wrapR=Un,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var On=class{constructor(t=0,e=0,n=0,s=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=s}static slerpFlat(t,e,n,s,r,a,o){let c=n[s+0],l=n[s+1],u=n[s+2],f=n[s+3],p=r[a+0],m=r[a+1],v=r[a+2],S=r[a+3];if(o===0){t[e+0]=c,t[e+1]=l,t[e+2]=u,t[e+3]=f;return}if(o===1){t[e+0]=p,t[e+1]=m,t[e+2]=v,t[e+3]=S;return}if(f!==S||c!==p||l!==m||u!==v){let _=1-o,g=c*p+l*m+u*v+f*S,A=g>=0?1:-1,M=1-g*g;if(M>Number.EPSILON){let V=Math.sqrt(M),O=Math.atan2(V,g*A);_=Math.sin(_*O)/V,o=Math.sin(o*O)/V}let N=o*A;if(c=c*_+p*N,l=l*_+m*N,u=u*_+v*N,f=f*_+S*N,_===1-o){let V=1/Math.sqrt(c*c+l*l+u*u+f*f);c*=V,l*=V,u*=V,f*=V}}t[e]=c,t[e+1]=l,t[e+2]=u,t[e+3]=f}static multiplyQuaternionsFlat(t,e,n,s,r,a){let o=n[s],c=n[s+1],l=n[s+2],u=n[s+3],f=r[a],p=r[a+1],m=r[a+2],v=r[a+3];return t[e]=o*v+u*f+c*m-l*p,t[e+1]=c*v+u*p+l*f-o*m,t[e+2]=l*v+u*m+o*p-c*f,t[e+3]=u*v-o*f-c*p-l*m,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,s){return this._x=t,this._y=e,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,s=t._y,r=t._z,a=t._order,o=Math.cos,c=Math.sin,l=o(n/2),u=o(s/2),f=o(r/2),p=c(n/2),m=c(s/2),v=c(r/2);switch(a){case"XYZ":this._x=p*u*f+l*m*v,this._y=l*m*f-p*u*v,this._z=l*u*v+p*m*f,this._w=l*u*f-p*m*v;break;case"YXZ":this._x=p*u*f+l*m*v,this._y=l*m*f-p*u*v,this._z=l*u*v-p*m*f,this._w=l*u*f+p*m*v;break;case"ZXY":this._x=p*u*f-l*m*v,this._y=l*m*f+p*u*v,this._z=l*u*v+p*m*f,this._w=l*u*f-p*m*v;break;case"ZYX":this._x=p*u*f-l*m*v,this._y=l*m*f+p*u*v,this._z=l*u*v-p*m*f,this._w=l*u*f+p*m*v;break;case"YZX":this._x=p*u*f+l*m*v,this._y=l*m*f+p*u*v,this._z=l*u*v-p*m*f,this._w=l*u*f-p*m*v;break;case"XZY":this._x=p*u*f-l*m*v,this._y=l*m*f-p*u*v,this._z=l*u*v+p*m*f,this._w=l*u*f+p*m*v;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,s=Math.sin(n);return this._x=t.x*s,this._y=t.y*s,this._z=t.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],s=e[4],r=e[8],a=e[1],o=e[5],c=e[9],l=e[2],u=e[6],f=e[10],p=n+o+f;if(p>0){let m=.5/Math.sqrt(p+1);this._w=.25/m,this._x=(u-c)*m,this._y=(r-l)*m,this._z=(a-s)*m}else if(n>o&&n>f){let m=2*Math.sqrt(1+n-o-f);this._w=(u-c)/m,this._x=.25*m,this._y=(s+a)/m,this._z=(r+l)/m}else if(o>f){let m=2*Math.sqrt(1+o-n-f);this._w=(r-l)/m,this._x=(s+a)/m,this._y=.25*m,this._z=(c+u)/m}else{let m=2*Math.sqrt(1+f-n-o);this._w=(a-s)/m,this._x=(r+l)/m,this._y=(c+u)/m,this._z=.25*m}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<Number.EPSILON?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(gn(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let s=Math.min(1,e/n);return this.slerp(t,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=e._x,c=e._y,l=e._z,u=e._w;return this._x=n*u+a*o+s*l-r*c,this._y=s*u+a*c+r*o-n*l,this._z=r*u+a*l+n*c-s*o,this._w=a*u-n*o-s*c-r*l,this._onChangeCallback(),this}slerp(t,e){if(e===0)return this;if(e===1)return this.copy(t);let n=this._x,s=this._y,r=this._z,a=this._w,o=a*t._w+n*t._x+s*t._y+r*t._z;if(o<0?(this._w=-t._w,this._x=-t._x,this._y=-t._y,this._z=-t._z,o=-o):this.copy(t),o>=1)return this._w=a,this._x=n,this._y=s,this._z=r,this;let c=1-o*o;if(c<=Number.EPSILON){let m=1-e;return this._w=m*a+e*this._w,this._x=m*n+e*this._x,this._y=m*s+e*this._y,this._z=m*r+e*this._z,this.normalize(),this}let l=Math.sqrt(c),u=Math.atan2(l,o),f=Math.sin((1-e)*u)/l,p=Math.sin(e*u)/l;return this._w=a*f+this._w*p,this._x=n*f+this._x*p,this._y=s*f+this._y*p,this._z=r*f+this._z*p,this._onChangeCallback(),this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=Math.random(),e=Math.sqrt(1-t),n=Math.sqrt(t),s=2*Math.PI*Math.random(),r=2*Math.PI*Math.random();return this.set(e*Math.cos(s),n*Math.sin(r),n*Math.cos(r),e*Math.sin(s))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},z=class i{constructor(t=0,e=0,n=0){i.prototype.isVector3=!0,this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(bu.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(bu.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*s,this.y=r[1]*e+r[4]*n+r[7]*s,this.z=r[2]*e+r[5]*n+r[8]*s,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=t.elements,a=1/(r[3]*e+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*e+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*e+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,s=this.z,r=t.x,a=t.y,o=t.z,c=t.w,l=2*(a*s-o*n),u=2*(o*e-r*s),f=2*(r*n-a*e);return this.x=e+c*l+a*f-o*u,this.y=n+c*u+o*l-r*f,this.z=s+c*f+r*u-a*l,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*s,this.y=r[1]*e+r[5]*n+r[9]*s,this.z=r[2]*e+r[6]*n+r[10]*s,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,s=t.y,r=t.z,a=e.x,o=e.y,c=e.z;return this.x=s*c-r*o,this.y=r*a-n*c,this.z=n*o-s*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return xc.copy(this).projectOnVector(t),this.sub(xc)}reflect(t){return this.sub(xc.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(gn(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,s=this.z-t.z;return e*e+n*n+s*s}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let s=Math.sin(e)*t;return this.x=s*Math.sin(n),this.y=Math.cos(e)*t,this.z=s*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),s=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=s,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=(Math.random()-.5)*2,e=Math.random()*Math.PI*2,n=Math.sqrt(1-t**2);return this.x=n*Math.cos(e),this.y=n*Math.sin(e),this.z=t,this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},xc=new z,bu=new On,Bi=class{constructor(t=new z(1/0,1/0,1/0),e=new z(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(oi.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(oi.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=oi.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,oi):oi.fromBufferAttribute(r,a),oi.applyMatrix4(t.matrixWorld),this.expandByPoint(oi);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Ro.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Ro.copy(n.boundingBox)),Ro.applyMatrix4(t.matrixWorld),this.union(Ro)}let s=t.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],e);return this}containsPoint(t){return!(t.x<this.min.x||t.x>this.max.x||t.y<this.min.y||t.y>this.max.y||t.z<this.min.z||t.z>this.max.z)}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return!(t.max.x<this.min.x||t.min.x>this.max.x||t.max.y<this.min.y||t.min.y>this.max.y||t.max.z<this.min.z||t.min.z>this.max.z)}intersectsSphere(t){return this.clampPoint(t.center,oi),oi.distanceToSquared(t.center)<=t.radius*t.radius}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty())return!1;this.getCenter(Dr),Co.subVectors(this.max,Dr),Vs.subVectors(t.a,Dr),Ws.subVectors(t.b,Dr),Xs.subVectors(t.c,Dr),qi.subVectors(Ws,Vs),Yi.subVectors(Xs,Ws),ms.subVectors(Vs,Xs);let e=[0,-qi.z,qi.y,0,-Yi.z,Yi.y,0,-ms.z,ms.y,qi.z,0,-qi.x,Yi.z,0,-Yi.x,ms.z,0,-ms.x,-qi.y,qi.x,0,-Yi.y,Yi.x,0,-ms.y,ms.x,0];return!vc(e,Vs,Ws,Xs,Co)||(e=[1,0,0,0,1,0,0,0,1],!vc(e,Vs,Ws,Xs,Co))?!1:(Po.crossVectors(qi,Yi),e=[Po.x,Po.y,Po.z],vc(e,Vs,Ws,Xs,Co))}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,oi).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(oi).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(Ai[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),Ai[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),Ai[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),Ai[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),Ai[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),Ai[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),Ai[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),Ai[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(Ai),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}},Ai=[new z,new z,new z,new z,new z,new z,new z,new z],oi=new z,Ro=new Bi,Vs=new z,Ws=new z,Xs=new z,qi=new z,Yi=new z,ms=new z,Dr=new z,Co=new z,Po=new z,gs=new z;function vc(i,t,e,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){gs.fromArray(i,r);let o=s.x*Math.abs(gs.x)+s.y*Math.abs(gs.y)+s.z*Math.abs(gs.z),c=t.dot(gs),l=e.dot(gs),u=n.dot(gs);if(Math.max(-Math.max(c,l,u),Math.min(c,l,u))>o)return!1}return!0}var Ep=new Bi,Nr=new z,yc=new z,rs=class{constructor(t=new z,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Ep.setFromPoints(t).getCenter(n);let s=0;for(let r=0,a=t.length;r<a;r++)s=Math.max(s,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(s),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;Nr.subVectors(t,this.center);let e=Nr.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),s=(n-this.radius)*.5;this.center.addScaledVector(Nr,s/n),this.radius+=s}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(yc.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(Nr.copy(t.center).add(yc)),this.expandByPoint(Nr.copy(t.center).sub(yc))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}},Ri=new z,Mc=new z,Io=new z,Zi=new z,Sc=new z,Lo=new z,bc=new z,Kr=class{constructor(t=new z,e=new z(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,Ri)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=Ri.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(Ri.copy(this.origin).addScaledVector(this.direction,e),Ri.distanceToSquared(t))}distanceSqToSegment(t,e,n,s){Mc.copy(t).add(e).multiplyScalar(.5),Io.copy(e).sub(t).normalize(),Zi.copy(this.origin).sub(Mc);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Io),o=Zi.dot(this.direction),c=-Zi.dot(Io),l=Zi.lengthSq(),u=Math.abs(1-a*a),f,p,m,v;if(u>0)if(f=a*c-o,p=a*o-c,v=r*u,f>=0)if(p>=-v)if(p<=v){let S=1/u;f*=S,p*=S,m=f*(f+a*p+2*o)+p*(a*f+p+2*c)+l}else p=r,f=Math.max(0,-(a*p+o)),m=-f*f+p*(p+2*c)+l;else p=-r,f=Math.max(0,-(a*p+o)),m=-f*f+p*(p+2*c)+l;else p<=-v?(f=Math.max(0,-(-a*r+o)),p=f>0?-r:Math.min(Math.max(-r,-c),r),m=-f*f+p*(p+2*c)+l):p<=v?(f=0,p=Math.min(Math.max(-r,-c),r),m=p*(p+2*c)+l):(f=Math.max(0,-(a*r+o)),p=f>0?r:Math.min(Math.max(-r,-c),r),m=-f*f+p*(p+2*c)+l);else p=a>0?-r:r,f=Math.max(0,-(a*p+o)),m=-f*f+p*(p+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,f),s&&s.copy(Mc).addScaledVector(Io,p),m}intersectSphere(t,e){Ri.subVectors(t.center,this.origin);let n=Ri.dot(this.direction),s=Ri.dot(Ri)-n*n,r=t.radius*t.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,e):this.at(o,e)}intersectsSphere(t){return this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,s,r,a,o,c,l=1/this.direction.x,u=1/this.direction.y,f=1/this.direction.z,p=this.origin;return l>=0?(n=(t.min.x-p.x)*l,s=(t.max.x-p.x)*l):(n=(t.max.x-p.x)*l,s=(t.min.x-p.x)*l),u>=0?(r=(t.min.y-p.y)*u,a=(t.max.y-p.y)*u):(r=(t.max.y-p.y)*u,a=(t.min.y-p.y)*u),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),f>=0?(o=(t.min.z-p.z)*f,c=(t.max.z-p.z)*f):(o=(t.max.z-p.z)*f,c=(t.min.z-p.z)*f),n>c||o>s)||((o>n||n!==n)&&(n=o),(c<s||s!==s)&&(s=c),s<0)?null:this.at(n>=0?n:s,e)}intersectsBox(t){return this.intersectBox(t,Ri)!==null}intersectTriangle(t,e,n,s,r){Sc.subVectors(e,t),Lo.subVectors(n,t),bc.crossVectors(Sc,Lo);let a=this.direction.dot(bc),o;if(a>0){if(s)return null;o=1}else if(a<0)o=-1,a=-a;else return null;Zi.subVectors(this.origin,t);let c=o*this.direction.dot(Lo.crossVectors(Zi,Lo));if(c<0)return null;let l=o*this.direction.dot(Sc.cross(Zi));if(l<0||c+l>a)return null;let u=-o*Zi.dot(bc);return u<0?null:this.at(u/a,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Ne=class i{constructor(t,e,n,s,r,a,o,c,l,u,f,p,m,v,S,_){i.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l,u,f,p,m,v,S,_)}set(t,e,n,s,r,a,o,c,l,u,f,p,m,v,S,_){let g=this.elements;return g[0]=t,g[4]=e,g[8]=n,g[12]=s,g[1]=r,g[5]=a,g[9]=o,g[13]=c,g[2]=l,g[6]=u,g[10]=f,g[14]=p,g[3]=m,g[7]=v,g[11]=S,g[15]=_,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){let e=this.elements,n=t.elements,s=1/qs.setFromMatrixColumn(t,0).length(),r=1/qs.setFromMatrixColumn(t,1).length(),a=1/qs.setFromMatrixColumn(t,2).length();return e[0]=n[0]*s,e[1]=n[1]*s,e[2]=n[2]*s,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,s=t.y,r=t.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(s),l=Math.sin(s),u=Math.cos(r),f=Math.sin(r);if(t.order==="XYZ"){let p=a*u,m=a*f,v=o*u,S=o*f;e[0]=c*u,e[4]=-c*f,e[8]=l,e[1]=m+v*l,e[5]=p-S*l,e[9]=-o*c,e[2]=S-p*l,e[6]=v+m*l,e[10]=a*c}else if(t.order==="YXZ"){let p=c*u,m=c*f,v=l*u,S=l*f;e[0]=p+S*o,e[4]=v*o-m,e[8]=a*l,e[1]=a*f,e[5]=a*u,e[9]=-o,e[2]=m*o-v,e[6]=S+p*o,e[10]=a*c}else if(t.order==="ZXY"){let p=c*u,m=c*f,v=l*u,S=l*f;e[0]=p-S*o,e[4]=-a*f,e[8]=v+m*o,e[1]=m+v*o,e[5]=a*u,e[9]=S-p*o,e[2]=-a*l,e[6]=o,e[10]=a*c}else if(t.order==="ZYX"){let p=a*u,m=a*f,v=o*u,S=o*f;e[0]=c*u,e[4]=v*l-m,e[8]=p*l+S,e[1]=c*f,e[5]=S*l+p,e[9]=m*l-v,e[2]=-l,e[6]=o*c,e[10]=a*c}else if(t.order==="YZX"){let p=a*c,m=a*l,v=o*c,S=o*l;e[0]=c*u,e[4]=S-p*f,e[8]=v*f+m,e[1]=f,e[5]=a*u,e[9]=-o*u,e[2]=-l*u,e[6]=m*f+v,e[10]=p-S*f}else if(t.order==="XZY"){let p=a*c,m=a*l,v=o*c,S=o*l;e[0]=c*u,e[4]=-f,e[8]=l*u,e[1]=p*f+S,e[5]=a*u,e[9]=m*f-v,e[2]=v*f-m,e[6]=o*u,e[10]=S*f+p}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(wp,t,Tp)}lookAt(t,e,n){let s=this.elements;return zn.subVectors(t,e),zn.lengthSq()===0&&(zn.z=1),zn.normalize(),$i.crossVectors(n,zn),$i.lengthSq()===0&&(Math.abs(n.z)===1?zn.x+=1e-4:zn.z+=1e-4,zn.normalize(),$i.crossVectors(n,zn)),$i.normalize(),Uo.crossVectors(zn,$i),s[0]=$i.x,s[4]=Uo.x,s[8]=zn.x,s[1]=$i.y,s[5]=Uo.y,s[9]=zn.y,s[2]=$i.z,s[6]=Uo.z,s[10]=zn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],u=n[1],f=n[5],p=n[9],m=n[13],v=n[2],S=n[6],_=n[10],g=n[14],A=n[3],M=n[7],N=n[11],V=n[15],O=s[0],k=s[4],J=s[8],T=s[12],D=s[1],$=s[5],at=s[9],yt=s[13],X=s[2],K=s[6],Q=s[10],it=s[14],dt=s[3],st=s[7],lt=s[11],ht=s[15];return r[0]=a*O+o*D+c*X+l*dt,r[4]=a*k+o*$+c*K+l*st,r[8]=a*J+o*at+c*Q+l*lt,r[12]=a*T+o*yt+c*it+l*ht,r[1]=u*O+f*D+p*X+m*dt,r[5]=u*k+f*$+p*K+m*st,r[9]=u*J+f*at+p*Q+m*lt,r[13]=u*T+f*yt+p*it+m*ht,r[2]=v*O+S*D+_*X+g*dt,r[6]=v*k+S*$+_*K+g*st,r[10]=v*J+S*at+_*Q+g*lt,r[14]=v*T+S*yt+_*it+g*ht,r[3]=A*O+M*D+N*X+V*dt,r[7]=A*k+M*$+N*K+V*st,r[11]=A*J+M*at+N*Q+V*lt,r[15]=A*T+M*yt+N*it+V*ht,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[12],a=t[1],o=t[5],c=t[9],l=t[13],u=t[2],f=t[6],p=t[10],m=t[14],v=t[3],S=t[7],_=t[11],g=t[15];return v*(+r*c*f-s*l*f-r*o*p+n*l*p+s*o*m-n*c*m)+S*(+e*c*m-e*l*p+r*a*p-s*a*m+s*l*u-r*c*u)+_*(+e*l*f-e*o*m-r*a*f+n*a*m+r*o*u-n*l*u)+g*(-s*o*u-e*c*f+e*o*p+s*a*f-n*a*p+n*c*u)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let s=this.elements;return t.isVector3?(s[12]=t.x,s[13]=t.y,s[14]=t.z):(s[12]=t,s[13]=e,s[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8],f=t[9],p=t[10],m=t[11],v=t[12],S=t[13],_=t[14],g=t[15],A=f*_*l-S*p*l+S*c*m-o*_*m-f*c*g+o*p*g,M=v*p*l-u*_*l-v*c*m+a*_*m+u*c*g-a*p*g,N=u*S*l-v*f*l+v*o*m-a*S*m-u*o*g+a*f*g,V=v*f*c-u*S*c-v*o*p+a*S*p+u*o*_-a*f*_,O=e*A+n*M+s*N+r*V;if(O===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let k=1/O;return t[0]=A*k,t[1]=(S*p*r-f*_*r-S*s*m+n*_*m+f*s*g-n*p*g)*k,t[2]=(o*_*r-S*c*r+S*s*l-n*_*l-o*s*g+n*c*g)*k,t[3]=(f*c*r-o*p*r-f*s*l+n*p*l+o*s*m-n*c*m)*k,t[4]=M*k,t[5]=(u*_*r-v*p*r+v*s*m-e*_*m-u*s*g+e*p*g)*k,t[6]=(v*c*r-a*_*r-v*s*l+e*_*l+a*s*g-e*c*g)*k,t[7]=(a*p*r-u*c*r+u*s*l-e*p*l-a*s*m+e*c*m)*k,t[8]=N*k,t[9]=(v*f*r-u*S*r-v*n*m+e*S*m+u*n*g-e*f*g)*k,t[10]=(a*S*r-v*o*r+v*n*l-e*S*l-a*n*g+e*o*g)*k,t[11]=(u*o*r-a*f*r-u*n*l+e*f*l+a*n*m-e*o*m)*k,t[12]=V*k,t[13]=(u*S*s-v*f*s+v*n*p-e*S*p-u*n*_+e*f*_)*k,t[14]=(v*o*s-a*S*s-v*n*c+e*S*c+a*n*_-e*o*_)*k,t[15]=(a*f*s-u*o*s+u*n*c-e*f*c-a*n*p+e*o*p)*k,this}scale(t){let e=this.elements,n=t.x,s=t.y,r=t.z;return e[0]*=n,e[4]*=s,e[8]*=r,e[1]*=n,e[5]*=s,e[9]*=r,e[2]*=n,e[6]*=s,e[10]*=r,e[3]*=n,e[7]*=s,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],s=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,s))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),s=Math.sin(e),r=1-n,a=t.x,o=t.y,c=t.z,l=r*a,u=r*o;return this.set(l*a+n,l*o-s*c,l*c+s*o,0,l*o+s*c,u*o+n,u*c-s*a,0,l*c-s*o,u*c+s*a,r*c*c+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,s,r,a){return this.set(1,n,r,0,t,1,a,0,e,s,1,0,0,0,0,1),this}compose(t,e,n){let s=this.elements,r=e._x,a=e._y,o=e._z,c=e._w,l=r+r,u=a+a,f=o+o,p=r*l,m=r*u,v=r*f,S=a*u,_=a*f,g=o*f,A=c*l,M=c*u,N=c*f,V=n.x,O=n.y,k=n.z;return s[0]=(1-(S+g))*V,s[1]=(m+N)*V,s[2]=(v-M)*V,s[3]=0,s[4]=(m-N)*O,s[5]=(1-(p+g))*O,s[6]=(_+A)*O,s[7]=0,s[8]=(v+M)*k,s[9]=(_-A)*k,s[10]=(1-(p+S))*k,s[11]=0,s[12]=t.x,s[13]=t.y,s[14]=t.z,s[15]=1,this}decompose(t,e,n){let s=this.elements,r=qs.set(s[0],s[1],s[2]).length(),a=qs.set(s[4],s[5],s[6]).length(),o=qs.set(s[8],s[9],s[10]).length();this.determinant()<0&&(r=-r),t.x=s[12],t.y=s[13],t.z=s[14],ai.copy(this);let l=1/r,u=1/a,f=1/o;return ai.elements[0]*=l,ai.elements[1]*=l,ai.elements[2]*=l,ai.elements[4]*=u,ai.elements[5]*=u,ai.elements[6]*=u,ai.elements[8]*=f,ai.elements[9]*=f,ai.elements[10]*=f,e.setFromRotationMatrix(ai),n.x=r,n.y=a,n.z=o,this}makePerspective(t,e,n,s,r,a,o=Di){let c=this.elements,l=2*r/(e-t),u=2*r/(n-s),f=(e+t)/(e-t),p=(n+s)/(n-s),m,v;if(o===Di)m=-(a+r)/(a-r),v=-2*a*r/(a-r);else if(o===ca)m=-a/(a-r),v=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=l,c[4]=0,c[8]=f,c[12]=0,c[1]=0,c[5]=u,c[9]=p,c[13]=0,c[2]=0,c[6]=0,c[10]=m,c[14]=v,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,s,r,a,o=Di){let c=this.elements,l=1/(e-t),u=1/(n-s),f=1/(a-r),p=(e+t)*l,m=(n+s)*u,v,S;if(o===Di)v=(a+r)*f,S=-2*f;else if(o===ca)v=r*f,S=-1*f;else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=2*l,c[4]=0,c[8]=0,c[12]=-p,c[1]=0,c[5]=2*u,c[9]=0,c[13]=-m,c[2]=0,c[6]=0,c[10]=S,c[14]=-v,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<16;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},qs=new z,ai=new Ne,wp=new z(0,0,0),Tp=new z(1,1,1),$i=new z,Uo=new z,zn=new z,Eu=new Ne,wu=new On,os=class i{constructor(t=0,e=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=s}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,s=this._order){return this._x=t,this._y=e,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let s=t.elements,r=s[0],a=s[4],o=s[8],c=s[1],l=s[5],u=s[9],f=s[2],p=s[6],m=s[10];switch(e){case"XYZ":this._y=Math.asin(gn(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,m),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(p,l),this._z=0);break;case"YXZ":this._x=Math.asin(-gn(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,m),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin(gn(p,-1,1)),Math.abs(p)<.9999999?(this._y=Math.atan2(-f,m),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-gn(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(p,m),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(gn(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-u,l),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(o,m));break;case"XZY":this._z=Math.asin(-gn(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(p,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-u,m),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Eu.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Eu,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return wu.setFromEuler(this),this.setFromQuaternion(wu,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};os.DEFAULT_ORDER="XYZ";var jr=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Ap=0,Tu=new z,Ys=new On,Ci=new Ne,Do=new z,Fr=new z,Rp=new z,Cp=new On,Au=new z(1,0,0),Ru=new z(0,1,0),Cu=new z(0,0,1),Pp={type:"added"},Ip={type:"removed"},An=class i extends ss{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Ap++}),this.uuid=Us(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let t=new z,e=new os,n=new On,s=new z(1,1,1);function r(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Ne},normalMatrix:{value:new Te}}),this.matrix=new Ne,this.matrixWorld=new Ne,this.matrixAutoUpdate=i.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=i.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new jr,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Ys.setFromAxisAngle(t,e),this.quaternion.multiply(Ys),this}rotateOnWorldAxis(t,e){return Ys.setFromAxisAngle(t,e),this.quaternion.premultiply(Ys),this}rotateX(t){return this.rotateOnAxis(Au,t)}rotateY(t){return this.rotateOnAxis(Ru,t)}rotateZ(t){return this.rotateOnAxis(Cu,t)}translateOnAxis(t,e){return Tu.copy(t).applyQuaternion(this.quaternion),this.position.add(Tu.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Au,t)}translateY(t){return this.translateOnAxis(Ru,t)}translateZ(t){return this.translateOnAxis(Cu,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(Ci.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Do.copy(t):Do.set(t,e,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Fr.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Ci.lookAt(Fr,Do,this.up):Ci.lookAt(Do,Fr,this.up),this.quaternion.setFromRotationMatrix(Ci),s&&(Ci.extractRotation(s.matrixWorld),Ys.setFromRotationMatrix(Ci),this.quaternion.premultiply(Ys.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.parent!==null&&t.parent.remove(t),t.parent=this,this.children.push(t),t.dispatchEvent(Pp)):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(Ip)),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),Ci.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),Ci.multiply(t.parent.matrixWorld)),t.applyMatrix4(Ci),this.add(t),t.updateWorldMatrix(!1,!0),this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Fr,t,Rp),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Fr,Cp,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}traverse(t){t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,s=e.length;n<s;n++){let r=e[n];(r.matrixWorldAutoUpdate===!0||t===!0)&&r.updateMatrixWorld(t)}}updateWorldMatrix(t,e){let n=this.parent;if(t===!0&&n!==null&&n.matrixWorldAutoUpdate===!0&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),e===!0){let s=this.children;for(let r=0,a=s.length;r<a;r++){let o=s[r];o.matrixWorldAutoUpdate===!0&&o.updateWorldMatrix(!1,!0)}}}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.6,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,this.name!==""&&(s.name=this.name),this.castShadow===!0&&(s.castShadow=!0),this.receiveShadow===!0&&(s.receiveShadow=!0),this.visible===!1&&(s.visible=!1),this.frustumCulled===!1&&(s.frustumCulled=!1),this.renderOrder!==0&&(s.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(s.matrixAutoUpdate=!1),this.isInstancedMesh&&(s.type="InstancedMesh",s.count=this.count,s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.visibility=this._visibility,s.active=this._active,s.bounds=this._bounds.map(o=>({boxInitialized:o.boxInitialized,boxMin:o.box.min.toArray(),boxMax:o.box.max.toArray(),sphereInitialized:o.sphereInitialized,sphereRadius:o.sphere.radius,sphereCenter:o.sphere.center.toArray()})),s.maxGeometryCount=this._maxGeometryCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.geometryCount=this._geometryCount,s.matricesTexture=this._matricesTexture.toJSON(t),this.boundingSphere!==null&&(s.boundingSphere={center:s.boundingSphere.center.toArray(),radius:s.boundingSphere.radius}),this.boundingBox!==null&&(s.boundingBox={min:s.boundingBox.min.toArray(),max:s.boundingBox.max.toArray()}));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(t)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,u=c.length;l<u;l++){let f=c[l];r(t.shapes,f)}else r(t.shapes,c)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(t.materials,this.material[c]));s.material=o}else s.material=r(t.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];s.animations.push(r(t.animations,c))}}if(e){let o=a(t.geometries),c=a(t.materials),l=a(t.textures),u=a(t.images),f=a(t.shapes),p=a(t.skeletons),m=a(t.animations),v=a(t.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),u.length>0&&(n.images=u),f.length>0&&(n.shapes=f),p.length>0&&(n.skeletons=p),m.length>0&&(n.animations=m),v.length>0&&(n.nodes=v)}return n.object=s,n;function a(o){let c=[];for(let l in o){let u=o[l];delete u.metadata,c.push(u)}return c}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let s=t.children[n];this.add(s.clone())}return this}};An.DEFAULT_UP=new z(0,1,0);An.DEFAULT_MATRIX_AUTO_UPDATE=!0;An.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var ci=new z,Pi=new z,Ec=new z,Ii=new z,Zs=new z,$s=new z,Pu=new z,wc=new z,Tc=new z,Ac=new z,No=!1,rr=class i{constructor(t=new z,e=new z,n=new z){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,s){s.subVectors(n,e),ci.subVectors(t,e),s.cross(ci);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(t,e,n,s,r){ci.subVectors(s,e),Pi.subVectors(n,e),Ec.subVectors(t,e);let a=ci.dot(ci),o=ci.dot(Pi),c=ci.dot(Ec),l=Pi.dot(Pi),u=Pi.dot(Ec),f=a*l-o*o;if(f===0)return r.set(0,0,0),null;let p=1/f,m=(l*c-o*u)*p,v=(a*u-o*c)*p;return r.set(1-m-v,v,m)}static containsPoint(t,e,n,s){return this.getBarycoord(t,e,n,s,Ii)===null?!1:Ii.x>=0&&Ii.y>=0&&Ii.x+Ii.y<=1}static getUV(t,e,n,s,r,a,o,c){return No===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),No=!0),this.getInterpolation(t,e,n,s,r,a,o,c)}static getInterpolation(t,e,n,s,r,a,o,c){return this.getBarycoord(t,e,n,s,Ii)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,Ii.x),c.addScaledVector(a,Ii.y),c.addScaledVector(o,Ii.z),c)}static isFrontFacing(t,e,n,s){return ci.subVectors(n,e),Pi.subVectors(t,e),ci.cross(Pi).dot(s)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,s){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[s]),this}setFromAttributeAndIndices(t,e,n,s){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,s),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return ci.subVectors(this.c,this.b),Pi.subVectors(this.a,this.b),ci.cross(Pi).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return i.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return i.getBarycoord(t,this.a,this.b,this.c,e)}getUV(t,e,n,s,r){return No===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),No=!0),i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}getInterpolation(t,e,n,s,r){return i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}containsPoint(t){return i.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return i.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,s=this.b,r=this.c,a,o;Zs.subVectors(s,n),$s.subVectors(r,n),wc.subVectors(t,n);let c=Zs.dot(wc),l=$s.dot(wc);if(c<=0&&l<=0)return e.copy(n);Tc.subVectors(t,s);let u=Zs.dot(Tc),f=$s.dot(Tc);if(u>=0&&f<=u)return e.copy(s);let p=c*f-u*l;if(p<=0&&c>=0&&u<=0)return a=c/(c-u),e.copy(n).addScaledVector(Zs,a);Ac.subVectors(t,r);let m=Zs.dot(Ac),v=$s.dot(Ac);if(v>=0&&m<=v)return e.copy(r);let S=m*l-c*v;if(S<=0&&l>=0&&v<=0)return o=l/(l-v),e.copy(n).addScaledVector($s,o);let _=u*v-m*f;if(_<=0&&f-u>=0&&m-v>=0)return Pu.subVectors(r,s),o=(f-u)/(f-u+(m-v)),e.copy(s).addScaledVector(Pu,o);let g=1/(_+S+p);return a=S*g,o=p*g,e.copy(n).addScaledVector(Zs,a).addScaledVector($s,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},If={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ji={h:0,s:0,l:0},Fo={h:0,s:0,l:0};function Rc(i,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?i+(t-i)*6*e:e<1/2?t:e<2/3?i+(t-i)*6*(2/3-e):i}var pe=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let s=t;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=an){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,Ge.toWorkingColorSpace(this,e),this}setRGB(t,e,n,s=Ge.workingColorSpace){return this.r=t,this.g=e,this.b=n,Ge.toWorkingColorSpace(this,s),this}setHSL(t,e,n,s=Ge.workingColorSpace){if(t=Bl(t,1),e=gn(e,0,1),n=gn(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,a=2*n-r;this.r=Rc(a,r,t+1/3),this.g=Rc(a,r,t),this.b=Rc(a,r,t-1/3)}return Ge.toWorkingColorSpace(this,s),this}setStyle(t,e=an){function n(r){r!==void 0&&parseFloat(r)<1&&console.warn("THREE.Color: Alpha component of "+t+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseInt(r[1],10))/100,Math.min(100,parseInt(r[2],10))/100,Math.min(100,parseInt(r[3],10))/100,e);break;case"hsl":case"hsla":if(r=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:console.warn("THREE.Color: Unknown color model "+t)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);console.warn("THREE.Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=an){let n=If[t.toLowerCase()];return n!==void 0?this.setHex(n,e):console.warn("THREE.Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=hr(t.r),this.g=hr(t.g),this.b=hr(t.b),this}copyLinearToSRGB(t){return this.r=gc(t.r),this.g=gc(t.g),this.b=gc(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=an){return Ge.fromWorkingColorSpace(En.copy(this),t),Math.round(gn(En.r*255,0,255))*65536+Math.round(gn(En.g*255,0,255))*256+Math.round(gn(En.b*255,0,255))}getHexString(t=an){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=Ge.workingColorSpace){Ge.fromWorkingColorSpace(En.copy(this),e);let n=En.r,s=En.g,r=En.b,a=Math.max(n,s,r),o=Math.min(n,s,r),c,l,u=(o+a)/2;if(o===a)c=0,l=0;else{let f=a-o;switch(l=u<=.5?f/(a+o):f/(2-a-o),a){case n:c=(s-r)/f+(s<r?6:0);break;case s:c=(r-n)/f+2;break;case r:c=(n-s)/f+4;break}c/=6}return t.h=c,t.s=l,t.l=u,t}getRGB(t,e=Ge.workingColorSpace){return Ge.fromWorkingColorSpace(En.copy(this),e),t.r=En.r,t.g=En.g,t.b=En.b,t}getStyle(t=an){Ge.fromWorkingColorSpace(En.copy(this),t);let e=En.r,n=En.g,s=En.b;return t!==an?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(t,e,n){return this.getHSL(Ji),this.setHSL(Ji.h+t,Ji.s+e,Ji.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Ji),t.getHSL(Fo);let n=Gr(Ji.h,Fo.h,e),s=Gr(Ji.s,Fo.s,e),r=Gr(Ji.l,Fo.l,e);return this.setHSL(n,s,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,s=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*s,this.g=r[1]*e+r[4]*n+r[7]*s,this.b=r[2]*e+r[5]*n+r[8]*s,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},En=new pe;pe.NAMES=If;var Lp=0,yi=class extends ss{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Lp++}),this.uuid=Us(),this.name="",this.type="Material",this.blending=lr,this.side=is,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Gc,this.blendDst=Vc,this.blendEquation=ys,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new pe(0,0,0),this.blendAlpha=0,this.depthFunc=na,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=gu,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Hs,this.stencilZFail=Hs,this.stencilZPass=Hs,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBuild(){}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Material: parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){console.warn(`THREE.Material: '${e}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.6,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==lr&&(n.blending=this.blending),this.side!==is&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==Gc&&(n.blendSrc=this.blendSrc),this.blendDst!==Vc&&(n.blendDst=this.blendDst),this.blendEquation!==ys&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==na&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==gu&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==Hs&&(n.stencilFail=this.stencilFail),this.stencilZFail!==Hs&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==Hs&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let c=r[o];delete c.metadata,a.push(c)}return a}if(e){let r=s(t.textures),a=s(t.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let s=e.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}},Ts=class extends yi{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new pe(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.combine=xf,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}};var hn=new z,Oo=new St,yn=class{constructor(t,e,n=!1){if(Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=_u,this._updateRange={offset:0,count:-1},this.updateRanges=[],this.gpuType=ji,this.version=0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}get updateRange(){return console.warn("THREE.BufferAttribute: updateRange() is deprecated and will be removed in r169. Use addUpdateRange() instead."),this._updateRange}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[t+s]=e.array[n+s];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Oo.fromBufferAttribute(this,e),Oo.applyMatrix3(t),this.setXY(e,Oo.x,Oo.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)hn.fromBufferAttribute(this,e),hn.applyMatrix3(t),this.setXYZ(e,hn.x,hn.y,hn.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)hn.fromBufferAttribute(this,e),hn.applyMatrix4(t),this.setXYZ(e,hn.x,hn.y,hn.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)hn.fromBufferAttribute(this,e),hn.applyNormalMatrix(t),this.setXYZ(e,hn.x,hn.y,hn.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)hn.fromBufferAttribute(this,e),hn.transformDirection(t),this.setXYZ(e,hn.x,hn.y,hn.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=sr(n,this.array)),n}setComponent(t,e,n){return this.normalized&&(n=Pn(n,this.array)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=sr(e,this.array)),e}setX(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=sr(e,this.array)),e}setY(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=sr(e,this.array)),e}setZ(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=sr(e,this.array)),e}setW(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,s){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array),s=Pn(s,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this}setXYZW(t,e,n,s,r){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array),s=Pn(s,this.array),r=Pn(r,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(t.name=this.name),this.usage!==_u&&(t.usage=this.usage),t}};var da=class extends yn{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var pa=class extends yn{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var me=class extends yn{constructor(t,e,n){super(new Float32Array(t),e,n)}};var Up=0,$n=new Ne,Cc=new An,Js=new z,kn=new Bi,Or=new Bi,mn=new z,je=class i extends ss{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Up++}),this.uuid=Us(),this.name="",this.type="BufferGeometry",this.index=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Pf(t)?pa:da)(t,1):this.index=t,this}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Te().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(t),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(t){return $n.makeRotationFromQuaternion(t),this.applyMatrix4($n),this}rotateX(t){return $n.makeRotationX(t),this.applyMatrix4($n),this}rotateY(t){return $n.makeRotationY(t),this.applyMatrix4($n),this}rotateZ(t){return $n.makeRotationZ(t),this.applyMatrix4($n),this}translate(t,e,n){return $n.makeTranslation(t,e,n),this.applyMatrix4($n),this}scale(t,e,n){return $n.makeScale(t,e,n),this.applyMatrix4($n),this}lookAt(t){return Cc.lookAt(t),Cc.updateMatrix(),this.applyMatrix4(Cc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Js).negate(),this.translate(Js.x,Js.y,Js.z),this}setFromPoints(t){let e=[];for(let n=0,s=t.length;n<s;n++){let r=t[n];e.push(r.x,r.y,r.z||0)}return this.setAttribute("position",new me(e,3)),this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Bi);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingBox.set(new z(-1/0,-1/0,-1/0),new z(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,s=e.length;n<s;n++){let r=e[n];kn.setFromBufferAttribute(r),this.morphTargetsRelative?(mn.addVectors(this.boundingBox.min,kn.min),this.boundingBox.expandByPoint(mn),mn.addVectors(this.boundingBox.max,kn.max),this.boundingBox.expandByPoint(mn)):(this.boundingBox.expandByPoint(kn.min),this.boundingBox.expandByPoint(kn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new rs);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingSphere.set(new z,1/0);return}if(t){let n=this.boundingSphere.center;if(kn.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];Or.setFromBufferAttribute(o),this.morphTargetsRelative?(mn.addVectors(kn.min,Or.min),kn.expandByPoint(mn),mn.addVectors(kn.max,Or.max),kn.expandByPoint(mn)):(kn.expandByPoint(Or.min),kn.expandByPoint(Or.max))}kn.getCenter(n);let s=0;for(let r=0,a=t.count;r<a;r++)mn.fromBufferAttribute(t,r),s=Math.max(s,n.distanceToSquared(mn));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],c=this.morphTargetsRelative;for(let l=0,u=o.count;l<u;l++)mn.fromBufferAttribute(o,l),c&&(Js.fromBufferAttribute(t,l),mn.add(Js)),s=Math.max(s,n.distanceToSquared(mn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.array,s=e.position.array,r=e.normal.array,a=e.uv.array,o=s.length/3;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new yn(new Float32Array(4*o),4));let c=this.getAttribute("tangent").array,l=[],u=[];for(let D=0;D<o;D++)l[D]=new z,u[D]=new z;let f=new z,p=new z,m=new z,v=new St,S=new St,_=new St,g=new z,A=new z;function M(D,$,at){f.fromArray(s,D*3),p.fromArray(s,$*3),m.fromArray(s,at*3),v.fromArray(a,D*2),S.fromArray(a,$*2),_.fromArray(a,at*2),p.sub(f),m.sub(f),S.sub(v),_.sub(v);let yt=1/(S.x*_.y-_.x*S.y);isFinite(yt)&&(g.copy(p).multiplyScalar(_.y).addScaledVector(m,-S.y).multiplyScalar(yt),A.copy(m).multiplyScalar(S.x).addScaledVector(p,-_.x).multiplyScalar(yt),l[D].add(g),l[$].add(g),l[at].add(g),u[D].add(A),u[$].add(A),u[at].add(A))}let N=this.groups;N.length===0&&(N=[{start:0,count:n.length}]);for(let D=0,$=N.length;D<$;++D){let at=N[D],yt=at.start,X=at.count;for(let K=yt,Q=yt+X;K<Q;K+=3)M(n[K+0],n[K+1],n[K+2])}let V=new z,O=new z,k=new z,J=new z;function T(D){k.fromArray(r,D*3),J.copy(k);let $=l[D];V.copy($),V.sub(k.multiplyScalar(k.dot($))).normalize(),O.crossVectors(J,$);let yt=O.dot(u[D])<0?-1:1;c[D*4]=V.x,c[D*4+1]=V.y,c[D*4+2]=V.z,c[D*4+3]=yt}for(let D=0,$=N.length;D<$;++D){let at=N[D],yt=at.start,X=at.count;for(let K=yt,Q=yt+X;K<Q;K+=3)T(n[K+0]),T(n[K+1]),T(n[K+2])}}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new yn(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let p=0,m=n.count;p<m;p++)n.setXYZ(p,0,0,0);let s=new z,r=new z,a=new z,o=new z,c=new z,l=new z,u=new z,f=new z;if(t)for(let p=0,m=t.count;p<m;p+=3){let v=t.getX(p+0),S=t.getX(p+1),_=t.getX(p+2);s.fromBufferAttribute(e,v),r.fromBufferAttribute(e,S),a.fromBufferAttribute(e,_),u.subVectors(a,r),f.subVectors(s,r),u.cross(f),o.fromBufferAttribute(n,v),c.fromBufferAttribute(n,S),l.fromBufferAttribute(n,_),o.add(u),c.add(u),l.add(u),n.setXYZ(v,o.x,o.y,o.z),n.setXYZ(S,c.x,c.y,c.z),n.setXYZ(_,l.x,l.y,l.z)}else for(let p=0,m=e.count;p<m;p+=3)s.fromBufferAttribute(e,p+0),r.fromBufferAttribute(e,p+1),a.fromBufferAttribute(e,p+2),u.subVectors(a,r),f.subVectors(s,r),u.cross(f),n.setXYZ(p+0,u.x,u.y,u.z),n.setXYZ(p+1,u.x,u.y,u.z),n.setXYZ(p+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)mn.fromBufferAttribute(t,e),mn.normalize(),t.setXYZ(e,mn.x,mn.y,mn.z)}toNonIndexed(){function t(o,c){let l=o.array,u=o.itemSize,f=o.normalized,p=new l.constructor(c.length*u),m=0,v=0;for(let S=0,_=c.length;S<_;S++){o.isInterleavedBufferAttribute?m=c[S]*o.data.stride+o.offset:m=c[S]*u;for(let g=0;g<u;g++)p[v++]=l[m++]}return new yn(p,u,f)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new i,n=this.index.array,s=this.attributes;for(let o in s){let c=s[o],l=t(c,n);e.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let u=0,f=l.length;u<f;u++){let p=l[u],m=t(p,n);c.push(m)}e.morphAttributes[o]=c}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];e.addGroup(l.start,l.count,l.materialIndex)}return e}toJSON(){let t={metadata:{version:4.6,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.type,this.name!==""&&(t.name=this.name),Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(t[l]=c[l]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let c in n){let l=n[c];t.data.attributes[c]=l.toJSON(t.data)}let s={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],u=[];for(let f=0,p=l.length;f<p;f++){let m=l[f];u.push(m.toJSON(t.data))}u.length>0&&(s[c]=u,r=!0)}r&&(t.data.morphAttributes=s,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere={center:o.center.toArray(),radius:o.radius}),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone(e));let s=t.attributes;for(let l in s){let u=s[l];this.setAttribute(l,u.clone(e))}let r=t.morphAttributes;for(let l in r){let u=[],f=r[l];for(let p=0,m=f.length;p<m;p++)u.push(f[p].clone(e));this.morphAttributes[l]=u}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let l=0,u=a.length;l<u;l++){let f=a[l];this.addGroup(f.start,f.count,f.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=t.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},Iu=new Ne,_s=new Kr,Bo=new rs,Lu=new z,Ks=new z,js=new z,Qs=new z,Pc=new z,zo=new z,ko=new St,Ho=new St,Go=new St,Uu=new z,Du=new z,Nu=new z,Vo=new z,Wo=new z,De=class extends An{constructor(t=new je,e=new Ts){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=t.morphTargetInfluences.slice()),t.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary)),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){let n=this.geometry,s=n.attributes.position,r=n.morphAttributes.position,a=n.morphTargetsRelative;e.fromBufferAttribute(s,t);let o=this.morphTargetInfluences;if(r&&o){zo.set(0,0,0);for(let c=0,l=r.length;c<l;c++){let u=o[c],f=r[c];u!==0&&(Pc.fromBufferAttribute(f,t),a?zo.addScaledVector(Pc,u):zo.addScaledVector(Pc.sub(e),u))}e.add(zo)}return e}raycast(t,e){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Bo.copy(n.boundingSphere),Bo.applyMatrix4(r),_s.copy(t.ray).recast(t.near),!(Bo.containsPoint(_s.origin)===!1&&(_s.intersectSphere(Bo,Lu)===null||_s.origin.distanceToSquared(Lu)>(t.far-t.near)**2))&&(Iu.copy(r).invert(),_s.copy(t.ray).applyMatrix4(Iu),!(n.boundingBox!==null&&_s.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,_s)))}_computeIntersections(t,e,n){let s,r=this.geometry,a=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,u=r.attributes.uv1,f=r.attributes.normal,p=r.groups,m=r.drawRange;if(o!==null)if(Array.isArray(a))for(let v=0,S=p.length;v<S;v++){let _=p[v],g=a[_.materialIndex],A=Math.max(_.start,m.start),M=Math.min(o.count,Math.min(_.start+_.count,m.start+m.count));for(let N=A,V=M;N<V;N+=3){let O=o.getX(N),k=o.getX(N+1),J=o.getX(N+2);s=Xo(this,g,t,n,l,u,f,O,k,J),s&&(s.faceIndex=Math.floor(N/3),s.face.materialIndex=_.materialIndex,e.push(s))}}else{let v=Math.max(0,m.start),S=Math.min(o.count,m.start+m.count);for(let _=v,g=S;_<g;_+=3){let A=o.getX(_),M=o.getX(_+1),N=o.getX(_+2);s=Xo(this,a,t,n,l,u,f,A,M,N),s&&(s.faceIndex=Math.floor(_/3),e.push(s))}}else if(c!==void 0)if(Array.isArray(a))for(let v=0,S=p.length;v<S;v++){let _=p[v],g=a[_.materialIndex],A=Math.max(_.start,m.start),M=Math.min(c.count,Math.min(_.start+_.count,m.start+m.count));for(let N=A,V=M;N<V;N+=3){let O=N,k=N+1,J=N+2;s=Xo(this,g,t,n,l,u,f,O,k,J),s&&(s.faceIndex=Math.floor(N/3),s.face.materialIndex=_.materialIndex,e.push(s))}}else{let v=Math.max(0,m.start),S=Math.min(c.count,m.start+m.count);for(let _=v,g=S;_<g;_+=3){let A=_,M=_+1,N=_+2;s=Xo(this,a,t,n,l,u,f,A,M,N),s&&(s.faceIndex=Math.floor(_/3),e.push(s))}}}};function Dp(i,t,e,n,s,r,a,o){let c;if(t.side===Tn?c=n.intersectTriangle(a,r,s,!0,o):c=n.intersectTriangle(s,r,a,t.side===is,o),c===null)return null;Wo.copy(o),Wo.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(Wo);return l<e.near||l>e.far?null:{distance:l,point:Wo.clone(),object:i}}function Xo(i,t,e,n,s,r,a,o,c,l){i.getVertexPosition(o,Ks),i.getVertexPosition(c,js),i.getVertexPosition(l,Qs);let u=Dp(i,t,e,n,Ks,js,Qs,Vo);if(u){s&&(ko.fromBufferAttribute(s,o),Ho.fromBufferAttribute(s,c),Go.fromBufferAttribute(s,l),u.uv=rr.getInterpolation(Vo,Ks,js,Qs,ko,Ho,Go,new St)),r&&(ko.fromBufferAttribute(r,o),Ho.fromBufferAttribute(r,c),Go.fromBufferAttribute(r,l),u.uv1=rr.getInterpolation(Vo,Ks,js,Qs,ko,Ho,Go,new St),u.uv2=u.uv1),a&&(Uu.fromBufferAttribute(a,o),Du.fromBufferAttribute(a,c),Nu.fromBufferAttribute(a,l),u.normal=rr.getInterpolation(Vo,Ks,js,Qs,Uu,Du,Nu,new z),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let f={a:o,b:c,c:l,normal:new z,materialIndex:0};rr.getNormal(Ks,js,Qs,f.normal),u.face=f}return u}var Ie=class i extends je{constructor(t=1,e=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let c=[],l=[],u=[],f=[],p=0,m=0;v("z","y","x",-1,-1,n,e,t,a,r,0),v("z","y","x",1,-1,n,e,-t,a,r,1),v("x","z","y",1,1,t,n,e,s,a,2),v("x","z","y",1,-1,t,n,-e,s,a,3),v("x","y","z",1,-1,t,e,n,s,r,4),v("x","y","z",-1,-1,t,e,-n,s,r,5),this.setIndex(c),this.setAttribute("position",new me(l,3)),this.setAttribute("normal",new me(u,3)),this.setAttribute("uv",new me(f,2));function v(S,_,g,A,M,N,V,O,k,J,T){let D=N/k,$=V/J,at=N/2,yt=V/2,X=O/2,K=k+1,Q=J+1,it=0,dt=0,st=new z;for(let lt=0;lt<Q;lt++){let ht=lt*$-yt;for(let Ft=0;Ft<K;Ft++){let rt=Ft*D-at;st[S]=rt*A,st[_]=ht*M,st[g]=X,l.push(st.x,st.y,st.z),st[S]=0,st[_]=0,st[g]=O>0?1:-1,u.push(st.x,st.y,st.z),f.push(Ft/k),f.push(1-lt/J),it+=1}}for(let lt=0;lt<J;lt++)for(let ht=0;ht<k;ht++){let Ft=p+ht+K*lt,rt=p+ht+K*(lt+1),ft=p+(ht+1)+K*(lt+1),Ot=p+(ht+1)+K*lt;c.push(Ft,rt,Ot),c.push(rt,ft,Ot),dt+=6}o.addGroup(m,dt,T),m+=dt,p+=it}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};function gr(i){let t={};for(let e in i){t[e]={};for(let n in i[e]){let s=i[e][n];s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)?s.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=s.clone():Array.isArray(s)?t[e][n]=s.slice():t[e][n]=s}}return t}function In(i){let t={};for(let e=0;e<i.length;e++){let n=gr(i[e]);for(let s in n)t[s]=n[s]}return t}function Np(i){let t=[];for(let e=0;e<i.length;e++)t.push(i[e].clone());return t}function Lf(i){return i.getRenderTarget()===null?i.outputColorSpace:Ge.workingColorSpace}var zl={clone:gr,merge:In},Fp=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Op=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Mn=class extends yi{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Fp,this.fragmentShader=Op,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={derivatives:!1,fragDepth:!1,drawBuffers:!1,shaderTextureLOD:!1,clipCullDistance:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=gr(t.uniforms),this.uniformsGroups=Np(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?e.uniforms[s]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[s]={type:"m4",value:a.toArray()}:e.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}},ma=class extends An{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ne,this.projectionMatrix=new Ne,this.projectionMatrixInverse=new Ne,this.coordinateSystem=Di}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(t,e){super.updateWorldMatrix(t,e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},wn=class extends ma{constructor(t=50,e=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=$r*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Hr*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return $r*2*Math.atan(Math.tan(Hr*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}setViewOffset(t,e,n,s,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Hr*.5*this.fov)/this.zoom,n=2*e,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;r+=a.offsetX*s/c,e-=a.offsetY*n/l,s*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,e,e-n,t,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},tr=-90,er=1,Kc=class extends An{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new wn(tr,er,t,e);s.layers=this.layers,this.add(s);let r=new wn(tr,er,t,e);r.layers=this.layers,this.add(r);let a=new wn(tr,er,t,e);a.layers=this.layers,this.add(a);let o=new wn(tr,er,t,e);o.layers=this.layers,this.add(o);let c=new wn(tr,er,t,e);c.layers=this.layers,this.add(c);let l=new wn(tr,er,t,e);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,s,r,a,o,c]=e;for(let l of e)this.remove(l);if(t===Di)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(t===ca)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let l of e)this.add(l),l.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,c,l,u]=this.children,f=t.getRenderTarget(),p=t.getActiveCubeFace(),m=t.getActiveMipmapLevel(),v=t.xr.enabled;t.xr.enabled=!1;let S=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,t.setRenderTarget(n,0,s),t.render(e,r),t.setRenderTarget(n,1,s),t.render(e,a),t.setRenderTarget(n,2,s),t.render(e,o),t.setRenderTarget(n,3,s),t.render(e,c),t.setRenderTarget(n,4,s),t.render(e,l),n.texture.generateMipmaps=S,t.setRenderTarget(n,5,s),t.render(e,u),t.setRenderTarget(f,p,m),t.xr.enabled=v,n.texture.needsPMREMUpdate=!0}},ga=class extends Hn{constructor(t,e,n,s,r,a,o,c,l,u){t=t!==void 0?t:[],e=e!==void 0?e:dr,super(t,e,n,s,r,a,o,c,l,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},jc=class extends Oi{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},s=[n,n,n,n,n,n];e.encoding!==void 0&&(Vr("THREE.WebGLCubeRenderTarget: option.encoding has been replaced by option.colorSpace."),e.colorSpace=e.encoding===Es?an:Kn),this.texture=new ga(s,e.mapping,e.wrapS,e.wrapT,e.magFilter,e.minFilter,e.format,e.type,e.anisotropy,e.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.generateMipmaps=e.generateMipmaps!==void 0?e.generateMipmaps:!1,this.texture.minFilter=e.minFilter!==void 0?e.minFilter:Jn}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new Ie(5,5,5),r=new Mn({name:"CubemapFromEquirect",uniforms:gr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Tn,blending:Qi});r.uniforms.tEquirect.value=e;let a=new De(s,r),o=e.minFilter;return e.minFilter===Yr&&(e.minFilter=Jn),new Kc(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e,n,s){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,s);t.setRenderTarget(r)}},Ic=new z,Bp=new z,zp=new Te,Ui=class{constructor(t=new z(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,s){return this.normal.set(t,e,n),this.constant=s,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let s=Ic.subVectors(n,e).cross(Bp.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(s,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e){let n=t.delta(Ic),s=this.normal.dot(n);if(s===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let r=-(t.start.dot(this.normal)+this.constant)/s;return r<0||r>1?null:e.copy(t.start).addScaledVector(n,r)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||zp.getNormalMatrix(t),s=this.coplanarPoint(Ic).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}},xs=new rs,qo=new z,Qr=class{constructor(t=new Ui,e=new Ui,n=new Ui,s=new Ui,r=new Ui,a=new Ui){this.planes=[t,e,n,s,r,a]}set(t,e,n,s,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=Di){let n=this.planes,s=t.elements,r=s[0],a=s[1],o=s[2],c=s[3],l=s[4],u=s[5],f=s[6],p=s[7],m=s[8],v=s[9],S=s[10],_=s[11],g=s[12],A=s[13],M=s[14],N=s[15];if(n[0].setComponents(c-r,p-l,_-m,N-g).normalize(),n[1].setComponents(c+r,p+l,_+m,N+g).normalize(),n[2].setComponents(c+a,p+u,_+v,N+A).normalize(),n[3].setComponents(c-a,p-u,_-v,N-A).normalize(),n[4].setComponents(c-o,p-f,_-S,N-M).normalize(),e===Di)n[5].setComponents(c+o,p+f,_+S,N+M).normalize();else if(e===ca)n[5].setComponents(o,f,S,M).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),xs.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),xs.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(xs)}intersectsSprite(t){return xs.center.set(0,0,0),xs.radius=.7071067811865476,xs.applyMatrix4(t.matrixWorld),this.intersectsSphere(xs)}intersectsSphere(t){let e=this.planes,n=t.center,s=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let s=e[n];if(qo.x=s.normal.x>0?t.max.x:t.min.x,qo.y=s.normal.y>0?t.max.y:t.min.y,qo.z=s.normal.z>0?t.max.z:t.min.z,s.distanceToPoint(qo)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};function Uf(){let i=null,t=!1,e=null,n=null;function s(r,a){e(r,a),n=i.requestAnimationFrame(s)}return{start:function(){t!==!0&&e!==null&&(n=i.requestAnimationFrame(s),t=!0)},stop:function(){i.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){i=r}}}function kp(i,t){let e=t.isWebGL2,n=new WeakMap;function s(l,u){let f=l.array,p=l.usage,m=f.byteLength,v=i.createBuffer();i.bindBuffer(u,v),i.bufferData(u,f,p),l.onUploadCallback();let S;if(f instanceof Float32Array)S=i.FLOAT;else if(f instanceof Uint16Array)if(l.isFloat16BufferAttribute)if(e)S=i.HALF_FLOAT;else throw new Error("THREE.WebGLAttributes: Usage of Float16BufferAttribute requires WebGL2.");else S=i.UNSIGNED_SHORT;else if(f instanceof Int16Array)S=i.SHORT;else if(f instanceof Uint32Array)S=i.UNSIGNED_INT;else if(f instanceof Int32Array)S=i.INT;else if(f instanceof Int8Array)S=i.BYTE;else if(f instanceof Uint8Array)S=i.UNSIGNED_BYTE;else if(f instanceof Uint8ClampedArray)S=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+f);return{buffer:v,type:S,bytesPerElement:f.BYTES_PER_ELEMENT,version:l.version,size:m}}function r(l,u,f){let p=u.array,m=u._updateRange,v=u.updateRanges;if(i.bindBuffer(f,l),m.count===-1&&v.length===0&&i.bufferSubData(f,0,p),v.length!==0){for(let S=0,_=v.length;S<_;S++){let g=v[S];e?i.bufferSubData(f,g.start*p.BYTES_PER_ELEMENT,p,g.start,g.count):i.bufferSubData(f,g.start*p.BYTES_PER_ELEMENT,p.subarray(g.start,g.start+g.count))}u.clearUpdateRanges()}m.count!==-1&&(e?i.bufferSubData(f,m.offset*p.BYTES_PER_ELEMENT,p,m.offset,m.count):i.bufferSubData(f,m.offset*p.BYTES_PER_ELEMENT,p.subarray(m.offset,m.offset+m.count)),m.count=-1),u.onUploadCallback()}function a(l){return l.isInterleavedBufferAttribute&&(l=l.data),n.get(l)}function o(l){l.isInterleavedBufferAttribute&&(l=l.data);let u=n.get(l);u&&(i.deleteBuffer(u.buffer),n.delete(l))}function c(l,u){if(l.isGLBufferAttribute){let p=n.get(l);(!p||p.version<l.version)&&n.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}l.isInterleavedBufferAttribute&&(l=l.data);let f=n.get(l);if(f===void 0)n.set(l,s(l,u));else if(f.version<l.version){if(f.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");r(f.buffer,l,u),f.version=l.version}}return{get:a,remove:o,update:c}}var _n=class i extends je{constructor(t=1,e=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:s};let r=t/2,a=e/2,o=Math.floor(n),c=Math.floor(s),l=o+1,u=c+1,f=t/o,p=e/c,m=[],v=[],S=[],_=[];for(let g=0;g<u;g++){let A=g*p-a;for(let M=0;M<l;M++){let N=M*f-r;v.push(N,-A,0),S.push(0,0,1),_.push(M/o),_.push(1-g/c)}}for(let g=0;g<c;g++)for(let A=0;A<o;A++){let M=A+l*g,N=A+l*(g+1),V=A+1+l*(g+1),O=A+1+l*g;m.push(M,N,O),m.push(N,V,O)}this.setIndex(m),this.setAttribute("position",new me(v,3)),this.setAttribute("normal",new me(S,3)),this.setAttribute("uv",new me(_,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.widthSegments,t.heightSegments)}},Hp=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Gp=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Vp=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Wp=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Xp=`#ifdef USE_ALPHATEST
	if ( diffuseColor.a < alphaTest ) discard;
#endif`,qp=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Yp=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	reflectedLight.indirectDiffuse *= ambientOcclusion;
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		reflectedLight.indirectSpecular *= computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
	#endif
#endif`,Zp=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,$p=`#ifdef USE_BATCHING
	attribute float batchId;
	uniform highp sampler2D batchingTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,Jp=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( batchId );
#endif`,Kp=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,jp=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Qp=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,tm=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,em=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,nm=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#pragma unroll_loop_start
	for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
		plane = clippingPlanes[ i ];
		if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
	}
	#pragma unroll_loop_end
	#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
		bool clipped = true;
		#pragma unroll_loop_start
		for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
		}
		#pragma unroll_loop_end
		if ( clipped ) discard;
	#endif
#endif`,im=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,sm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,rm=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,om=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,am=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,cm=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	varying vec3 vColor;
#endif`,lm=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif`,hm=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
vec3 inverseTransformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( vec4( dir, 0.0 ) * matrix ).xyz );
}
mat3 transposeMat3( const in mat3 m ) {
	mat3 tmp;
	tmp[ 0 ] = vec3( m[ 0 ].x, m[ 1 ].x, m[ 2 ].x );
	tmp[ 1 ] = vec3( m[ 0 ].y, m[ 1 ].y, m[ 2 ].y );
	tmp[ 2 ] = vec3( m[ 0 ].z, m[ 1 ].z, m[ 2 ].z );
	return tmp;
}
float luminance( const in vec3 rgb ) {
	const vec3 weights = vec3( 0.2126729, 0.7151522, 0.0721750 );
	return dot( weights, rgb );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,um=`#ifdef ENVMAP_TYPE_CUBE_UV
	#define cubeUV_minMipLevel 4.0
	#define cubeUV_minTileSize 16.0
	float getFace( vec3 direction ) {
		vec3 absDirection = abs( direction );
		float face = - 1.0;
		if ( absDirection.x > absDirection.z ) {
			if ( absDirection.x > absDirection.y )
				face = direction.x > 0.0 ? 0.0 : 3.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		} else {
			if ( absDirection.z > absDirection.y )
				face = direction.z > 0.0 ? 2.0 : 5.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		}
		return face;
	}
	vec2 getUV( vec3 direction, float face ) {
		vec2 uv;
		if ( face == 0.0 ) {
			uv = vec2( direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 1.0 ) {
			uv = vec2( - direction.x, - direction.z ) / abs( direction.y );
		} else if ( face == 2.0 ) {
			uv = vec2( - direction.x, direction.y ) / abs( direction.z );
		} else if ( face == 3.0 ) {
			uv = vec2( - direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 4.0 ) {
			uv = vec2( - direction.x, direction.z ) / abs( direction.y );
		} else {
			uv = vec2( direction.x, direction.y ) / abs( direction.z );
		}
		return 0.5 * ( uv + 1.0 );
	}
	vec3 bilinearCubeUV( sampler2D envMap, vec3 direction, float mipInt ) {
		float face = getFace( direction );
		float filterInt = max( cubeUV_minMipLevel - mipInt, 0.0 );
		mipInt = max( mipInt, cubeUV_minMipLevel );
		float faceSize = exp2( mipInt );
		highp vec2 uv = getUV( direction, face ) * ( faceSize - 2.0 ) + 1.0;
		if ( face > 2.0 ) {
			uv.y += faceSize;
			face -= 3.0;
		}
		uv.x += face * faceSize;
		uv.x += filterInt * 3.0 * cubeUV_minTileSize;
		uv.y += 4.0 * ( exp2( CUBEUV_MAX_MIP ) - faceSize );
		uv.x *= CUBEUV_TEXEL_WIDTH;
		uv.y *= CUBEUV_TEXEL_HEIGHT;
		#ifdef texture2DGradEXT
			return texture2DGradEXT( envMap, uv, vec2( 0.0 ), vec2( 0.0 ) ).rgb;
		#else
			return texture2D( envMap, uv ).rgb;
		#endif
	}
	#define cubeUV_r0 1.0
	#define cubeUV_m0 - 2.0
	#define cubeUV_r1 0.8
	#define cubeUV_m1 - 1.0
	#define cubeUV_r4 0.4
	#define cubeUV_m4 2.0
	#define cubeUV_r5 0.305
	#define cubeUV_m5 3.0
	#define cubeUV_r6 0.21
	#define cubeUV_m6 4.0
	float roughnessToMip( float roughness ) {
		float mip = 0.0;
		if ( roughness >= cubeUV_r1 ) {
			mip = ( cubeUV_r0 - roughness ) * ( cubeUV_m1 - cubeUV_m0 ) / ( cubeUV_r0 - cubeUV_r1 ) + cubeUV_m0;
		} else if ( roughness >= cubeUV_r4 ) {
			mip = ( cubeUV_r1 - roughness ) * ( cubeUV_m4 - cubeUV_m1 ) / ( cubeUV_r1 - cubeUV_r4 ) + cubeUV_m1;
		} else if ( roughness >= cubeUV_r5 ) {
			mip = ( cubeUV_r4 - roughness ) * ( cubeUV_m5 - cubeUV_m4 ) / ( cubeUV_r4 - cubeUV_r5 ) + cubeUV_m4;
		} else if ( roughness >= cubeUV_r6 ) {
			mip = ( cubeUV_r5 - roughness ) * ( cubeUV_m6 - cubeUV_m5 ) / ( cubeUV_r5 - cubeUV_r6 ) + cubeUV_m5;
		} else {
			mip = - 2.0 * log2( 1.16 * roughness );		}
		return mip;
	}
	vec4 textureCubeUV( sampler2D envMap, vec3 sampleDir, float roughness ) {
		float mip = clamp( roughnessToMip( roughness ), cubeUV_m0, CUBEUV_MAX_MIP );
		float mipF = fract( mip );
		float mipInt = floor( mip );
		vec3 color0 = bilinearCubeUV( envMap, sampleDir, mipInt );
		if ( mipF == 0.0 ) {
			return vec4( color0, 1.0 );
		} else {
			vec3 color1 = bilinearCubeUV( envMap, sampleDir, mipInt + 1.0 );
			return vec4( mix( color0, color1, mipF ), 1.0 );
		}
	}
#endif`,fm=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
	#ifdef FLIP_SIDED
		transformedTangent = - transformedTangent;
	#endif
#endif`,dm=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,pm=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,mm=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,gm=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,_m="gl_FragColor = linearToOutputTexel( gl_FragColor );",xm=`
const mat3 LINEAR_SRGB_TO_LINEAR_DISPLAY_P3 = mat3(
	vec3( 0.8224621, 0.177538, 0.0 ),
	vec3( 0.0331941, 0.9668058, 0.0 ),
	vec3( 0.0170827, 0.0723974, 0.9105199 )
);
const mat3 LINEAR_DISPLAY_P3_TO_LINEAR_SRGB = mat3(
	vec3( 1.2249401, - 0.2249404, 0.0 ),
	vec3( - 0.0420569, 1.0420571, 0.0 ),
	vec3( - 0.0196376, - 0.0786361, 1.0982735 )
);
vec4 LinearSRGBToLinearDisplayP3( in vec4 value ) {
	return vec4( value.rgb * LINEAR_SRGB_TO_LINEAR_DISPLAY_P3, value.a );
}
vec4 LinearDisplayP3ToLinearSRGB( in vec4 value ) {
	return vec4( value.rgb * LINEAR_DISPLAY_P3_TO_LINEAR_SRGB, value.a );
}
vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}
vec4 LinearToLinear( in vec4 value ) {
	return value;
}
vec4 LinearTosRGB( in vec4 value ) {
	return sRGBTransferOETF( value );
}`,vm=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, vec3( flipEnvMap * reflectVec.x, reflectVec.yz ) );
	#else
		vec4 envColor = vec4( 0.0 );
	#endif
	#ifdef ENVMAP_BLENDING_MULTIPLY
		outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_MIX )
		outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_ADD )
		outgoingLight += envColor.xyz * specularStrength * reflectivity;
	#endif
#endif`,ym=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,Mm=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,Sm=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,bm=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Em=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,wm=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Tm=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Am=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Rm=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( texture2D( gradientMap, coord ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Cm=`#ifdef USE_LIGHTMAP
	vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
	vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
	reflectedLight.indirectDiffuse += lightMapIrradiance;
#endif`,Pm=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Im=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Lm=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Um=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
#if defined( USE_LIGHT_PROBES )
	uniform vec3 lightProbe[ 9 ];
#endif
vec3 shGetIrradianceAt( in vec3 normal, in vec3 shCoefficients[ 9 ] ) {
	float x = normal.x, y = normal.y, z = normal.z;
	vec3 result = shCoefficients[ 0 ] * 0.886227;
	result += shCoefficients[ 1 ] * 2.0 * 0.511664 * y;
	result += shCoefficients[ 2 ] * 2.0 * 0.511664 * z;
	result += shCoefficients[ 3 ] * 2.0 * 0.511664 * x;
	result += shCoefficients[ 4 ] * 2.0 * 0.429043 * x * y;
	result += shCoefficients[ 5 ] * 2.0 * 0.429043 * y * z;
	result += shCoefficients[ 6 ] * ( 0.743125 * z * z - 0.247708 );
	result += shCoefficients[ 7 ] * 2.0 * 0.429043 * x * z;
	result += shCoefficients[ 8 ] * 0.429043 * ( x * x - y * y );
	return result;
}
vec3 getLightProbeIrradiance( const in vec3 lightProbe[ 9 ], const in vec3 normal ) {
	vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
	vec3 irradiance = shGetIrradianceAt( worldNormal, lightProbe );
	return irradiance;
}
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	#if defined ( LEGACY_LIGHTS )
		if ( cutoffDistance > 0.0 && decayExponent > 0.0 ) {
			return pow( saturate( - lightDistance / cutoffDistance + 1.0 ), decayExponent );
		}
		return 1.0;
	#else
		float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
		if ( cutoffDistance > 0.0 ) {
			distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
		}
		return distanceFalloff;
	#endif
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
#endif`,Dm=`#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, worldNormal, 1.0 );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, roughness * roughness) );
			reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, reflectVec, roughness );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_CUBE_UV
				vec3 bentNormal = cross( bitangent, viewDir );
				bentNormal = normalize( cross( bentNormal, bitangent ) );
				bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
				return getIBLRadiance( viewDir, bentNormal, roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
#endif`,Nm=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Fm=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Om=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Bm=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,zm=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb * ( 1.0 - metalnessFactor );
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.0525 );material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = mix( min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = mix( vec3( 0.04 ), diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.0525 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.07, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,km=`struct PhysicalMaterial {
	vec3 diffuseColor;
	float roughness;
	vec3 specularColor;
	float specularF90;
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		float v = 0.5 / ( gv + gl );
		return saturate(v);
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = material.clearcoatRoughness;
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColor;
	float f90 = material.specularF90;
	float roughness = material.roughness;
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float V = V_GGX_SmithCorrelated_Anisotropic( material.alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( material.alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transposeMat3( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float a = roughness < 0.25 ? -339.2 * r2 + 161.4 * roughness - 25.9 : -8.48 * r2 + 14.3 * roughness - 9.95;
	float b = roughness < 0.25 ? 44.0 * r2 - 23.7 * roughness + 3.26 : 1.97 * r2 - 3.27 * roughness + 0.72;
	float DG = exp( a * dotNV + b ) + ( roughness < 0.25 ? 0.0 : 0.1 * ( roughness - 0.25 ) );
	return saturate( DG * RECIPROCAL_PI );
}
vec2 DFGApprox( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	const vec4 c0 = vec4( - 1, - 0.0275, - 0.572, 0.022 );
	const vec4 c1 = vec4( 1, 0.0425, 1.04, - 0.04 );
	vec4 r = roughness * c0 + c1;
	float a004 = min( r.x * r.x, exp2( - 9.28 * dotNV ) ) * r.x + r.y;
	vec2 fab = vec2( - 1.04, 1.04 ) * a004 + r.zw;
	return fab;
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = texture2D( ltc_1, uv );
		vec4 t2 = texture2D( ltc_2, uv );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColor * t2.x + ( vec3( 1.0 ) - material.specularColor ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseColor * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
	#endif
	reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 irradiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularIndirect += irradiance * material.sheenColor * IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
	#endif
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	vec3 cosineWeightedIrradiance = irradiance * RECIPROCAL_PI;
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.iridescence, material.iridescenceFresnel, material.roughness, singleScattering, multiScattering );
	#else
		computeMultiscattering( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.roughness, singleScattering, multiScattering );
	#endif
	vec3 totalScattering = singleScattering + multiScattering;
	vec3 diffuse = material.diffuseColor * ( 1.0 - max( max( totalScattering.r, totalScattering.g ), totalScattering.b ) );
	reflectedLight.indirectSpecular += radiance * singleScattering;
	reflectedLight.indirectSpecular += multiScattering * cosineWeightedIrradiance;
	reflectedLight.indirectDiffuse += diffuse * cosineWeightedIrradiance;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}`,Hm=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		material.iridescenceFresnel = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		material.iridescenceF0 = Schlick_to_F0( material.iridescenceFresnel, 1.0, dotNVi );
	}
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 iblIrradiance = vec3( 0.0 );
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if defined( USE_LIGHT_PROBES )
		irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );
	#endif
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	vec3 radiance = vec3( 0.0 );
	vec3 clearcoatRadiance = vec3( 0.0 );
#endif`,Gm=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD ) && defined( ENVMAP_TYPE_CUBE_UV )
		iblIrradiance += getIBLIrradiance( geometryNormal );
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		radiance += getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Vm=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Wm=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	gl_FragDepthEXT = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Xm=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,qm=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		varying float vFragDepth;
		varying float vIsPerspective;
	#else
		uniform float logDepthBufFC;
	#endif
#endif`,Ym=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		vFragDepth = 1.0 + gl_Position.w;
		vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
	#else
		if ( isPerspectiveMatrix( projectionMatrix ) ) {
			gl_Position.z = log2( max( EPSILON, gl_Position.w + 1.0 ) ) * logDepthBufFC - 1.0;
			gl_Position.z *= gl_Position.w;
		}
	#endif
#endif`,Zm=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = vec4( mix( pow( sampledDiffuseColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), sampledDiffuseColor.rgb * 0.0773993808, vec3( lessThanEqual( sampledDiffuseColor.rgb, vec3( 0.04045 ) ) ) ), sampledDiffuseColor.w );
	
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,$m=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Jm=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Km=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,jm=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Qm=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,t0=`#if defined( USE_MORPHCOLORS ) && defined( MORPHTARGETS_TEXTURE )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,e0=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	#ifdef MORPHTARGETS_TEXTURE
		for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
			if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
		}
	#else
		objectNormal += morphNormal0 * morphTargetInfluences[ 0 ];
		objectNormal += morphNormal1 * morphTargetInfluences[ 1 ];
		objectNormal += morphNormal2 * morphTargetInfluences[ 2 ];
		objectNormal += morphNormal3 * morphTargetInfluences[ 3 ];
	#endif
#endif`,n0=`#ifdef USE_MORPHTARGETS
	uniform float morphTargetBaseInfluence;
	#ifdef MORPHTARGETS_TEXTURE
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
		uniform sampler2DArray morphTargetsTexture;
		uniform ivec2 morphTargetsTextureSize;
		vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
			int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
			int y = texelIndex / morphTargetsTextureSize.x;
			int x = texelIndex - y * morphTargetsTextureSize.x;
			ivec3 morphUV = ivec3( x, y, morphTargetIndex );
			return texelFetch( morphTargetsTexture, morphUV, 0 );
		}
	#else
		#ifndef USE_MORPHNORMALS
			uniform float morphTargetInfluences[ 8 ];
		#else
			uniform float morphTargetInfluences[ 4 ];
		#endif
	#endif
#endif`,i0=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	#ifdef MORPHTARGETS_TEXTURE
		for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
			if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
		}
	#else
		transformed += morphTarget0 * morphTargetInfluences[ 0 ];
		transformed += morphTarget1 * morphTargetInfluences[ 1 ];
		transformed += morphTarget2 * morphTargetInfluences[ 2 ];
		transformed += morphTarget3 * morphTargetInfluences[ 3 ];
		#ifndef USE_MORPHNORMALS
			transformed += morphTarget4 * morphTargetInfluences[ 4 ];
			transformed += morphTarget5 * morphTargetInfluences[ 5 ];
			transformed += morphTarget6 * morphTargetInfluences[ 6 ];
			transformed += morphTarget7 * morphTargetInfluences[ 7 ];
		#endif
	#endif
#endif`,s0=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,r0=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,o0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,a0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,c0=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,l0=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,h0=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,u0=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,f0=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,d0=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,p0=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,m0=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;
const vec3 PackFactors = vec3( 256. * 256. * 256., 256. * 256., 256. );
const vec4 UnpackFactors = UnpackDownscale / vec4( PackFactors, 1. );
const float ShiftRight8 = 1. / 256.;
vec4 packDepthToRGBA( const in float v ) {
	vec4 r = vec4( fract( v * PackFactors ), v );
	r.yzw -= r.xyz * ShiftRight8;	return r * PackUpscale;
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors );
}
vec2 packDepthToRG( in highp float v ) {
	return packDepthToRGBA( v ).yx;
}
float unpackRGToDepth( const in highp vec2 v ) {
	return unpackRGBAToDepth( vec4( v.xy, 0.0, 0.0 ) );
}
vec4 pack2HalfToRGBA( vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return depth * ( near - far ) - near;
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return ( near * far ) / ( ( far - near ) * depth - far );
}`,g0=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,_0=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,x0=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,v0=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,y0=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,M0=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,S0=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		struct SpotLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform sampler2D pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	float texture2DCompare( sampler2D depths, vec2 uv, float compare ) {
		return step( compare, unpackRGBAToDepth( texture2D( depths, uv ) ) );
	}
	vec2 texture2DDistribution( sampler2D shadow, vec2 uv ) {
		return unpackRGBATo2Half( texture2D( shadow, uv ) );
	}
	float VSMShadow (sampler2D shadow, vec2 uv, float compare ){
		float occlusion = 1.0;
		vec2 distribution = texture2DDistribution( shadow, uv );
		float hard_shadow = step( compare , distribution.x );
		if (hard_shadow != 1.0 ) {
			float distance = compare - distribution.x ;
			float variance = max( 0.00000, distribution.y * distribution.y );
			float softness_probability = variance / (variance + distance * distance );			softness_probability = clamp( ( softness_probability - 0.3 ) / ( 0.95 - 0.3 ), 0.0, 1.0 );			occlusion = clamp( max( hard_shadow, softness_probability ), 0.0, 1.0 );
		}
		return occlusion;
	}
	float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
		float shadow = 1.0;
		shadowCoord.xyz /= shadowCoord.w;
		shadowCoord.z += shadowBias;
		bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
		bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
		if ( frustumTest ) {
		#if defined( SHADOWMAP_TYPE_PCF )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx0 = - texelSize.x * shadowRadius;
			float dy0 = - texelSize.y * shadowRadius;
			float dx1 = + texelSize.x * shadowRadius;
			float dy1 = + texelSize.y * shadowRadius;
			float dx2 = dx0 / 2.0;
			float dy2 = dy0 / 2.0;
			float dx3 = dx1 / 2.0;
			float dy3 = dy1 / 2.0;
			shadow = (
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy1 ), shadowCoord.z )
			) * ( 1.0 / 17.0 );
		#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx = texelSize.x;
			float dy = texelSize.y;
			vec2 uv = shadowCoord.xy;
			vec2 f = fract( uv * shadowMapSize + 0.5 );
			uv -= f * texelSize;
			shadow = (
				texture2DCompare( shadowMap, uv, shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( dx, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( 0.0, dy ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + texelSize, shadowCoord.z ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, 0.0 ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 0.0 ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, dy ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( 0.0, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 0.0, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( texture2DCompare( shadowMap, uv + vec2( dx, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( dx, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( mix( texture2DCompare( shadowMap, uv + vec2( -dx, -dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, -dy ), shadowCoord.z ),
						  f.x ),
					 mix( texture2DCompare( shadowMap, uv + vec2( -dx, 2.0 * dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 2.0 * dy ), shadowCoord.z ),
						  f.x ),
					 f.y )
			) * ( 1.0 / 9.0 );
		#elif defined( SHADOWMAP_TYPE_VSM )
			shadow = VSMShadow( shadowMap, shadowCoord.xy, shadowCoord.z );
		#else
			shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );
		#endif
		}
		return shadow;
	}
	vec2 cubeToUV( vec3 v, float texelSizeY ) {
		vec3 absV = abs( v );
		float scaleToCube = 1.0 / max( absV.x, max( absV.y, absV.z ) );
		absV *= scaleToCube;
		v *= scaleToCube * ( 1.0 - 2.0 * texelSizeY );
		vec2 planar = v.xy;
		float almostATexel = 1.5 * texelSizeY;
		float almostOne = 1.0 - almostATexel;
		if ( absV.z >= almostOne ) {
			if ( v.z > 0.0 )
				planar.x = 4.0 - v.x;
		} else if ( absV.x >= almostOne ) {
			float signX = sign( v.x );
			planar.x = v.z * signX + 2.0 * signX;
		} else if ( absV.y >= almostOne ) {
			float signY = sign( v.y );
			planar.x = v.x + 2.0 * signY + 2.0;
			planar.y = v.z * signY - 2.0;
		}
		return vec2( 0.125, 0.25 ) * planar + vec2( 0.375, 0.75 );
	}
	float getPointShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		vec2 texelSize = vec2( 1.0 ) / ( shadowMapSize * vec2( 4.0, 2.0 ) );
		vec3 lightToPosition = shadowCoord.xyz;
		float dp = ( length( lightToPosition ) - shadowCameraNear ) / ( shadowCameraFar - shadowCameraNear );		dp += shadowBias;
		vec3 bd3D = normalize( lightToPosition );
		#if defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )
			vec2 offset = vec2( - 1, 1 ) * shadowRadius * texelSize.y;
			return (
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyy, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyy, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyx, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyx, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxy, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxy, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxx, texelSize.y ), dp ) +
				texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxx, texelSize.y ), dp )
			) * ( 1.0 / 9.0 );
		#else
			return texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp );
		#endif
	}
#endif`,b0=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,E0=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	vec3 shadowWorldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,w0=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,T0=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,A0=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,R0=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,C0=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,P0=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,I0=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,L0=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,U0=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 OptimizedCineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color *= toneMappingExposure;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	return color;
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,D0=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = inverseTransformDirection( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseColor, material.specularColor, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,N0=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
		vec3 refractedRayExit = position + transmissionRay;
		vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
		vec2 refractionCoords = ndcPos.xy / ndcPos.w;
		refractionCoords += 1.0;
		refractionCoords /= 2.0;
		vec4 transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
		vec3 transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,F0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,O0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,B0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,z0=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,k0=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,H0=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,G0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,V0=`#ifdef ENVMAP_TYPE_CUBE
	uniform samplerCube envMap;
#elif defined( ENVMAP_TYPE_CUBE_UV )
	uniform sampler2D envMap;
#endif
uniform float flipEnvMap;
uniform float backgroundBlurriness;
uniform float backgroundIntensity;
varying vec3 vWorldDirection;
#include <cube_uv_reflection_fragment>
void main() {
	#ifdef ENVMAP_TYPE_CUBE
		vec4 texColor = textureCube( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ) );
	#elif defined( ENVMAP_TYPE_CUBE_UV )
		vec4 texColor = textureCubeUV( envMap, vWorldDirection, backgroundBlurriness );
	#else
		vec4 texColor = vec4( 0.0, 0.0, 0.0, 1.0 );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,W0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,X0=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,q0=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Y0=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( 1.0 );
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	float fragCoordZ = 0.5 * vHighPrecisionZW[0] / vHighPrecisionZW[1] + 0.5;
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#endif
}`,Z0=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,$0=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main () {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( 1.0 );
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = packDepthToRGBA( dist );
}`,J0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,K0=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,j0=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Q0=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,tg=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,eg=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ng=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,ig=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,sg=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,rg=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,og=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,ag=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <packing>
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( packNormalToRGB( normal ), opacity );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,cg=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,lg=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,hg=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,ug=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <cube_uv_reflection_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
		float sheenEnergyComp = 1.0 - 0.157 * max3( material.sheenColor );
		outgoingLight = outgoingLight * sheenEnergyComp + sheenSpecularDirect + sheenSpecularIndirect;
	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,fg=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,dg=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec4 diffuseColor = vec4( diffuse, opacity );
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,pg=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,mg=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,gg=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,_g=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <packing>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,xg=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix * vec4( 0.0, 0.0, 0.0, 1.0 );
	vec2 scale;
	scale.x = length( vec3( modelMatrix[ 0 ].x, modelMatrix[ 0 ].y, modelMatrix[ 0 ].z ) );
	scale.y = length( vec3( modelMatrix[ 1 ].x, modelMatrix[ 1 ].y, modelMatrix[ 1 ].z ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,vg=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,ye={alphahash_fragment:Hp,alphahash_pars_fragment:Gp,alphamap_fragment:Vp,alphamap_pars_fragment:Wp,alphatest_fragment:Xp,alphatest_pars_fragment:qp,aomap_fragment:Yp,aomap_pars_fragment:Zp,batching_pars_vertex:$p,batching_vertex:Jp,begin_vertex:Kp,beginnormal_vertex:jp,bsdfs:Qp,iridescence_fragment:tm,bumpmap_pars_fragment:em,clipping_planes_fragment:nm,clipping_planes_pars_fragment:im,clipping_planes_pars_vertex:sm,clipping_planes_vertex:rm,color_fragment:om,color_pars_fragment:am,color_pars_vertex:cm,color_vertex:lm,common:hm,cube_uv_reflection_fragment:um,defaultnormal_vertex:fm,displacementmap_pars_vertex:dm,displacementmap_vertex:pm,emissivemap_fragment:mm,emissivemap_pars_fragment:gm,colorspace_fragment:_m,colorspace_pars_fragment:xm,envmap_fragment:vm,envmap_common_pars_fragment:ym,envmap_pars_fragment:Mm,envmap_pars_vertex:Sm,envmap_physical_pars_fragment:Dm,envmap_vertex:bm,fog_vertex:Em,fog_pars_vertex:wm,fog_fragment:Tm,fog_pars_fragment:Am,gradientmap_pars_fragment:Rm,lightmap_fragment:Cm,lightmap_pars_fragment:Pm,lights_lambert_fragment:Im,lights_lambert_pars_fragment:Lm,lights_pars_begin:Um,lights_toon_fragment:Nm,lights_toon_pars_fragment:Fm,lights_phong_fragment:Om,lights_phong_pars_fragment:Bm,lights_physical_fragment:zm,lights_physical_pars_fragment:km,lights_fragment_begin:Hm,lights_fragment_maps:Gm,lights_fragment_end:Vm,logdepthbuf_fragment:Wm,logdepthbuf_pars_fragment:Xm,logdepthbuf_pars_vertex:qm,logdepthbuf_vertex:Ym,map_fragment:Zm,map_pars_fragment:$m,map_particle_fragment:Jm,map_particle_pars_fragment:Km,metalnessmap_fragment:jm,metalnessmap_pars_fragment:Qm,morphcolor_vertex:t0,morphnormal_vertex:e0,morphtarget_pars_vertex:n0,morphtarget_vertex:i0,normal_fragment_begin:s0,normal_fragment_maps:r0,normal_pars_fragment:o0,normal_pars_vertex:a0,normal_vertex:c0,normalmap_pars_fragment:l0,clearcoat_normal_fragment_begin:h0,clearcoat_normal_fragment_maps:u0,clearcoat_pars_fragment:f0,iridescence_pars_fragment:d0,opaque_fragment:p0,packing:m0,premultiplied_alpha_fragment:g0,project_vertex:_0,dithering_fragment:x0,dithering_pars_fragment:v0,roughnessmap_fragment:y0,roughnessmap_pars_fragment:M0,shadowmap_pars_fragment:S0,shadowmap_pars_vertex:b0,shadowmap_vertex:E0,shadowmask_pars_fragment:w0,skinbase_vertex:T0,skinning_pars_vertex:A0,skinning_vertex:R0,skinnormal_vertex:C0,specularmap_fragment:P0,specularmap_pars_fragment:I0,tonemapping_fragment:L0,tonemapping_pars_fragment:U0,transmission_fragment:D0,transmission_pars_fragment:N0,uv_pars_fragment:F0,uv_pars_vertex:O0,uv_vertex:B0,worldpos_vertex:z0,background_vert:k0,background_frag:H0,backgroundCube_vert:G0,backgroundCube_frag:V0,cube_vert:W0,cube_frag:X0,depth_vert:q0,depth_frag:Y0,distanceRGBA_vert:Z0,distanceRGBA_frag:$0,equirect_vert:J0,equirect_frag:K0,linedashed_vert:j0,linedashed_frag:Q0,meshbasic_vert:tg,meshbasic_frag:eg,meshlambert_vert:ng,meshlambert_frag:ig,meshmatcap_vert:sg,meshmatcap_frag:rg,meshnormal_vert:og,meshnormal_frag:ag,meshphong_vert:cg,meshphong_frag:lg,meshphysical_vert:hg,meshphysical_frag:ug,meshtoon_vert:fg,meshtoon_frag:dg,points_vert:pg,points_frag:mg,shadow_vert:gg,shadow_frag:_g,sprite_vert:xg,sprite_frag:vg},Lt={common:{diffuse:{value:new pe(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Te},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Te}},envmap:{envMap:{value:null},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Te}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Te}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Te},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Te},normalScale:{value:new St(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Te},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Te}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Te}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Te}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new pe(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new pe(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0},uvTransform:{value:new Te}},sprite:{diffuse:{value:new pe(16777215)},opacity:{value:1},center:{value:new St(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Te},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0}}},vi={basic:{uniforms:In([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.fog]),vertexShader:ye.meshbasic_vert,fragmentShader:ye.meshbasic_frag},lambert:{uniforms:In([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,Lt.lights,{emissive:{value:new pe(0)}}]),vertexShader:ye.meshlambert_vert,fragmentShader:ye.meshlambert_frag},phong:{uniforms:In([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,Lt.lights,{emissive:{value:new pe(0)},specular:{value:new pe(1118481)},shininess:{value:30}}]),vertexShader:ye.meshphong_vert,fragmentShader:ye.meshphong_frag},standard:{uniforms:In([Lt.common,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.roughnessmap,Lt.metalnessmap,Lt.fog,Lt.lights,{emissive:{value:new pe(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:ye.meshphysical_vert,fragmentShader:ye.meshphysical_frag},toon:{uniforms:In([Lt.common,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.gradientmap,Lt.fog,Lt.lights,{emissive:{value:new pe(0)}}]),vertexShader:ye.meshtoon_vert,fragmentShader:ye.meshtoon_frag},matcap:{uniforms:In([Lt.common,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,{matcap:{value:null}}]),vertexShader:ye.meshmatcap_vert,fragmentShader:ye.meshmatcap_frag},points:{uniforms:In([Lt.points,Lt.fog]),vertexShader:ye.points_vert,fragmentShader:ye.points_frag},dashed:{uniforms:In([Lt.common,Lt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:ye.linedashed_vert,fragmentShader:ye.linedashed_frag},depth:{uniforms:In([Lt.common,Lt.displacementmap]),vertexShader:ye.depth_vert,fragmentShader:ye.depth_frag},normal:{uniforms:In([Lt.common,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,{opacity:{value:1}}]),vertexShader:ye.meshnormal_vert,fragmentShader:ye.meshnormal_frag},sprite:{uniforms:In([Lt.sprite,Lt.fog]),vertexShader:ye.sprite_vert,fragmentShader:ye.sprite_frag},background:{uniforms:{uvTransform:{value:new Te},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:ye.background_vert,fragmentShader:ye.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1}},vertexShader:ye.backgroundCube_vert,fragmentShader:ye.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:ye.cube_vert,fragmentShader:ye.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:ye.equirect_vert,fragmentShader:ye.equirect_frag},distanceRGBA:{uniforms:In([Lt.common,Lt.displacementmap,{referencePosition:{value:new z},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:ye.distanceRGBA_vert,fragmentShader:ye.distanceRGBA_frag},shadow:{uniforms:In([Lt.lights,Lt.fog,{color:{value:new pe(0)},opacity:{value:1}}]),vertexShader:ye.shadow_vert,fragmentShader:ye.shadow_frag}};vi.physical={uniforms:In([vi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Te},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Te},clearcoatNormalScale:{value:new St(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Te},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Te},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Te},sheen:{value:0},sheenColor:{value:new pe(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Te},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Te},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Te},transmissionSamplerSize:{value:new St},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Te},attenuationDistance:{value:0},attenuationColor:{value:new pe(0)},specularColor:{value:new pe(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Te},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Te},anisotropyVector:{value:new St},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Te}}]),vertexShader:ye.meshphysical_vert,fragmentShader:ye.meshphysical_frag};var Yo={r:0,b:0,g:0};function yg(i,t,e,n,s,r,a){let o=new pe(0),c=r===!0?0:1,l,u,f=null,p=0,m=null;function v(_,g){let A=!1,M=g.isScene===!0?g.background:null;M&&M.isTexture&&(M=(g.backgroundBlurriness>0?e:t).get(M)),M===null?S(o,c):M&&M.isColor&&(S(M,1),A=!0);let N=i.xr.getEnvironmentBlendMode();N==="additive"?n.buffers.color.setClear(0,0,0,1,a):N==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,a),(i.autoClear||A)&&i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil),M&&(M.isCubeTexture||M.mapping===Da)?(u===void 0&&(u=new De(new Ie(1,1,1),new Mn({name:"BackgroundCubeMaterial",uniforms:gr(vi.backgroundCube.uniforms),vertexShader:vi.backgroundCube.vertexShader,fragmentShader:vi.backgroundCube.fragmentShader,side:Tn,depthTest:!1,depthWrite:!1,fog:!1})),u.geometry.deleteAttribute("normal"),u.geometry.deleteAttribute("uv"),u.onBeforeRender=function(V,O,k){this.matrixWorld.copyPosition(k.matrixWorld)},Object.defineProperty(u.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),s.update(u)),u.material.uniforms.envMap.value=M,u.material.uniforms.flipEnvMap.value=M.isCubeTexture&&M.isRenderTargetTexture===!1?-1:1,u.material.uniforms.backgroundBlurriness.value=g.backgroundBlurriness,u.material.uniforms.backgroundIntensity.value=g.backgroundIntensity,u.material.toneMapped=Ge.getTransfer(M.colorSpace)!==Ye,(f!==M||p!==M.version||m!==i.toneMapping)&&(u.material.needsUpdate=!0,f=M,p=M.version,m=i.toneMapping),u.layers.enableAll(),_.unshift(u,u.geometry,u.material,0,0,null)):M&&M.isTexture&&(l===void 0&&(l=new De(new _n(2,2),new Mn({name:"BackgroundMaterial",uniforms:gr(vi.background.uniforms),vertexShader:vi.background.vertexShader,fragmentShader:vi.background.fragmentShader,side:is,depthTest:!1,depthWrite:!1,fog:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),s.update(l)),l.material.uniforms.t2D.value=M,l.material.uniforms.backgroundIntensity.value=g.backgroundIntensity,l.material.toneMapped=Ge.getTransfer(M.colorSpace)!==Ye,M.matrixAutoUpdate===!0&&M.updateMatrix(),l.material.uniforms.uvTransform.value.copy(M.matrix),(f!==M||p!==M.version||m!==i.toneMapping)&&(l.material.needsUpdate=!0,f=M,p=M.version,m=i.toneMapping),l.layers.enableAll(),_.unshift(l,l.geometry,l.material,0,0,null))}function S(_,g){_.getRGB(Yo,Lf(i)),n.buffers.color.setClear(Yo.r,Yo.g,Yo.b,g,a)}return{getClearColor:function(){return o},setClearColor:function(_,g=1){o.set(_),c=g,S(o,c)},getClearAlpha:function(){return c},setClearAlpha:function(_){c=_,S(o,c)},render:v}}function Mg(i,t,e,n){let s=i.getParameter(i.MAX_VERTEX_ATTRIBS),r=n.isWebGL2?null:t.get("OES_vertex_array_object"),a=n.isWebGL2||r!==null,o={},c=_(null),l=c,u=!1;function f(X,K,Q,it,dt){let st=!1;if(a){let lt=S(it,Q,K);l!==lt&&(l=lt,m(l.object)),st=g(X,it,Q,dt),st&&A(X,it,Q,dt)}else{let lt=K.wireframe===!0;(l.geometry!==it.id||l.program!==Q.id||l.wireframe!==lt)&&(l.geometry=it.id,l.program=Q.id,l.wireframe=lt,st=!0)}dt!==null&&e.update(dt,i.ELEMENT_ARRAY_BUFFER),(st||u)&&(u=!1,J(X,K,Q,it),dt!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(dt).buffer))}function p(){return n.isWebGL2?i.createVertexArray():r.createVertexArrayOES()}function m(X){return n.isWebGL2?i.bindVertexArray(X):r.bindVertexArrayOES(X)}function v(X){return n.isWebGL2?i.deleteVertexArray(X):r.deleteVertexArrayOES(X)}function S(X,K,Q){let it=Q.wireframe===!0,dt=o[X.id];dt===void 0&&(dt={},o[X.id]=dt);let st=dt[K.id];st===void 0&&(st={},dt[K.id]=st);let lt=st[it];return lt===void 0&&(lt=_(p()),st[it]=lt),lt}function _(X){let K=[],Q=[],it=[];for(let dt=0;dt<s;dt++)K[dt]=0,Q[dt]=0,it[dt]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:K,enabledAttributes:Q,attributeDivisors:it,object:X,attributes:{},index:null}}function g(X,K,Q,it){let dt=l.attributes,st=K.attributes,lt=0,ht=Q.getAttributes();for(let Ft in ht)if(ht[Ft].location>=0){let ft=dt[Ft],Ot=st[Ft];if(Ot===void 0&&(Ft==="instanceMatrix"&&X.instanceMatrix&&(Ot=X.instanceMatrix),Ft==="instanceColor"&&X.instanceColor&&(Ot=X.instanceColor)),ft===void 0||ft.attribute!==Ot||Ot&&ft.data!==Ot.data)return!0;lt++}return l.attributesNum!==lt||l.index!==it}function A(X,K,Q,it){let dt={},st=K.attributes,lt=0,ht=Q.getAttributes();for(let Ft in ht)if(ht[Ft].location>=0){let ft=st[Ft];ft===void 0&&(Ft==="instanceMatrix"&&X.instanceMatrix&&(ft=X.instanceMatrix),Ft==="instanceColor"&&X.instanceColor&&(ft=X.instanceColor));let Ot={};Ot.attribute=ft,ft&&ft.data&&(Ot.data=ft.data),dt[Ft]=Ot,lt++}l.attributes=dt,l.attributesNum=lt,l.index=it}function M(){let X=l.newAttributes;for(let K=0,Q=X.length;K<Q;K++)X[K]=0}function N(X){V(X,0)}function V(X,K){let Q=l.newAttributes,it=l.enabledAttributes,dt=l.attributeDivisors;Q[X]=1,it[X]===0&&(i.enableVertexAttribArray(X),it[X]=1),dt[X]!==K&&((n.isWebGL2?i:t.get("ANGLE_instanced_arrays"))[n.isWebGL2?"vertexAttribDivisor":"vertexAttribDivisorANGLE"](X,K),dt[X]=K)}function O(){let X=l.newAttributes,K=l.enabledAttributes;for(let Q=0,it=K.length;Q<it;Q++)K[Q]!==X[Q]&&(i.disableVertexAttribArray(Q),K[Q]=0)}function k(X,K,Q,it,dt,st,lt){lt===!0?i.vertexAttribIPointer(X,K,Q,dt,st):i.vertexAttribPointer(X,K,Q,it,dt,st)}function J(X,K,Q,it){if(n.isWebGL2===!1&&(X.isInstancedMesh||it.isInstancedBufferGeometry)&&t.get("ANGLE_instanced_arrays")===null)return;M();let dt=it.attributes,st=Q.getAttributes(),lt=K.defaultAttributeValues;for(let ht in st){let Ft=st[ht];if(Ft.location>=0){let rt=dt[ht];if(rt===void 0&&(ht==="instanceMatrix"&&X.instanceMatrix&&(rt=X.instanceMatrix),ht==="instanceColor"&&X.instanceColor&&(rt=X.instanceColor)),rt!==void 0){let ft=rt.normalized,Ot=rt.itemSize,zt=e.get(rt);if(zt===void 0)continue;let Ht=zt.buffer,ce=zt.type,jt=zt.bytesPerElement,Yt=n.isWebGL2===!0&&(ce===i.INT||ce===i.UNSIGNED_INT||rt.gpuType===yf);if(rt.isInterleavedBufferAttribute){let fe=rt.data,H=fe.stride,Rt=rt.offset;if(fe.isInstancedInterleavedBuffer){for(let ot=0;ot<Ft.locationSize;ot++)V(Ft.location+ot,fe.meshPerAttribute);X.isInstancedMesh!==!0&&it._maxInstanceCount===void 0&&(it._maxInstanceCount=fe.meshPerAttribute*fe.count)}else for(let ot=0;ot<Ft.locationSize;ot++)N(Ft.location+ot);i.bindBuffer(i.ARRAY_BUFFER,Ht);for(let ot=0;ot<Ft.locationSize;ot++)k(Ft.location+ot,Ot/Ft.locationSize,ce,ft,H*jt,(Rt+Ot/Ft.locationSize*ot)*jt,Yt)}else{if(rt.isInstancedBufferAttribute){for(let fe=0;fe<Ft.locationSize;fe++)V(Ft.location+fe,rt.meshPerAttribute);X.isInstancedMesh!==!0&&it._maxInstanceCount===void 0&&(it._maxInstanceCount=rt.meshPerAttribute*rt.count)}else for(let fe=0;fe<Ft.locationSize;fe++)N(Ft.location+fe);i.bindBuffer(i.ARRAY_BUFFER,Ht);for(let fe=0;fe<Ft.locationSize;fe++)k(Ft.location+fe,Ot/Ft.locationSize,ce,ft,Ot*jt,Ot/Ft.locationSize*fe*jt,Yt)}}else if(lt!==void 0){let ft=lt[ht];if(ft!==void 0)switch(ft.length){case 2:i.vertexAttrib2fv(Ft.location,ft);break;case 3:i.vertexAttrib3fv(Ft.location,ft);break;case 4:i.vertexAttrib4fv(Ft.location,ft);break;default:i.vertexAttrib1fv(Ft.location,ft)}}}}O()}function T(){at();for(let X in o){let K=o[X];for(let Q in K){let it=K[Q];for(let dt in it)v(it[dt].object),delete it[dt];delete K[Q]}delete o[X]}}function D(X){if(o[X.id]===void 0)return;let K=o[X.id];for(let Q in K){let it=K[Q];for(let dt in it)v(it[dt].object),delete it[dt];delete K[Q]}delete o[X.id]}function $(X){for(let K in o){let Q=o[K];if(Q[X.id]===void 0)continue;let it=Q[X.id];for(let dt in it)v(it[dt].object),delete it[dt];delete Q[X.id]}}function at(){yt(),u=!0,l!==c&&(l=c,m(l.object))}function yt(){c.geometry=null,c.program=null,c.wireframe=!1}return{setup:f,reset:at,resetDefaultState:yt,dispose:T,releaseStatesOfGeometry:D,releaseStatesOfProgram:$,initAttributes:M,enableAttribute:N,disableUnusedAttributes:O}}function Sg(i,t,e,n){let s=n.isWebGL2,r;function a(u){r=u}function o(u,f){i.drawArrays(r,u,f),e.update(f,r,1)}function c(u,f,p){if(p===0)return;let m,v;if(s)m=i,v="drawArraysInstanced";else if(m=t.get("ANGLE_instanced_arrays"),v="drawArraysInstancedANGLE",m===null){console.error("THREE.WebGLBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}m[v](r,u,f,p),e.update(f,r,p)}function l(u,f,p){if(p===0)return;let m=t.get("WEBGL_multi_draw");if(m===null)for(let v=0;v<p;v++)this.render(u[v],f[v]);else{m.multiDrawArraysWEBGL(r,u,0,f,0,p);let v=0;for(let S=0;S<p;S++)v+=f[S];e.update(v,r,1)}}this.setMode=a,this.render=o,this.renderInstances=c,this.renderMultiDraw=l}function bg(i,t,e){let n;function s(){if(n!==void 0)return n;if(t.has("EXT_texture_filter_anisotropic")===!0){let k=t.get("EXT_texture_filter_anisotropic");n=i.getParameter(k.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else n=0;return n}function r(k){if(k==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";k="mediump"}return k==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let a=typeof WebGL2RenderingContext<"u"&&i.constructor.name==="WebGL2RenderingContext",o=e.precision!==void 0?e.precision:"highp",c=r(o);c!==o&&(console.warn("THREE.WebGLRenderer:",o,"not supported, using",c,"instead."),o=c);let l=a||t.has("WEBGL_draw_buffers"),u=e.logarithmicDepthBuffer===!0,f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),p=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),m=i.getParameter(i.MAX_TEXTURE_SIZE),v=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),S=i.getParameter(i.MAX_VERTEX_ATTRIBS),_=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),g=i.getParameter(i.MAX_VARYING_VECTORS),A=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),M=p>0,N=a||t.has("OES_texture_float"),V=M&&N,O=a?i.getParameter(i.MAX_SAMPLES):0;return{isWebGL2:a,drawBuffers:l,getMaxAnisotropy:s,getMaxPrecision:r,precision:o,logarithmicDepthBuffer:u,maxTextures:f,maxVertexTextures:p,maxTextureSize:m,maxCubemapSize:v,maxAttributes:S,maxVertexUniforms:_,maxVaryings:g,maxFragmentUniforms:A,vertexTextures:M,floatFragmentTextures:N,floatVertexTextures:V,maxSamples:O}}function Eg(i){let t=this,e=null,n=0,s=!1,r=!1,a=new Ui,o=new Te,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(f,p){let m=f.length!==0||p||n!==0||s;return s=p,n=f.length,m},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,p){e=u(f,p,0)},this.setState=function(f,p,m){let v=f.clippingPlanes,S=f.clipIntersection,_=f.clipShadows,g=i.get(f);if(!s||v===null||v.length===0||r&&!_)r?u(null):l();else{let A=r?0:n,M=A*4,N=g.clippingState||null;c.value=N,N=u(v,p,M,m);for(let V=0;V!==M;++V)N[V]=e[V];g.clippingState=N,this.numIntersection=S?this.numPlanes:0,this.numPlanes+=A}};function l(){c.value!==e&&(c.value=e,c.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function u(f,p,m,v){let S=f!==null?f.length:0,_=null;if(S!==0){if(_=c.value,v!==!0||_===null){let g=m+S*4,A=p.matrixWorldInverse;o.getNormalMatrix(A),(_===null||_.length<g)&&(_=new Float32Array(g));for(let M=0,N=m;M!==S;++M,N+=4)a.copy(f[M]).applyMatrix4(A,o),a.normal.toArray(_,N),_[N+3]=a.constant}c.value=_,c.needsUpdate=!0}return t.numPlanes=S,t.numIntersection=0,_}}function wg(i){let t=new WeakMap;function e(a,o){return o===Wc?a.mapping=dr:o===Xc&&(a.mapping=pr),a}function n(a){if(a&&a.isTexture){let o=a.mapping;if(o===Wc||o===Xc)if(t.has(a)){let c=t.get(a).texture;return e(c,a.mapping)}else{let c=a.image;if(c&&c.height>0){let l=new jc(c.height/2);return l.fromEquirectangularTexture(i,a),t.set(a,l),a.addEventListener("dispose",s),e(l.texture,a.mapping)}else return null}}return a}function s(a){let o=a.target;o.removeEventListener("dispose",s);let c=t.get(o);c!==void 0&&(t.delete(o),c.dispose())}function r(){t=new WeakMap}return{get:n,dispose:r}}var _a=class extends ma{constructor(t=-1,e=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-t,a=n+t,o=s+e,c=s-e;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,a=r+l*this.view.width,o-=u*this.view.offsetY,c=o-u*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,c,this.near,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},or=4,Fu=[.125,.215,.35,.446,.526,.582],Ms=20,Lc=new _a,Ou=new pe,Uc=null,Dc=0,Nc=0,vs=(1+Math.sqrt(5))/2,nr=1/vs,Bu=[new z(1,1,1),new z(-1,1,1),new z(1,1,-1),new z(-1,1,-1),new z(0,vs,nr),new z(0,vs,-nr),new z(nr,0,vs),new z(-nr,0,vs),new z(vs,nr,0),new z(-vs,nr,0)],_r=class{constructor(t){this._renderer=t,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(t,e=0,n=.1,s=100){Uc=this._renderer.getRenderTarget(),Dc=this._renderer.getActiveCubeFace(),Nc=this._renderer.getActiveMipmapLevel(),this._setSize(256);let r=this._allocateTargets();return r.depthBuffer=!0,this._sceneToCubeUV(t,n,s,r),e>0&&this._blur(r,0,0,e),this._applyPMREM(r),this._cleanup(r),r}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Hu(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=ku(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(t){this._lodMax=Math.floor(Math.log2(t)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let t=0;t<this._lodPlanes.length;t++)this._lodPlanes[t].dispose()}_cleanup(t){this._renderer.setRenderTarget(Uc,Dc,Nc),t.scissorTest=!1,Zo(t,0,0,t.width,t.height)}_fromTexture(t,e){t.mapping===dr||t.mapping===pr?this._setSize(t.image.length===0?16:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4),Uc=this._renderer.getRenderTarget(),Dc=this._renderer.getActiveCubeFace(),Nc=this._renderer.getActiveMipmapLevel();let n=e||this._allocateTargets();return this._textureToCubeUV(t,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let t=3*Math.max(this._cubeSize,112),e=4*this._cubeSize,n={magFilter:Jn,minFilter:Jn,generateMipmaps:!1,type:Zr,format:li,colorSpace:Fi,depthBuffer:!1},s=zu(t,e,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==t||this._pingPongRenderTarget.height!==e){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=zu(t,e,n);let{_lodMax:r}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=Tg(r)),this._blurMaterial=Ag(r,t,e)}return s}_compileMaterial(t){let e=new De(this._lodPlanes[0],t);this._renderer.compile(e,Lc)}_sceneToCubeUV(t,e,n,s){let o=new wn(90,1,e,n),c=[1,-1,1,1,1,1],l=[1,1,1,-1,-1,-1],u=this._renderer,f=u.autoClear,p=u.toneMapping;u.getClearColor(Ou),u.toneMapping=ts,u.autoClear=!1;let m=new Ts({name:"PMREM.Background",side:Tn,depthWrite:!1,depthTest:!1}),v=new De(new Ie,m),S=!1,_=t.background;_?_.isColor&&(m.color.copy(_),t.background=null,S=!0):(m.color.copy(Ou),S=!0);for(let g=0;g<6;g++){let A=g%3;A===0?(o.up.set(0,c[g],0),o.lookAt(l[g],0,0)):A===1?(o.up.set(0,0,c[g]),o.lookAt(0,l[g],0)):(o.up.set(0,c[g],0),o.lookAt(0,0,l[g]));let M=this._cubeSize;Zo(s,A*M,g>2?M:0,M,M),u.setRenderTarget(s),S&&u.render(v,o),u.render(t,o)}v.geometry.dispose(),v.material.dispose(),u.toneMapping=p,u.autoClear=f,t.background=_}_textureToCubeUV(t,e){let n=this._renderer,s=t.mapping===dr||t.mapping===pr;s?(this._cubemapMaterial===null&&(this._cubemapMaterial=Hu()),this._cubemapMaterial.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=ku());let r=s?this._cubemapMaterial:this._equirectMaterial,a=new De(this._lodPlanes[0],r),o=r.uniforms;o.envMap.value=t;let c=this._cubeSize;Zo(e,0,0,3*c,2*c),n.setRenderTarget(e),n.render(a,Lc)}_applyPMREM(t){let e=this._renderer,n=e.autoClear;e.autoClear=!1;for(let s=1;s<this._lodPlanes.length;s++){let r=Math.sqrt(this._sigmas[s]*this._sigmas[s]-this._sigmas[s-1]*this._sigmas[s-1]),a=Bu[(s-1)%Bu.length];this._blur(t,s-1,s,r,a)}e.autoClear=n}_blur(t,e,n,s,r){let a=this._pingPongRenderTarget;this._halfBlur(t,a,e,n,s,"latitudinal",r),this._halfBlur(a,t,n,n,s,"longitudinal",r)}_halfBlur(t,e,n,s,r,a,o){let c=this._renderer,l=this._blurMaterial;a!=="latitudinal"&&a!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let u=3,f=new De(this._lodPlanes[s],l),p=l.uniforms,m=this._sizeLods[n]-1,v=isFinite(r)?Math.PI/(2*m):2*Math.PI/(2*Ms-1),S=r/v,_=isFinite(r)?1+Math.floor(u*S):Ms;_>Ms&&console.warn(`sigmaRadians, ${r}, is too large and will clip, as it requested ${_} samples when the maximum is set to ${Ms}`);let g=[],A=0;for(let k=0;k<Ms;++k){let J=k/S,T=Math.exp(-J*J/2);g.push(T),k===0?A+=T:k<_&&(A+=2*T)}for(let k=0;k<g.length;k++)g[k]=g[k]/A;p.envMap.value=t.texture,p.samples.value=_,p.weights.value=g,p.latitudinal.value=a==="latitudinal",o&&(p.poleAxis.value=o);let{_lodMax:M}=this;p.dTheta.value=v,p.mipInt.value=M-n;let N=this._sizeLods[s],V=3*N*(s>M-or?s-M+or:0),O=4*(this._cubeSize-N);Zo(e,V,O,3*N,2*N),c.setRenderTarget(e),c.render(f,Lc)}};function Tg(i){let t=[],e=[],n=[],s=i,r=i-or+1+Fu.length;for(let a=0;a<r;a++){let o=Math.pow(2,s);e.push(o);let c=1/o;a>i-or?c=Fu[a-i+or-1]:a===0&&(c=0),n.push(c);let l=1/(o-2),u=-l,f=1+l,p=[u,u,f,u,f,f,u,u,f,f,u,f],m=6,v=6,S=3,_=2,g=1,A=new Float32Array(S*v*m),M=new Float32Array(_*v*m),N=new Float32Array(g*v*m);for(let O=0;O<m;O++){let k=O%3*2/3-1,J=O>2?0:-1,T=[k,J,0,k+2/3,J,0,k+2/3,J+1,0,k,J,0,k+2/3,J+1,0,k,J+1,0];A.set(T,S*v*O),M.set(p,_*v*O);let D=[O,O,O,O,O,O];N.set(D,g*v*O)}let V=new je;V.setAttribute("position",new yn(A,S)),V.setAttribute("uv",new yn(M,_)),V.setAttribute("faceIndex",new yn(N,g)),t.push(V),s>or&&s--}return{lodPlanes:t,sizeLods:e,sigmas:n}}function zu(i,t,e){let n=new Oi(i,t,e);return n.texture.mapping=Da,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function Zo(i,t,e,n,s){i.viewport.set(t,e,n,s),i.scissor.set(t,e,n,s)}function Ag(i,t,e){let n=new Float32Array(Ms),s=new z(0,1,0);return new Mn({name:"SphericalGaussianBlur",defines:{n:Ms,CUBEUV_TEXEL_WIDTH:1/t,CUBEUV_TEXEL_HEIGHT:1/e,CUBEUV_MAX_MIP:`${i}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:s}},vertexShader:kl(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;
			uniform int samples;
			uniform float weights[ n ];
			uniform bool latitudinal;
			uniform float dTheta;
			uniform float mipInt;
			uniform vec3 poleAxis;

			#define ENVMAP_TYPE_CUBE_UV
			#include <cube_uv_reflection_fragment>

			vec3 getSample( float theta, vec3 axis ) {

				float cosTheta = cos( theta );
				// Rodrigues' axis-angle rotation
				vec3 sampleDirection = vOutputDirection * cosTheta
					+ cross( axis, vOutputDirection ) * sin( theta )
					+ axis * dot( axis, vOutputDirection ) * ( 1.0 - cosTheta );

				return bilinearCubeUV( envMap, sampleDirection, mipInt );

			}

			void main() {

				vec3 axis = latitudinal ? poleAxis : cross( poleAxis, vOutputDirection );

				if ( all( equal( axis, vec3( 0.0 ) ) ) ) {

					axis = vec3( vOutputDirection.z, 0.0, - vOutputDirection.x );

				}

				axis = normalize( axis );

				gl_FragColor = vec4( 0.0, 0.0, 0.0, 1.0 );
				gl_FragColor.rgb += weights[ 0 ] * getSample( 0.0, axis );

				for ( int i = 1; i < n; i++ ) {

					if ( i >= samples ) {

						break;

					}

					float theta = dTheta * float( i );
					gl_FragColor.rgb += weights[ i ] * getSample( -1.0 * theta, axis );
					gl_FragColor.rgb += weights[ i ] * getSample( theta, axis );

				}

			}
		`,blending:Qi,depthTest:!1,depthWrite:!1})}function ku(){return new Mn({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:kl(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;

			#include <common>

			void main() {

				vec3 outputDirection = normalize( vOutputDirection );
				vec2 uv = equirectUv( outputDirection );

				gl_FragColor = vec4( texture2D ( envMap, uv ).rgb, 1.0 );

			}
		`,blending:Qi,depthTest:!1,depthWrite:!1})}function Hu(){return new Mn({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:kl(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:Qi,depthTest:!1,depthWrite:!1})}function kl(){return`

		precision mediump float;
		precision mediump int;

		attribute float faceIndex;

		varying vec3 vOutputDirection;

		// RH coordinate system; PMREM face-indexing convention
		vec3 getDirection( vec2 uv, float face ) {

			uv = 2.0 * uv - 1.0;

			vec3 direction = vec3( uv, 1.0 );

			if ( face == 0.0 ) {

				direction = direction.zyx; // ( 1, v, u ) pos x

			} else if ( face == 1.0 ) {

				direction = direction.xzy;
				direction.xz *= -1.0; // ( -u, 1, -v ) pos y

			} else if ( face == 2.0 ) {

				direction.x *= -1.0; // ( -u, v, 1 ) pos z

			} else if ( face == 3.0 ) {

				direction = direction.zyx;
				direction.xz *= -1.0; // ( -1, v, -u ) neg x

			} else if ( face == 4.0 ) {

				direction = direction.xzy;
				direction.xy *= -1.0; // ( -u, -1, v ) neg y

			} else if ( face == 5.0 ) {

				direction.z *= -1.0; // ( u, v, -1 ) neg z

			}

			return direction;

		}

		void main() {

			vOutputDirection = getDirection( uv, faceIndex );
			gl_Position = vec4( position, 1.0 );

		}
	`}function Rg(i){let t=new WeakMap,e=null;function n(o){if(o&&o.isTexture){let c=o.mapping,l=c===Wc||c===Xc,u=c===dr||c===pr;if(l||u)if(o.isRenderTargetTexture&&o.needsPMREMUpdate===!0){o.needsPMREMUpdate=!1;let f=t.get(o);return e===null&&(e=new _r(i)),f=l?e.fromEquirectangular(o,f):e.fromCubemap(o,f),t.set(o,f),f.texture}else{if(t.has(o))return t.get(o).texture;{let f=o.image;if(l&&f&&f.height>0||u&&f&&s(f)){e===null&&(e=new _r(i));let p=l?e.fromEquirectangular(o):e.fromCubemap(o);return t.set(o,p),o.addEventListener("dispose",r),p.texture}else return null}}}return o}function s(o){let c=0,l=6;for(let u=0;u<l;u++)o[u]!==void 0&&c++;return c===l}function r(o){let c=o.target;c.removeEventListener("dispose",r);let l=t.get(c);l!==void 0&&(t.delete(c),l.dispose())}function a(){t=new WeakMap,e!==null&&(e.dispose(),e=null)}return{get:n,dispose:a}}function Cg(i){let t={};function e(n){if(t[n]!==void 0)return t[n];let s;switch(n){case"WEBGL_depth_texture":s=i.getExtension("WEBGL_depth_texture")||i.getExtension("MOZ_WEBGL_depth_texture")||i.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":s=i.getExtension("EXT_texture_filter_anisotropic")||i.getExtension("MOZ_EXT_texture_filter_anisotropic")||i.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":s=i.getExtension("WEBGL_compressed_texture_s3tc")||i.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":s=i.getExtension("WEBGL_compressed_texture_pvrtc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:s=i.getExtension(n)}return t[n]=s,s}return{has:function(n){return e(n)!==null},init:function(n){n.isWebGL2?(e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance")):(e("WEBGL_depth_texture"),e("OES_texture_float"),e("OES_texture_half_float"),e("OES_texture_half_float_linear"),e("OES_standard_derivatives"),e("OES_element_index_uint"),e("OES_vertex_array_object"),e("ANGLE_instanced_arrays")),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture")},get:function(n){let s=e(n);return s===null&&console.warn("THREE.WebGLRenderer: "+n+" extension not supported."),s}}}function Pg(i,t,e,n){let s={},r=new WeakMap;function a(f){let p=f.target;p.index!==null&&t.remove(p.index);for(let v in p.attributes)t.remove(p.attributes[v]);for(let v in p.morphAttributes){let S=p.morphAttributes[v];for(let _=0,g=S.length;_<g;_++)t.remove(S[_])}p.removeEventListener("dispose",a),delete s[p.id];let m=r.get(p);m&&(t.remove(m),r.delete(p)),n.releaseStatesOfGeometry(p),p.isInstancedBufferGeometry===!0&&delete p._maxInstanceCount,e.memory.geometries--}function o(f,p){return s[p.id]===!0||(p.addEventListener("dispose",a),s[p.id]=!0,e.memory.geometries++),p}function c(f){let p=f.attributes;for(let v in p)t.update(p[v],i.ARRAY_BUFFER);let m=f.morphAttributes;for(let v in m){let S=m[v];for(let _=0,g=S.length;_<g;_++)t.update(S[_],i.ARRAY_BUFFER)}}function l(f){let p=[],m=f.index,v=f.attributes.position,S=0;if(m!==null){let A=m.array;S=m.version;for(let M=0,N=A.length;M<N;M+=3){let V=A[M+0],O=A[M+1],k=A[M+2];p.push(V,O,O,k,k,V)}}else if(v!==void 0){let A=v.array;S=v.version;for(let M=0,N=A.length/3-1;M<N;M+=3){let V=M+0,O=M+1,k=M+2;p.push(V,O,O,k,k,V)}}else return;let _=new(Pf(p)?pa:da)(p,1);_.version=S;let g=r.get(f);g&&t.remove(g),r.set(f,_)}function u(f){let p=r.get(f);if(p){let m=f.index;m!==null&&p.version<m.version&&l(f)}else l(f);return r.get(f)}return{get:o,update:c,getWireframeAttribute:u}}function Ig(i,t,e,n){let s=n.isWebGL2,r;function a(m){r=m}let o,c;function l(m){o=m.type,c=m.bytesPerElement}function u(m,v){i.drawElements(r,v,o,m*c),e.update(v,r,1)}function f(m,v,S){if(S===0)return;let _,g;if(s)_=i,g="drawElementsInstanced";else if(_=t.get("ANGLE_instanced_arrays"),g="drawElementsInstancedANGLE",_===null){console.error("THREE.WebGLIndexedBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}_[g](r,v,o,m*c,S),e.update(v,r,S)}function p(m,v,S){if(S===0)return;let _=t.get("WEBGL_multi_draw");if(_===null)for(let g=0;g<S;g++)this.render(m[g]/c,v[g]);else{_.multiDrawElementsWEBGL(r,v,0,o,m,0,S);let g=0;for(let A=0;A<S;A++)g+=v[A];e.update(g,r,1)}}this.setMode=a,this.setIndex=l,this.render=u,this.renderInstances=f,this.renderMultiDraw=p}function Lg(i){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(e.calls++,a){case i.TRIANGLES:e.triangles+=o*(r/3);break;case i.LINES:e.lines+=o*(r/2);break;case i.LINE_STRIP:e.lines+=o*(r-1);break;case i.LINE_LOOP:e.lines+=o*r;break;case i.POINTS:e.points+=o*r;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",a);break}}function s(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:s,update:n}}function Ug(i,t){return i[0]-t[0]}function Dg(i,t){return Math.abs(t[1])-Math.abs(i[1])}function Ng(i,t,e){let n={},s=new Float32Array(8),r=new WeakMap,a=new Ke,o=[];for(let l=0;l<8;l++)o[l]=[l,0];function c(l,u,f){let p=l.morphTargetInfluences;if(t.isWebGL2===!0){let m=u.morphAttributes.position||u.morphAttributes.normal||u.morphAttributes.color,v=m!==void 0?m.length:0,S=r.get(u);if(S===void 0||S.count!==v){let X=function(){at.dispose(),r.delete(u),u.removeEventListener("dispose",X)};S!==void 0&&S.texture.dispose();let A=u.morphAttributes.position!==void 0,M=u.morphAttributes.normal!==void 0,N=u.morphAttributes.color!==void 0,V=u.morphAttributes.position||[],O=u.morphAttributes.normal||[],k=u.morphAttributes.color||[],J=0;A===!0&&(J=1),M===!0&&(J=2),N===!0&&(J=3);let T=u.attributes.position.count*J,D=1;T>t.maxTextureSize&&(D=Math.ceil(T/t.maxTextureSize),T=t.maxTextureSize);let $=new Float32Array(T*D*4*v),at=new fa($,T,D,v);at.type=ji,at.needsUpdate=!0;let yt=J*4;for(let K=0;K<v;K++){let Q=V[K],it=O[K],dt=k[K],st=T*D*4*K;for(let lt=0;lt<Q.count;lt++){let ht=lt*yt;A===!0&&(a.fromBufferAttribute(Q,lt),$[st+ht+0]=a.x,$[st+ht+1]=a.y,$[st+ht+2]=a.z,$[st+ht+3]=0),M===!0&&(a.fromBufferAttribute(it,lt),$[st+ht+4]=a.x,$[st+ht+5]=a.y,$[st+ht+6]=a.z,$[st+ht+7]=0),N===!0&&(a.fromBufferAttribute(dt,lt),$[st+ht+8]=a.x,$[st+ht+9]=a.y,$[st+ht+10]=a.z,$[st+ht+11]=dt.itemSize===4?a.w:1)}}S={count:v,texture:at,size:new St(T,D)},r.set(u,S),u.addEventListener("dispose",X)}let _=0;for(let A=0;A<p.length;A++)_+=p[A];let g=u.morphTargetsRelative?1:1-_;f.getUniforms().setValue(i,"morphTargetBaseInfluence",g),f.getUniforms().setValue(i,"morphTargetInfluences",p),f.getUniforms().setValue(i,"morphTargetsTexture",S.texture,e),f.getUniforms().setValue(i,"morphTargetsTextureSize",S.size)}else{let m=p===void 0?0:p.length,v=n[u.id];if(v===void 0||v.length!==m){v=[];for(let M=0;M<m;M++)v[M]=[M,0];n[u.id]=v}for(let M=0;M<m;M++){let N=v[M];N[0]=M,N[1]=p[M]}v.sort(Dg);for(let M=0;M<8;M++)M<m&&v[M][1]?(o[M][0]=v[M][0],o[M][1]=v[M][1]):(o[M][0]=Number.MAX_SAFE_INTEGER,o[M][1]=0);o.sort(Ug);let S=u.morphAttributes.position,_=u.morphAttributes.normal,g=0;for(let M=0;M<8;M++){let N=o[M],V=N[0],O=N[1];V!==Number.MAX_SAFE_INTEGER&&O?(S&&u.getAttribute("morphTarget"+M)!==S[V]&&u.setAttribute("morphTarget"+M,S[V]),_&&u.getAttribute("morphNormal"+M)!==_[V]&&u.setAttribute("morphNormal"+M,_[V]),s[M]=O,g+=O):(S&&u.hasAttribute("morphTarget"+M)===!0&&u.deleteAttribute("morphTarget"+M),_&&u.hasAttribute("morphNormal"+M)===!0&&u.deleteAttribute("morphNormal"+M),s[M]=0)}let A=u.morphTargetsRelative?1:1-g;f.getUniforms().setValue(i,"morphTargetBaseInfluence",A),f.getUniforms().setValue(i,"morphTargetInfluences",s)}}return{update:c}}function Fg(i,t,e,n){let s=new WeakMap;function r(c){let l=n.render.frame,u=c.geometry,f=t.get(c,u);if(s.get(f)!==l&&(t.update(f),s.set(f,l)),c.isInstancedMesh&&(c.hasEventListener("dispose",o)===!1&&c.addEventListener("dispose",o),s.get(c)!==l&&(e.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&e.update(c.instanceColor,i.ARRAY_BUFFER),s.set(c,l))),c.isSkinnedMesh){let p=c.skeleton;s.get(p)!==l&&(p.update(),s.set(p,l))}return f}function a(){s=new WeakMap}function o(c){let l=c.target;l.removeEventListener("dispose",o),e.remove(l.instanceMatrix),l.instanceColor!==null&&e.remove(l.instanceColor)}return{update:r,dispose:a}}var xa=class extends Hn{constructor(t,e,n,s,r,a,o,c,l,u){if(u=u!==void 0?u:bs,u!==bs&&u!==mr)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");n===void 0&&u===bs&&(n=Ki),n===void 0&&u===mr&&(n=Ss),super(null,s,r,a,o,c,u,n,l),this.isDepthTexture=!0,this.image={width:t,height:e},this.magFilter=o!==void 0?o:Ln,this.minFilter=c!==void 0?c:Ln,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return this.compareFunction!==null&&(e.compareFunction=this.compareFunction),e}},Df=new Hn,Nf=new xa(1,1);Nf.compareFunction=Cf;var Ff=new fa,Of=new Jc,Bf=new ga,Gu=[],Vu=[],Wu=new Float32Array(16),Xu=new Float32Array(9),qu=new Float32Array(4);function Sr(i,t,e){let n=i[0];if(n<=0||n>0)return i;let s=t*e,r=Gu[s];if(r===void 0&&(r=new Float32Array(s),Gu[s]=r),t!==0){n.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,i[a].toArray(r,o)}return r}function fn(i,t){if(i.length!==t.length)return!1;for(let e=0,n=i.length;e<n;e++)if(i[e]!==t[e])return!1;return!0}function dn(i,t){for(let e=0,n=t.length;e<n;e++)i[e]=t[e]}function Fa(i,t){let e=Vu[t];e===void 0&&(e=new Int32Array(t),Vu[t]=e);for(let n=0;n!==t;++n)e[n]=i.allocateTextureUnit();return e}function Og(i,t){let e=this.cache;e[0]!==t&&(i.uniform1f(this.addr,t),e[0]=t)}function Bg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(fn(e,t))return;i.uniform2fv(this.addr,t),dn(e,t)}}function zg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(i.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(fn(e,t))return;i.uniform3fv(this.addr,t),dn(e,t)}}function kg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(fn(e,t))return;i.uniform4fv(this.addr,t),dn(e,t)}}function Hg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(fn(e,t))return;i.uniformMatrix2fv(this.addr,!1,t),dn(e,t)}else{if(fn(e,n))return;qu.set(n),i.uniformMatrix2fv(this.addr,!1,qu),dn(e,n)}}function Gg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(fn(e,t))return;i.uniformMatrix3fv(this.addr,!1,t),dn(e,t)}else{if(fn(e,n))return;Xu.set(n),i.uniformMatrix3fv(this.addr,!1,Xu),dn(e,n)}}function Vg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(fn(e,t))return;i.uniformMatrix4fv(this.addr,!1,t),dn(e,t)}else{if(fn(e,n))return;Wu.set(n),i.uniformMatrix4fv(this.addr,!1,Wu),dn(e,n)}}function Wg(i,t){let e=this.cache;e[0]!==t&&(i.uniform1i(this.addr,t),e[0]=t)}function Xg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(fn(e,t))return;i.uniform2iv(this.addr,t),dn(e,t)}}function qg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(fn(e,t))return;i.uniform3iv(this.addr,t),dn(e,t)}}function Yg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(fn(e,t))return;i.uniform4iv(this.addr,t),dn(e,t)}}function Zg(i,t){let e=this.cache;e[0]!==t&&(i.uniform1ui(this.addr,t),e[0]=t)}function $g(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(fn(e,t))return;i.uniform2uiv(this.addr,t),dn(e,t)}}function Jg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(fn(e,t))return;i.uniform3uiv(this.addr,t),dn(e,t)}}function Kg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(fn(e,t))return;i.uniform4uiv(this.addr,t),dn(e,t)}}function jg(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r=this.type===i.SAMPLER_2D_SHADOW?Nf:Df;e.setTexture2D(t||r,s)}function Qg(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture3D(t||Of,s)}function t_(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTextureCube(t||Bf,s)}function e_(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture2DArray(t||Ff,s)}function n_(i){switch(i){case 5126:return Og;case 35664:return Bg;case 35665:return zg;case 35666:return kg;case 35674:return Hg;case 35675:return Gg;case 35676:return Vg;case 5124:case 35670:return Wg;case 35667:case 35671:return Xg;case 35668:case 35672:return qg;case 35669:case 35673:return Yg;case 5125:return Zg;case 36294:return $g;case 36295:return Jg;case 36296:return Kg;case 35678:case 36198:case 36298:case 36306:case 35682:return jg;case 35679:case 36299:case 36307:return Qg;case 35680:case 36300:case 36308:case 36293:return t_;case 36289:case 36303:case 36311:case 36292:return e_}}function i_(i,t){i.uniform1fv(this.addr,t)}function s_(i,t){let e=Sr(t,this.size,2);i.uniform2fv(this.addr,e)}function r_(i,t){let e=Sr(t,this.size,3);i.uniform3fv(this.addr,e)}function o_(i,t){let e=Sr(t,this.size,4);i.uniform4fv(this.addr,e)}function a_(i,t){let e=Sr(t,this.size,4);i.uniformMatrix2fv(this.addr,!1,e)}function c_(i,t){let e=Sr(t,this.size,9);i.uniformMatrix3fv(this.addr,!1,e)}function l_(i,t){let e=Sr(t,this.size,16);i.uniformMatrix4fv(this.addr,!1,e)}function h_(i,t){i.uniform1iv(this.addr,t)}function u_(i,t){i.uniform2iv(this.addr,t)}function f_(i,t){i.uniform3iv(this.addr,t)}function d_(i,t){i.uniform4iv(this.addr,t)}function p_(i,t){i.uniform1uiv(this.addr,t)}function m_(i,t){i.uniform2uiv(this.addr,t)}function g_(i,t){i.uniform3uiv(this.addr,t)}function __(i,t){i.uniform4uiv(this.addr,t)}function x_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);fn(n,r)||(i.uniform1iv(this.addr,r),dn(n,r));for(let a=0;a!==s;++a)e.setTexture2D(t[a]||Df,r[a])}function v_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);fn(n,r)||(i.uniform1iv(this.addr,r),dn(n,r));for(let a=0;a!==s;++a)e.setTexture3D(t[a]||Of,r[a])}function y_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);fn(n,r)||(i.uniform1iv(this.addr,r),dn(n,r));for(let a=0;a!==s;++a)e.setTextureCube(t[a]||Bf,r[a])}function M_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);fn(n,r)||(i.uniform1iv(this.addr,r),dn(n,r));for(let a=0;a!==s;++a)e.setTexture2DArray(t[a]||Ff,r[a])}function S_(i){switch(i){case 5126:return i_;case 35664:return s_;case 35665:return r_;case 35666:return o_;case 35674:return a_;case 35675:return c_;case 35676:return l_;case 5124:case 35670:return h_;case 35667:case 35671:return u_;case 35668:case 35672:return f_;case 35669:case 35673:return d_;case 5125:return p_;case 36294:return m_;case 36295:return g_;case 36296:return __;case 35678:case 36198:case 36298:case 36306:case 35682:return x_;case 35679:case 36299:case 36307:return v_;case 35680:case 36300:case 36308:case 36293:return y_;case 36289:case 36303:case 36311:case 36292:return M_}}var Qc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=n_(e.type)}},tl=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=S_(e.type)}},el=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(t,e[o.id],n)}}},Fc=/(\w+)(\])?(\[|\.)?/g;function Yu(i,t){i.seq.push(t),i.map[t.id]=t}function b_(i,t,e){let n=i.name,s=n.length;for(Fc.lastIndex=0;;){let r=Fc.exec(n),a=Fc.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===s){Yu(e,l===void 0?new Qc(o,i,t):new tl(o,i,t));break}else{let f=e.map[o];f===void 0&&(f=new el(o),Yu(e,f)),e=f}}}var ur=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let s=0;s<n;++s){let r=t.getActiveUniform(e,s),a=t.getUniformLocation(e,r.name);b_(r,a,this)}}setValue(t,e,n,s){let r=this.map[e];r!==void 0&&r.setValue(t,n,s)}setOptional(t,e,n){let s=e[n];s!==void 0&&this.setValue(t,n,s)}static upload(t,e,n,s){for(let r=0,a=e.length;r!==a;++r){let o=e[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(t,c.value,s)}}static seqWithValue(t,e){let n=[];for(let s=0,r=t.length;s!==r;++s){let a=t[s];a.id in e&&n.push(a)}return n}};function Zu(i,t,e){let n=i.createShader(t);return i.shaderSource(n,e),i.compileShader(n),n}var E_=37297,w_=0;function T_(i,t){let e=i.split(`
`),n=[],s=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}function A_(i){let t=Ge.getPrimaries(Ge.workingColorSpace),e=Ge.getPrimaries(i),n;switch(t===e?n="":t===aa&&e===oa?n="LinearDisplayP3ToLinearSRGB":t===oa&&e===aa&&(n="LinearSRGBToLinearDisplayP3"),i){case Fi:case Na:return[n,"LinearTransferOETF"];case an:case Ol:return[n,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space:",i),[n,"LinearTransferOETF"]}}function $u(i,t,e){let n=i.getShaderParameter(t,i.COMPILE_STATUS),s=i.getShaderInfoLog(t).trim();if(n&&s==="")return"";let r=/ERROR: 0:(\d+)/.exec(s);if(r){let a=parseInt(r[1]);return e.toUpperCase()+`

`+s+`

`+T_(i.getShaderSource(t),a)}else return s}function R_(i,t){let e=A_(t);return`vec4 ${i}( vec4 value ) { return ${e[0]}( ${e[1]}( value ) ); }`}function C_(i,t){let e;switch(t){case Od:e="Linear";break;case Bd:e="Reinhard";break;case zd:e="OptimizedCineon";break;case Dl:e="ACESFilmic";break;case Hd:e="AgX";break;case kd:e="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",t),e="Linear"}return"vec3 "+i+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}function P_(i){return[i.extensionDerivatives||i.envMapCubeUVHeight||i.bumpMap||i.normalMapTangentSpace||i.clearcoatNormalMap||i.flatShading||i.shaderID==="physical"?"#extension GL_OES_standard_derivatives : enable":"",(i.extensionFragDepth||i.logarithmicDepthBuffer)&&i.rendererExtensionFragDepth?"#extension GL_EXT_frag_depth : enable":"",i.extensionDrawBuffers&&i.rendererExtensionDrawBuffers?"#extension GL_EXT_draw_buffers : require":"",(i.extensionShaderTextureLOD||i.envMap||i.transmission)&&i.rendererExtensionShaderTextureLod?"#extension GL_EXT_shader_texture_lod : enable":""].filter(ar).join(`
`)}function I_(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":""].filter(ar).join(`
`)}function L_(i){let t=[];for(let e in i){let n=i[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function U_(i,t){let e={},n=i.getProgramParameter(t,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(t,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:i.getAttribLocation(t,a),locationSize:o}}return e}function ar(i){return i!==""}function Ju(i,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return i.replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows)}function Ku(i,t){return i.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var D_=/^[ \t]*#include +<([\w\d./]+)>/gm;function nl(i){return i.replace(D_,F_)}var N_=new Map([["encodings_fragment","colorspace_fragment"],["encodings_pars_fragment","colorspace_pars_fragment"],["output_fragment","opaque_fragment"]]);function F_(i,t){let e=ye[t];if(e===void 0){let n=N_.get(t);if(n!==void 0)e=ye[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',t,n);else throw new Error("Can not resolve #include <"+t+">")}return nl(e)}var O_=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function ju(i){return i.replace(O_,B_)}function B_(i,t,e,n){let s="";for(let r=parseInt(t);r<parseInt(e);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Qu(i){let t="precision "+i.precision+` float;
precision `+i.precision+" int;";return i.precision==="highp"?t+=`
#define HIGH_PRECISION`:i.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}function z_(i){let t="SHADOWMAP_TYPE_BASIC";return i.shadowMapType===_f?t="SHADOWMAP_TYPE_PCF":i.shadowMapType===Ul?t="SHADOWMAP_TYPE_PCF_SOFT":i.shadowMapType===Li&&(t="SHADOWMAP_TYPE_VSM"),t}function k_(i){let t="ENVMAP_TYPE_CUBE";if(i.envMap)switch(i.envMapMode){case dr:case pr:t="ENVMAP_TYPE_CUBE";break;case Da:t="ENVMAP_TYPE_CUBE_UV";break}return t}function H_(i){let t="ENVMAP_MODE_REFLECTION";return i.envMap&&i.envMapMode===pr&&(t="ENVMAP_MODE_REFRACTION"),t}function G_(i){let t="ENVMAP_BLENDING_NONE";if(i.envMap)switch(i.combine){case xf:t="ENVMAP_BLENDING_MULTIPLY";break;case Nd:t="ENVMAP_BLENDING_MIX";break;case Fd:t="ENVMAP_BLENDING_ADD";break}return t}function V_(i){let t=i.envMapCubeUVHeight;if(t===null)return null;let e=Math.log2(t)-2,n=1/t;return{texelWidth:1/(3*Math.max(Math.pow(2,e),112)),texelHeight:n,maxMip:e}}function W_(i,t,e,n){let s=i.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,c=z_(e),l=k_(e),u=H_(e),f=G_(e),p=V_(e),m=e.isWebGL2?"":P_(e),v=I_(e),S=L_(r),_=s.createProgram(),g,A,M=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(g=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S].filter(ar).join(`
`),g.length>0&&(g+=`
`),A=[m,"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S].filter(ar).join(`
`),A.length>0&&(A+=`
`)):(g=[Qu(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+u:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors&&e.isWebGL2?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_TEXTURE":"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.useLegacyLights?"#define LEGACY_LIGHTS":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.logarithmicDepthBuffer&&e.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#if ( defined( USE_MORPHTARGETS ) && ! defined( MORPHTARGETS_TEXTURE ) )","	attribute vec3 morphTarget0;","	attribute vec3 morphTarget1;","	attribute vec3 morphTarget2;","	attribute vec3 morphTarget3;","	#ifdef USE_MORPHNORMALS","		attribute vec3 morphNormal0;","		attribute vec3 morphNormal1;","		attribute vec3 morphNormal2;","		attribute vec3 morphNormal3;","	#else","		attribute vec3 morphTarget4;","		attribute vec3 morphTarget5;","		attribute vec3 morphTarget6;","		attribute vec3 morphTarget7;","	#endif","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(ar).join(`
`),A=[m,Qu(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+l:"",e.envMap?"#define "+u:"",e.envMap?"#define "+f:"",p?"#define CUBEUV_TEXEL_WIDTH "+p.texelWidth:"",p?"#define CUBEUV_TEXEL_HEIGHT "+p.texelHeight:"",p?"#define CUBEUV_MAX_MIP "+p.maxMip+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.useLegacyLights?"#define LEGACY_LIGHTS":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.logarithmicDepthBuffer&&e.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==ts?"#define TONE_MAPPING":"",e.toneMapping!==ts?ye.tonemapping_pars_fragment:"",e.toneMapping!==ts?C_("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",ye.colorspace_pars_fragment,R_("linearToOutputTexel",e.outputColorSpace),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(ar).join(`
`)),a=nl(a),a=Ju(a,e),a=Ku(a,e),o=nl(o),o=Ju(o,e),o=Ku(o,e),a=ju(a),o=ju(o),e.isWebGL2&&e.isRawShaderMaterial!==!0&&(M=`#version 300 es
`,g=[v,"precision mediump sampler2DArray;","#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,A=["precision mediump sampler2DArray;","#define varying in",e.glslVersion===xu?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===xu?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+A);let N=M+g+a,V=M+A+o,O=Zu(s,s.VERTEX_SHADER,N),k=Zu(s,s.FRAGMENT_SHADER,V);s.attachShader(_,O),s.attachShader(_,k),e.index0AttributeName!==void 0?s.bindAttribLocation(_,0,e.index0AttributeName):e.morphTargets===!0&&s.bindAttribLocation(_,0,"position"),s.linkProgram(_);function J(at){if(i.debug.checkShaderErrors){let yt=s.getProgramInfoLog(_).trim(),X=s.getShaderInfoLog(O).trim(),K=s.getShaderInfoLog(k).trim(),Q=!0,it=!0;if(s.getProgramParameter(_,s.LINK_STATUS)===!1)if(Q=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,_,O,k);else{let dt=$u(s,O,"vertex"),st=$u(s,k,"fragment");console.error("THREE.WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(_,s.VALIDATE_STATUS)+`

Program Info Log: `+yt+`
`+dt+`
`+st)}else yt!==""?console.warn("THREE.WebGLProgram: Program Info Log:",yt):(X===""||K==="")&&(it=!1);it&&(at.diagnostics={runnable:Q,programLog:yt,vertexShader:{log:X,prefix:g},fragmentShader:{log:K,prefix:A}})}s.deleteShader(O),s.deleteShader(k),T=new ur(s,_),D=U_(s,_)}let T;this.getUniforms=function(){return T===void 0&&J(this),T};let D;this.getAttributes=function(){return D===void 0&&J(this),D};let $=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return $===!1&&($=s.getProgramParameter(_,E_)),$},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(_),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=w_++,this.cacheKey=t,this.usedTimes=1,this.program=_,this.vertexShader=O,this.fragmentShader=k,this}var X_=0,il=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t){let e=t.vertexShader,n=t.fragmentShader,s=this._getShaderStage(e),r=this._getShaderStage(n),a=this._getShaderCacheForMaterial(t);return a.has(s)===!1&&(a.add(s),s.usedTimes++),a.has(r)===!1&&(a.add(r),r.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderID(t){return this._getShaderStage(t.vertexShader).id}getFragmentShaderID(t){return this._getShaderStage(t.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new sl(t),e.set(t,n)),n}},sl=class{constructor(t){this.id=X_++,this.code=t,this.usedTimes=0}};function q_(i,t,e,n,s,r,a){let o=new jr,c=new il,l=[],u=s.isWebGL2,f=s.logarithmicDepthBuffer,p=s.vertexTextures,m=s.precision,v={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function S(T){return T===0?"uv":`uv${T}`}function _(T,D,$,at,yt){let X=at.fog,K=yt.geometry,Q=T.isMeshStandardMaterial?at.environment:null,it=(T.isMeshStandardMaterial?e:t).get(T.envMap||Q),dt=it&&it.mapping===Da?it.image.height:null,st=v[T.type];T.precision!==null&&(m=s.getMaxPrecision(T.precision),m!==T.precision&&console.warn("THREE.WebGLProgram.getParameters:",T.precision,"not supported, using",m,"instead."));let lt=K.morphAttributes.position||K.morphAttributes.normal||K.morphAttributes.color,ht=lt!==void 0?lt.length:0,Ft=0;K.morphAttributes.position!==void 0&&(Ft=1),K.morphAttributes.normal!==void 0&&(Ft=2),K.morphAttributes.color!==void 0&&(Ft=3);let rt,ft,Ot,zt;if(st){let xn=vi[st];rt=xn.vertexShader,ft=xn.fragmentShader}else rt=T.vertexShader,ft=T.fragmentShader,c.update(T),Ot=c.getVertexShaderID(T),zt=c.getFragmentShaderID(T);let Ht=i.getRenderTarget(),ce=yt.isInstancedMesh===!0,jt=yt.isBatchedMesh===!0,Yt=!!T.map,fe=!!T.matcap,H=!!it,Rt=!!T.aoMap,ot=!!T.lightMap,wt=!!T.bumpMap,ut=!!T.normalMap,Jt=!!T.displacementMap,Ut=!!T.emissiveMap,P=!!T.metalnessMap,E=!!T.roughnessMap,q=T.anisotropy>0,xt=T.clearcoat>0,gt=T.iridescence>0,_t=T.sheen>0,Xt=T.transmission>0,Dt=q&&!!T.anisotropyMap,Ct=xt&&!!T.clearcoatMap,se=xt&&!!T.clearcoatNormalMap,ge=xt&&!!T.clearcoatRoughnessMap,mt=gt&&!!T.iridescenceMap,Ce=gt&&!!T.iridescenceThicknessMap,we=_t&&!!T.sheenColorMap,Kt=_t&&!!T.sheenRoughnessMap,Qt=!!T.specularMap,Vt=!!T.specularColorMap,he=!!T.specularIntensityMap,Le=Xt&&!!T.transmissionMap,Ze=Xt&&!!T.thicknessMap,ne=!!T.gradientMap,At=!!T.alphaMap,G=T.alphaTest>0,Pt=!!T.alphaHash,Nt=!!T.extensions,le=!!K.attributes.uv1,te=!!K.attributes.uv2,Fe=!!K.attributes.uv3,ze=ts;return T.toneMapped&&(Ht===null||Ht.isXRRenderTarget===!0)&&(ze=i.toneMapping),{isWebGL2:u,shaderID:st,shaderType:T.type,shaderName:T.name,vertexShader:rt,fragmentShader:ft,defines:T.defines,customVertexShaderID:Ot,customFragmentShaderID:zt,isRawShaderMaterial:T.isRawShaderMaterial===!0,glslVersion:T.glslVersion,precision:m,batching:jt,instancing:ce,instancingColor:ce&&yt.instanceColor!==null,supportsVertexTextures:p,outputColorSpace:Ht===null?i.outputColorSpace:Ht.isXRRenderTarget===!0?Ht.texture.colorSpace:Fi,map:Yt,matcap:fe,envMap:H,envMapMode:H&&it.mapping,envMapCubeUVHeight:dt,aoMap:Rt,lightMap:ot,bumpMap:wt,normalMap:ut,displacementMap:p&&Jt,emissiveMap:Ut,normalMapObjectSpace:ut&&T.normalMapType===Fl,normalMapTangentSpace:ut&&T.normalMapType===Rf,metalnessMap:P,roughnessMap:E,anisotropy:q,anisotropyMap:Dt,clearcoat:xt,clearcoatMap:Ct,clearcoatNormalMap:se,clearcoatRoughnessMap:ge,iridescence:gt,iridescenceMap:mt,iridescenceThicknessMap:Ce,sheen:_t,sheenColorMap:we,sheenRoughnessMap:Kt,specularMap:Qt,specularColorMap:Vt,specularIntensityMap:he,transmission:Xt,transmissionMap:Le,thicknessMap:Ze,gradientMap:ne,opaque:T.transparent===!1&&T.blending===lr,alphaMap:At,alphaTest:G,alphaHash:Pt,combine:T.combine,mapUv:Yt&&S(T.map.channel),aoMapUv:Rt&&S(T.aoMap.channel),lightMapUv:ot&&S(T.lightMap.channel),bumpMapUv:wt&&S(T.bumpMap.channel),normalMapUv:ut&&S(T.normalMap.channel),displacementMapUv:Jt&&S(T.displacementMap.channel),emissiveMapUv:Ut&&S(T.emissiveMap.channel),metalnessMapUv:P&&S(T.metalnessMap.channel),roughnessMapUv:E&&S(T.roughnessMap.channel),anisotropyMapUv:Dt&&S(T.anisotropyMap.channel),clearcoatMapUv:Ct&&S(T.clearcoatMap.channel),clearcoatNormalMapUv:se&&S(T.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:ge&&S(T.clearcoatRoughnessMap.channel),iridescenceMapUv:mt&&S(T.iridescenceMap.channel),iridescenceThicknessMapUv:Ce&&S(T.iridescenceThicknessMap.channel),sheenColorMapUv:we&&S(T.sheenColorMap.channel),sheenRoughnessMapUv:Kt&&S(T.sheenRoughnessMap.channel),specularMapUv:Qt&&S(T.specularMap.channel),specularColorMapUv:Vt&&S(T.specularColorMap.channel),specularIntensityMapUv:he&&S(T.specularIntensityMap.channel),transmissionMapUv:Le&&S(T.transmissionMap.channel),thicknessMapUv:Ze&&S(T.thicknessMap.channel),alphaMapUv:At&&S(T.alphaMap.channel),vertexTangents:!!K.attributes.tangent&&(ut||q),vertexColors:T.vertexColors,vertexAlphas:T.vertexColors===!0&&!!K.attributes.color&&K.attributes.color.itemSize===4,vertexUv1s:le,vertexUv2s:te,vertexUv3s:Fe,pointsUvs:yt.isPoints===!0&&!!K.attributes.uv&&(Yt||At),fog:!!X,useFog:T.fog===!0,fogExp2:X&&X.isFogExp2,flatShading:T.flatShading===!0,sizeAttenuation:T.sizeAttenuation===!0,logarithmicDepthBuffer:f,skinning:yt.isSkinnedMesh===!0,morphTargets:K.morphAttributes.position!==void 0,morphNormals:K.morphAttributes.normal!==void 0,morphColors:K.morphAttributes.color!==void 0,morphTargetsCount:ht,morphTextureStride:Ft,numDirLights:D.directional.length,numPointLights:D.point.length,numSpotLights:D.spot.length,numSpotLightMaps:D.spotLightMap.length,numRectAreaLights:D.rectArea.length,numHemiLights:D.hemi.length,numDirLightShadows:D.directionalShadowMap.length,numPointLightShadows:D.pointShadowMap.length,numSpotLightShadows:D.spotShadowMap.length,numSpotLightShadowsWithMaps:D.numSpotLightShadowsWithMaps,numLightProbes:D.numLightProbes,numClippingPlanes:a.numPlanes,numClipIntersection:a.numIntersection,dithering:T.dithering,shadowMapEnabled:i.shadowMap.enabled&&$.length>0,shadowMapType:i.shadowMap.type,toneMapping:ze,useLegacyLights:i._useLegacyLights,decodeVideoTexture:Yt&&T.map.isVideoTexture===!0&&Ge.getTransfer(T.map.colorSpace)===Ye,premultipliedAlpha:T.premultipliedAlpha,doubleSided:T.side===un,flipSided:T.side===Tn,useDepthPacking:T.depthPacking>=0,depthPacking:T.depthPacking||0,index0AttributeName:T.index0AttributeName,extensionDerivatives:Nt&&T.extensions.derivatives===!0,extensionFragDepth:Nt&&T.extensions.fragDepth===!0,extensionDrawBuffers:Nt&&T.extensions.drawBuffers===!0,extensionShaderTextureLOD:Nt&&T.extensions.shaderTextureLOD===!0,extensionClipCullDistance:Nt&&T.extensions.clipCullDistance&&n.has("WEBGL_clip_cull_distance"),rendererExtensionFragDepth:u||n.has("EXT_frag_depth"),rendererExtensionDrawBuffers:u||n.has("WEBGL_draw_buffers"),rendererExtensionShaderTextureLod:u||n.has("EXT_shader_texture_lod"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:T.customProgramCacheKey()}}function g(T){let D=[];if(T.shaderID?D.push(T.shaderID):(D.push(T.customVertexShaderID),D.push(T.customFragmentShaderID)),T.defines!==void 0)for(let $ in T.defines)D.push($),D.push(T.defines[$]);return T.isRawShaderMaterial===!1&&(A(D,T),M(D,T),D.push(i.outputColorSpace)),D.push(T.customProgramCacheKey),D.join()}function A(T,D){T.push(D.precision),T.push(D.outputColorSpace),T.push(D.envMapMode),T.push(D.envMapCubeUVHeight),T.push(D.mapUv),T.push(D.alphaMapUv),T.push(D.lightMapUv),T.push(D.aoMapUv),T.push(D.bumpMapUv),T.push(D.normalMapUv),T.push(D.displacementMapUv),T.push(D.emissiveMapUv),T.push(D.metalnessMapUv),T.push(D.roughnessMapUv),T.push(D.anisotropyMapUv),T.push(D.clearcoatMapUv),T.push(D.clearcoatNormalMapUv),T.push(D.clearcoatRoughnessMapUv),T.push(D.iridescenceMapUv),T.push(D.iridescenceThicknessMapUv),T.push(D.sheenColorMapUv),T.push(D.sheenRoughnessMapUv),T.push(D.specularMapUv),T.push(D.specularColorMapUv),T.push(D.specularIntensityMapUv),T.push(D.transmissionMapUv),T.push(D.thicknessMapUv),T.push(D.combine),T.push(D.fogExp2),T.push(D.sizeAttenuation),T.push(D.morphTargetsCount),T.push(D.morphAttributeCount),T.push(D.numDirLights),T.push(D.numPointLights),T.push(D.numSpotLights),T.push(D.numSpotLightMaps),T.push(D.numHemiLights),T.push(D.numRectAreaLights),T.push(D.numDirLightShadows),T.push(D.numPointLightShadows),T.push(D.numSpotLightShadows),T.push(D.numSpotLightShadowsWithMaps),T.push(D.numLightProbes),T.push(D.shadowMapType),T.push(D.toneMapping),T.push(D.numClippingPlanes),T.push(D.numClipIntersection),T.push(D.depthPacking)}function M(T,D){o.disableAll(),D.isWebGL2&&o.enable(0),D.supportsVertexTextures&&o.enable(1),D.instancing&&o.enable(2),D.instancingColor&&o.enable(3),D.matcap&&o.enable(4),D.envMap&&o.enable(5),D.normalMapObjectSpace&&o.enable(6),D.normalMapTangentSpace&&o.enable(7),D.clearcoat&&o.enable(8),D.iridescence&&o.enable(9),D.alphaTest&&o.enable(10),D.vertexColors&&o.enable(11),D.vertexAlphas&&o.enable(12),D.vertexUv1s&&o.enable(13),D.vertexUv2s&&o.enable(14),D.vertexUv3s&&o.enable(15),D.vertexTangents&&o.enable(16),D.anisotropy&&o.enable(17),D.alphaHash&&o.enable(18),D.batching&&o.enable(19),T.push(o.mask),o.disableAll(),D.fog&&o.enable(0),D.useFog&&o.enable(1),D.flatShading&&o.enable(2),D.logarithmicDepthBuffer&&o.enable(3),D.skinning&&o.enable(4),D.morphTargets&&o.enable(5),D.morphNormals&&o.enable(6),D.morphColors&&o.enable(7),D.premultipliedAlpha&&o.enable(8),D.shadowMapEnabled&&o.enable(9),D.useLegacyLights&&o.enable(10),D.doubleSided&&o.enable(11),D.flipSided&&o.enable(12),D.useDepthPacking&&o.enable(13),D.dithering&&o.enable(14),D.transmission&&o.enable(15),D.sheen&&o.enable(16),D.opaque&&o.enable(17),D.pointsUvs&&o.enable(18),D.decodeVideoTexture&&o.enable(19),T.push(o.mask)}function N(T){let D=v[T.type],$;if(D){let at=vi[D];$=zl.clone(at.uniforms)}else $=T.uniforms;return $}function V(T,D){let $;for(let at=0,yt=l.length;at<yt;at++){let X=l[at];if(X.cacheKey===D){$=X,++$.usedTimes;break}}return $===void 0&&($=new W_(i,D,T,r),l.push($)),$}function O(T){if(--T.usedTimes===0){let D=l.indexOf(T);l[D]=l[l.length-1],l.pop(),T.destroy()}}function k(T){c.remove(T)}function J(){c.dispose()}return{getParameters:_,getProgramCacheKey:g,getUniforms:N,acquireProgram:V,releaseProgram:O,releaseShaderCache:k,programs:l,dispose:J}}function Y_(){let i=new WeakMap;function t(r){let a=i.get(r);return a===void 0&&(a={},i.set(r,a)),a}function e(r){i.delete(r)}function n(r,a,o){i.get(r)[a]=o}function s(){i=new WeakMap}return{get:t,remove:e,update:n,dispose:s}}function Z_(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.material.id!==t.material.id?i.material.id-t.material.id:i.z!==t.z?i.z-t.z:i.id-t.id}function tf(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.z!==t.z?t.z-i.z:i.id-t.id}function ef(){let i=[],t=0,e=[],n=[],s=[];function r(){t=0,e.length=0,n.length=0,s.length=0}function a(f,p,m,v,S,_){let g=i[t];return g===void 0?(g={id:f.id,object:f,geometry:p,material:m,groupOrder:v,renderOrder:f.renderOrder,z:S,group:_},i[t]=g):(g.id=f.id,g.object=f,g.geometry=p,g.material=m,g.groupOrder=v,g.renderOrder=f.renderOrder,g.z=S,g.group=_),t++,g}function o(f,p,m,v,S,_){let g=a(f,p,m,v,S,_);m.transmission>0?n.push(g):m.transparent===!0?s.push(g):e.push(g)}function c(f,p,m,v,S,_){let g=a(f,p,m,v,S,_);m.transmission>0?n.unshift(g):m.transparent===!0?s.unshift(g):e.unshift(g)}function l(f,p){e.length>1&&e.sort(f||Z_),n.length>1&&n.sort(p||tf),s.length>1&&s.sort(p||tf)}function u(){for(let f=t,p=i.length;f<p;f++){let m=i[f];if(m.id===null)break;m.id=null,m.object=null,m.geometry=null,m.material=null,m.group=null}}return{opaque:e,transmissive:n,transparent:s,init:r,push:o,unshift:c,finish:u,sort:l}}function $_(){let i=new WeakMap;function t(n,s){let r=i.get(n),a;return r===void 0?(a=new ef,i.set(n,[a])):s>=r.length?(a=new ef,r.push(a)):a=r[s],a}function e(){i=new WeakMap}return{get:t,dispose:e}}function J_(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={direction:new z,color:new pe};break;case"SpotLight":e={position:new z,direction:new z,color:new pe,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new z,color:new pe,distance:0,decay:0};break;case"HemisphereLight":e={direction:new z,skyColor:new pe,groundColor:new pe};break;case"RectAreaLight":e={color:new pe,position:new z,halfWidth:new z,halfHeight:new z};break}return i[t.id]=e,e}}}function K_(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new St};break;case"SpotLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new St};break;case"PointLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new St,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[t.id]=e,e}}}var j_=0;function Q_(i,t){return(t.castShadow?2:0)-(i.castShadow?2:0)+(t.map?1:0)-(i.map?1:0)}function tx(i,t){let e=new J_,n=K_(),s={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let u=0;u<9;u++)s.probe.push(new z);let r=new z,a=new Ne,o=new Ne;function c(u,f){let p=0,m=0,v=0;for(let at=0;at<9;at++)s.probe[at].set(0,0,0);let S=0,_=0,g=0,A=0,M=0,N=0,V=0,O=0,k=0,J=0,T=0;u.sort(Q_);let D=f===!0?Math.PI:1;for(let at=0,yt=u.length;at<yt;at++){let X=u[at],K=X.color,Q=X.intensity,it=X.distance,dt=X.shadow&&X.shadow.map?X.shadow.map.texture:null;if(X.isAmbientLight)p+=K.r*Q*D,m+=K.g*Q*D,v+=K.b*Q*D;else if(X.isLightProbe){for(let st=0;st<9;st++)s.probe[st].addScaledVector(X.sh.coefficients[st],Q);T++}else if(X.isDirectionalLight){let st=e.get(X);if(st.color.copy(X.color).multiplyScalar(X.intensity*D),X.castShadow){let lt=X.shadow,ht=n.get(X);ht.shadowBias=lt.bias,ht.shadowNormalBias=lt.normalBias,ht.shadowRadius=lt.radius,ht.shadowMapSize=lt.mapSize,s.directionalShadow[S]=ht,s.directionalShadowMap[S]=dt,s.directionalShadowMatrix[S]=X.shadow.matrix,N++}s.directional[S]=st,S++}else if(X.isSpotLight){let st=e.get(X);st.position.setFromMatrixPosition(X.matrixWorld),st.color.copy(K).multiplyScalar(Q*D),st.distance=it,st.coneCos=Math.cos(X.angle),st.penumbraCos=Math.cos(X.angle*(1-X.penumbra)),st.decay=X.decay,s.spot[g]=st;let lt=X.shadow;if(X.map&&(s.spotLightMap[k]=X.map,k++,lt.updateMatrices(X),X.castShadow&&J++),s.spotLightMatrix[g]=lt.matrix,X.castShadow){let ht=n.get(X);ht.shadowBias=lt.bias,ht.shadowNormalBias=lt.normalBias,ht.shadowRadius=lt.radius,ht.shadowMapSize=lt.mapSize,s.spotShadow[g]=ht,s.spotShadowMap[g]=dt,O++}g++}else if(X.isRectAreaLight){let st=e.get(X);st.color.copy(K).multiplyScalar(Q),st.halfWidth.set(X.width*.5,0,0),st.halfHeight.set(0,X.height*.5,0),s.rectArea[A]=st,A++}else if(X.isPointLight){let st=e.get(X);if(st.color.copy(X.color).multiplyScalar(X.intensity*D),st.distance=X.distance,st.decay=X.decay,X.castShadow){let lt=X.shadow,ht=n.get(X);ht.shadowBias=lt.bias,ht.shadowNormalBias=lt.normalBias,ht.shadowRadius=lt.radius,ht.shadowMapSize=lt.mapSize,ht.shadowCameraNear=lt.camera.near,ht.shadowCameraFar=lt.camera.far,s.pointShadow[_]=ht,s.pointShadowMap[_]=dt,s.pointShadowMatrix[_]=X.shadow.matrix,V++}s.point[_]=st,_++}else if(X.isHemisphereLight){let st=e.get(X);st.skyColor.copy(X.color).multiplyScalar(Q*D),st.groundColor.copy(X.groundColor).multiplyScalar(Q*D),s.hemi[M]=st,M++}}A>0&&(t.isWebGL2?i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Lt.LTC_FLOAT_1,s.rectAreaLTC2=Lt.LTC_FLOAT_2):(s.rectAreaLTC1=Lt.LTC_HALF_1,s.rectAreaLTC2=Lt.LTC_HALF_2):i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Lt.LTC_FLOAT_1,s.rectAreaLTC2=Lt.LTC_FLOAT_2):i.has("OES_texture_half_float_linear")===!0?(s.rectAreaLTC1=Lt.LTC_HALF_1,s.rectAreaLTC2=Lt.LTC_HALF_2):console.error("THREE.WebGLRenderer: Unable to use RectAreaLight. Missing WebGL extensions.")),s.ambient[0]=p,s.ambient[1]=m,s.ambient[2]=v;let $=s.hash;($.directionalLength!==S||$.pointLength!==_||$.spotLength!==g||$.rectAreaLength!==A||$.hemiLength!==M||$.numDirectionalShadows!==N||$.numPointShadows!==V||$.numSpotShadows!==O||$.numSpotMaps!==k||$.numLightProbes!==T)&&(s.directional.length=S,s.spot.length=g,s.rectArea.length=A,s.point.length=_,s.hemi.length=M,s.directionalShadow.length=N,s.directionalShadowMap.length=N,s.pointShadow.length=V,s.pointShadowMap.length=V,s.spotShadow.length=O,s.spotShadowMap.length=O,s.directionalShadowMatrix.length=N,s.pointShadowMatrix.length=V,s.spotLightMatrix.length=O+k-J,s.spotLightMap.length=k,s.numSpotLightShadowsWithMaps=J,s.numLightProbes=T,$.directionalLength=S,$.pointLength=_,$.spotLength=g,$.rectAreaLength=A,$.hemiLength=M,$.numDirectionalShadows=N,$.numPointShadows=V,$.numSpotShadows=O,$.numSpotMaps=k,$.numLightProbes=T,s.version=j_++)}function l(u,f){let p=0,m=0,v=0,S=0,_=0,g=f.matrixWorldInverse;for(let A=0,M=u.length;A<M;A++){let N=u[A];if(N.isDirectionalLight){let V=s.directional[p];V.direction.setFromMatrixPosition(N.matrixWorld),r.setFromMatrixPosition(N.target.matrixWorld),V.direction.sub(r),V.direction.transformDirection(g),p++}else if(N.isSpotLight){let V=s.spot[v];V.position.setFromMatrixPosition(N.matrixWorld),V.position.applyMatrix4(g),V.direction.setFromMatrixPosition(N.matrixWorld),r.setFromMatrixPosition(N.target.matrixWorld),V.direction.sub(r),V.direction.transformDirection(g),v++}else if(N.isRectAreaLight){let V=s.rectArea[S];V.position.setFromMatrixPosition(N.matrixWorld),V.position.applyMatrix4(g),o.identity(),a.copy(N.matrixWorld),a.premultiply(g),o.extractRotation(a),V.halfWidth.set(N.width*.5,0,0),V.halfHeight.set(0,N.height*.5,0),V.halfWidth.applyMatrix4(o),V.halfHeight.applyMatrix4(o),S++}else if(N.isPointLight){let V=s.point[m];V.position.setFromMatrixPosition(N.matrixWorld),V.position.applyMatrix4(g),m++}else if(N.isHemisphereLight){let V=s.hemi[_];V.direction.setFromMatrixPosition(N.matrixWorld),V.direction.transformDirection(g),_++}}}return{setup:c,setupView:l,state:s}}function nf(i,t){let e=new tx(i,t),n=[],s=[];function r(){n.length=0,s.length=0}function a(f){n.push(f)}function o(f){s.push(f)}function c(f){e.setup(n,f)}function l(f){e.setupView(n,f)}return{init:r,state:{lightsArray:n,shadowsArray:s,lights:e},setupLights:c,setupLightsView:l,pushLight:a,pushShadow:o}}function ex(i,t){let e=new WeakMap;function n(r,a=0){let o=e.get(r),c;return o===void 0?(c=new nf(i,t),e.set(r,[c])):a>=o.length?(c=new nf(i,t),o.push(c)):c=o[a],c}function s(){e=new WeakMap}return{get:n,dispose:s}}var rl=class extends yi{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Kd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},ol=class extends yi{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}},nx=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,ix=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
#include <packing>
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = unpackRGBATo2Half( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution ) );
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = unpackRGBAToDepth( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution ) );
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( squared_mean - mean * mean );
	gl_FragColor = pack2HalfToRGBA( vec2( mean, std_dev ) );
}`;function sx(i,t,e){let n=new Qr,s=new St,r=new St,a=new Ke,o=new rl({depthPacking:jd}),c=new ol,l={},u=e.maxTextureSize,f={[is]:Tn,[Tn]:is,[un]:un},p=new Mn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new St},radius:{value:4}},vertexShader:nx,fragmentShader:ix}),m=p.clone();m.defines.HORIZONTAL_PASS=1;let v=new je;v.setAttribute("position",new yn(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let S=new De(v,p),_=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=_f;let g=this.type;this.render=function(O,k,J){if(_.enabled===!1||_.autoUpdate===!1&&_.needsUpdate===!1||O.length===0)return;let T=i.getRenderTarget(),D=i.getActiveCubeFace(),$=i.getActiveMipmapLevel(),at=i.state;at.setBlending(Qi),at.buffers.color.setClear(1,1,1,1),at.buffers.depth.setTest(!0),at.setScissorTest(!1);let yt=g!==Li&&this.type===Li,X=g===Li&&this.type!==Li;for(let K=0,Q=O.length;K<Q;K++){let it=O[K],dt=it.shadow;if(dt===void 0){console.warn("THREE.WebGLShadowMap:",it,"has no shadow.");continue}if(dt.autoUpdate===!1&&dt.needsUpdate===!1)continue;s.copy(dt.mapSize);let st=dt.getFrameExtents();if(s.multiply(st),r.copy(dt.mapSize),(s.x>u||s.y>u)&&(s.x>u&&(r.x=Math.floor(u/st.x),s.x=r.x*st.x,dt.mapSize.x=r.x),s.y>u&&(r.y=Math.floor(u/st.y),s.y=r.y*st.y,dt.mapSize.y=r.y)),dt.map===null||yt===!0||X===!0){let ht=this.type!==Li?{minFilter:Ln,magFilter:Ln}:{};dt.map!==null&&dt.map.dispose(),dt.map=new Oi(s.x,s.y,ht),dt.map.texture.name=it.name+".shadowMap",dt.camera.updateProjectionMatrix()}i.setRenderTarget(dt.map),i.clear();let lt=dt.getViewportCount();for(let ht=0;ht<lt;ht++){let Ft=dt.getViewport(ht);a.set(r.x*Ft.x,r.y*Ft.y,r.x*Ft.z,r.y*Ft.w),at.viewport(a),dt.updateMatrices(it,ht),n=dt.getFrustum(),N(k,J,dt.camera,it,this.type)}dt.isPointLightShadow!==!0&&this.type===Li&&A(dt,J),dt.needsUpdate=!1}g=this.type,_.needsUpdate=!1,i.setRenderTarget(T,D,$)};function A(O,k){let J=t.update(S);p.defines.VSM_SAMPLES!==O.blurSamples&&(p.defines.VSM_SAMPLES=O.blurSamples,m.defines.VSM_SAMPLES=O.blurSamples,p.needsUpdate=!0,m.needsUpdate=!0),O.mapPass===null&&(O.mapPass=new Oi(s.x,s.y)),p.uniforms.shadow_pass.value=O.map.texture,p.uniforms.resolution.value=O.mapSize,p.uniforms.radius.value=O.radius,i.setRenderTarget(O.mapPass),i.clear(),i.renderBufferDirect(k,null,J,p,S,null),m.uniforms.shadow_pass.value=O.mapPass.texture,m.uniforms.resolution.value=O.mapSize,m.uniforms.radius.value=O.radius,i.setRenderTarget(O.map),i.clear(),i.renderBufferDirect(k,null,J,m,S,null)}function M(O,k,J,T){let D=null,$=J.isPointLight===!0?O.customDistanceMaterial:O.customDepthMaterial;if($!==void 0)D=$;else if(D=J.isPointLight===!0?c:o,i.localClippingEnabled&&k.clipShadows===!0&&Array.isArray(k.clippingPlanes)&&k.clippingPlanes.length!==0||k.displacementMap&&k.displacementScale!==0||k.alphaMap&&k.alphaTest>0||k.map&&k.alphaTest>0){let at=D.uuid,yt=k.uuid,X=l[at];X===void 0&&(X={},l[at]=X);let K=X[yt];K===void 0&&(K=D.clone(),X[yt]=K,k.addEventListener("dispose",V)),D=K}if(D.visible=k.visible,D.wireframe=k.wireframe,T===Li?D.side=k.shadowSide!==null?k.shadowSide:k.side:D.side=k.shadowSide!==null?k.shadowSide:f[k.side],D.alphaMap=k.alphaMap,D.alphaTest=k.alphaTest,D.map=k.map,D.clipShadows=k.clipShadows,D.clippingPlanes=k.clippingPlanes,D.clipIntersection=k.clipIntersection,D.displacementMap=k.displacementMap,D.displacementScale=k.displacementScale,D.displacementBias=k.displacementBias,D.wireframeLinewidth=k.wireframeLinewidth,D.linewidth=k.linewidth,J.isPointLight===!0&&D.isMeshDistanceMaterial===!0){let at=i.properties.get(D);at.light=J}return D}function N(O,k,J,T,D){if(O.visible===!1)return;if(O.layers.test(k.layers)&&(O.isMesh||O.isLine||O.isPoints)&&(O.castShadow||O.receiveShadow&&D===Li)&&(!O.frustumCulled||n.intersectsObject(O))){O.modelViewMatrix.multiplyMatrices(J.matrixWorldInverse,O.matrixWorld);let yt=t.update(O),X=O.material;if(Array.isArray(X)){let K=yt.groups;for(let Q=0,it=K.length;Q<it;Q++){let dt=K[Q],st=X[dt.materialIndex];if(st&&st.visible){let lt=M(O,st,T,D);O.onBeforeShadow(i,O,k,J,yt,lt,dt),i.renderBufferDirect(J,null,yt,lt,O,dt),O.onAfterShadow(i,O,k,J,yt,lt,dt)}}}else if(X.visible){let K=M(O,X,T,D);O.onBeforeShadow(i,O,k,J,yt,K,null),i.renderBufferDirect(J,null,yt,K,O,null),O.onAfterShadow(i,O,k,J,yt,K,null)}}let at=O.children;for(let yt=0,X=at.length;yt<X;yt++)N(at[yt],k,J,T,D)}function V(O){O.target.removeEventListener("dispose",V);for(let J in l){let T=l[J],D=O.target.uuid;D in T&&(T[D].dispose(),delete T[D])}}}function rx(i,t,e){let n=e.isWebGL2;function s(){let G=!1,Pt=new Ke,Nt=null,le=new Ke(0,0,0,0);return{setMask:function(te){Nt!==te&&!G&&(i.colorMask(te,te,te,te),Nt=te)},setLocked:function(te){G=te},setClear:function(te,Fe,ze,cn,xn){xn===!0&&(te*=cn,Fe*=cn,ze*=cn),Pt.set(te,Fe,ze,cn),le.equals(Pt)===!1&&(i.clearColor(te,Fe,ze,cn),le.copy(Pt))},reset:function(){G=!1,Nt=null,le.set(-1,0,0,0)}}}function r(){let G=!1,Pt=null,Nt=null,le=null;return{setTest:function(te){te?jt(i.DEPTH_TEST):Yt(i.DEPTH_TEST)},setMask:function(te){Pt!==te&&!G&&(i.depthMask(te),Pt=te)},setFunc:function(te){if(Nt!==te){switch(te){case Rd:i.depthFunc(i.NEVER);break;case Cd:i.depthFunc(i.ALWAYS);break;case Pd:i.depthFunc(i.LESS);break;case na:i.depthFunc(i.LEQUAL);break;case Id:i.depthFunc(i.EQUAL);break;case Ld:i.depthFunc(i.GEQUAL);break;case Ud:i.depthFunc(i.GREATER);break;case Dd:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}Nt=te}},setLocked:function(te){G=te},setClear:function(te){le!==te&&(i.clearDepth(te),le=te)},reset:function(){G=!1,Pt=null,Nt=null,le=null}}}function a(){let G=!1,Pt=null,Nt=null,le=null,te=null,Fe=null,ze=null,cn=null,xn=null;return{setTest:function(Pe){G||(Pe?jt(i.STENCIL_TEST):Yt(i.STENCIL_TEST))},setMask:function(Pe){Pt!==Pe&&!G&&(i.stencilMask(Pe),Pt=Pe)},setFunc:function(Pe,pn,Gn){(Nt!==Pe||le!==pn||te!==Gn)&&(i.stencilFunc(Pe,pn,Gn),Nt=Pe,le=pn,te=Gn)},setOp:function(Pe,pn,Gn){(Fe!==Pe||ze!==pn||cn!==Gn)&&(i.stencilOp(Pe,pn,Gn),Fe=Pe,ze=pn,cn=Gn)},setLocked:function(Pe){G=Pe},setClear:function(Pe){xn!==Pe&&(i.clearStencil(Pe),xn=Pe)},reset:function(){G=!1,Pt=null,Nt=null,le=null,te=null,Fe=null,ze=null,cn=null,xn=null}}}let o=new s,c=new r,l=new a,u=new WeakMap,f=new WeakMap,p={},m={},v=new WeakMap,S=[],_=null,g=!1,A=null,M=null,N=null,V=null,O=null,k=null,J=null,T=new pe(0,0,0),D=0,$=!1,at=null,yt=null,X=null,K=null,Q=null,it=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),dt=!1,st=0,lt=i.getParameter(i.VERSION);lt.indexOf("WebGL")!==-1?(st=parseFloat(/^WebGL (\d)/.exec(lt)[1]),dt=st>=1):lt.indexOf("OpenGL ES")!==-1&&(st=parseFloat(/^OpenGL ES (\d)/.exec(lt)[1]),dt=st>=2);let ht=null,Ft={},rt=i.getParameter(i.SCISSOR_BOX),ft=i.getParameter(i.VIEWPORT),Ot=new Ke().fromArray(rt),zt=new Ke().fromArray(ft);function Ht(G,Pt,Nt,le){let te=new Uint8Array(4),Fe=i.createTexture();i.bindTexture(G,Fe),i.texParameteri(G,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(G,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let ze=0;ze<Nt;ze++)n&&(G===i.TEXTURE_3D||G===i.TEXTURE_2D_ARRAY)?i.texImage3D(Pt,0,i.RGBA,1,1,le,0,i.RGBA,i.UNSIGNED_BYTE,te):i.texImage2D(Pt+ze,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,te);return Fe}let ce={};ce[i.TEXTURE_2D]=Ht(i.TEXTURE_2D,i.TEXTURE_2D,1),ce[i.TEXTURE_CUBE_MAP]=Ht(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),n&&(ce[i.TEXTURE_2D_ARRAY]=Ht(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),ce[i.TEXTURE_3D]=Ht(i.TEXTURE_3D,i.TEXTURE_3D,1,1)),o.setClear(0,0,0,1),c.setClear(1),l.setClear(0),jt(i.DEPTH_TEST),c.setFunc(na),Ut(!1),P(Fh),jt(i.CULL_FACE),ut(Qi);function jt(G){p[G]!==!0&&(i.enable(G),p[G]=!0)}function Yt(G){p[G]!==!1&&(i.disable(G),p[G]=!1)}function fe(G,Pt){return m[G]!==Pt?(i.bindFramebuffer(G,Pt),m[G]=Pt,n&&(G===i.DRAW_FRAMEBUFFER&&(m[i.FRAMEBUFFER]=Pt),G===i.FRAMEBUFFER&&(m[i.DRAW_FRAMEBUFFER]=Pt)),!0):!1}function H(G,Pt){let Nt=S,le=!1;if(G)if(Nt=v.get(Pt),Nt===void 0&&(Nt=[],v.set(Pt,Nt)),G.isWebGLMultipleRenderTargets){let te=G.texture;if(Nt.length!==te.length||Nt[0]!==i.COLOR_ATTACHMENT0){for(let Fe=0,ze=te.length;Fe<ze;Fe++)Nt[Fe]=i.COLOR_ATTACHMENT0+Fe;Nt.length=te.length,le=!0}}else Nt[0]!==i.COLOR_ATTACHMENT0&&(Nt[0]=i.COLOR_ATTACHMENT0,le=!0);else Nt[0]!==i.BACK&&(Nt[0]=i.BACK,le=!0);le&&(e.isWebGL2?i.drawBuffers(Nt):t.get("WEBGL_draw_buffers").drawBuffersWEBGL(Nt))}function Rt(G){return _!==G?(i.useProgram(G),_=G,!0):!1}let ot={[ys]:i.FUNC_ADD,[dd]:i.FUNC_SUBTRACT,[pd]:i.FUNC_REVERSE_SUBTRACT};if(n)ot[zh]=i.MIN,ot[kh]=i.MAX;else{let G=t.get("EXT_blend_minmax");G!==null&&(ot[zh]=G.MIN_EXT,ot[kh]=G.MAX_EXT)}let wt={[md]:i.ZERO,[gd]:i.ONE,[_d]:i.SRC_COLOR,[Gc]:i.SRC_ALPHA,[bd]:i.SRC_ALPHA_SATURATE,[Md]:i.DST_COLOR,[vd]:i.DST_ALPHA,[xd]:i.ONE_MINUS_SRC_COLOR,[Vc]:i.ONE_MINUS_SRC_ALPHA,[Sd]:i.ONE_MINUS_DST_COLOR,[yd]:i.ONE_MINUS_DST_ALPHA,[Ed]:i.CONSTANT_COLOR,[wd]:i.ONE_MINUS_CONSTANT_COLOR,[Td]:i.CONSTANT_ALPHA,[Ad]:i.ONE_MINUS_CONSTANT_ALPHA};function ut(G,Pt,Nt,le,te,Fe,ze,cn,xn,Pe){if(G===Qi){g===!0&&(Yt(i.BLEND),g=!1);return}if(g===!1&&(jt(i.BLEND),g=!0),G!==fd){if(G!==A||Pe!==$){if((M!==ys||O!==ys)&&(i.blendEquation(i.FUNC_ADD),M=ys,O=ys),Pe)switch(G){case lr:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case fr:i.blendFunc(i.ONE,i.ONE);break;case Oh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Bh:i.blendFuncSeparate(i.ZERO,i.SRC_COLOR,i.ZERO,i.SRC_ALPHA);break;default:console.error("THREE.WebGLState: Invalid blending: ",G);break}else switch(G){case lr:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case fr:i.blendFunc(i.SRC_ALPHA,i.ONE);break;case Oh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Bh:i.blendFunc(i.ZERO,i.SRC_COLOR);break;default:console.error("THREE.WebGLState: Invalid blending: ",G);break}N=null,V=null,k=null,J=null,T.set(0,0,0),D=0,A=G,$=Pe}return}te=te||Pt,Fe=Fe||Nt,ze=ze||le,(Pt!==M||te!==O)&&(i.blendEquationSeparate(ot[Pt],ot[te]),M=Pt,O=te),(Nt!==N||le!==V||Fe!==k||ze!==J)&&(i.blendFuncSeparate(wt[Nt],wt[le],wt[Fe],wt[ze]),N=Nt,V=le,k=Fe,J=ze),(cn.equals(T)===!1||xn!==D)&&(i.blendColor(cn.r,cn.g,cn.b,xn),T.copy(cn),D=xn),A=G,$=!1}function Jt(G,Pt){G.side===un?Yt(i.CULL_FACE):jt(i.CULL_FACE);let Nt=G.side===Tn;Pt&&(Nt=!Nt),Ut(Nt),G.blending===lr&&G.transparent===!1?ut(Qi):ut(G.blending,G.blendEquation,G.blendSrc,G.blendDst,G.blendEquationAlpha,G.blendSrcAlpha,G.blendDstAlpha,G.blendColor,G.blendAlpha,G.premultipliedAlpha),c.setFunc(G.depthFunc),c.setTest(G.depthTest),c.setMask(G.depthWrite),o.setMask(G.colorWrite);let le=G.stencilWrite;l.setTest(le),le&&(l.setMask(G.stencilWriteMask),l.setFunc(G.stencilFunc,G.stencilRef,G.stencilFuncMask),l.setOp(G.stencilFail,G.stencilZFail,G.stencilZPass)),q(G.polygonOffset,G.polygonOffsetFactor,G.polygonOffsetUnits),G.alphaToCoverage===!0?jt(i.SAMPLE_ALPHA_TO_COVERAGE):Yt(i.SAMPLE_ALPHA_TO_COVERAGE)}function Ut(G){at!==G&&(G?i.frontFace(i.CW):i.frontFace(i.CCW),at=G)}function P(G){G!==hd?(jt(i.CULL_FACE),G!==yt&&(G===Fh?i.cullFace(i.BACK):G===ud?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Yt(i.CULL_FACE),yt=G}function E(G){G!==X&&(dt&&i.lineWidth(G),X=G)}function q(G,Pt,Nt){G?(jt(i.POLYGON_OFFSET_FILL),(K!==Pt||Q!==Nt)&&(i.polygonOffset(Pt,Nt),K=Pt,Q=Nt)):Yt(i.POLYGON_OFFSET_FILL)}function xt(G){G?jt(i.SCISSOR_TEST):Yt(i.SCISSOR_TEST)}function gt(G){G===void 0&&(G=i.TEXTURE0+it-1),ht!==G&&(i.activeTexture(G),ht=G)}function _t(G,Pt,Nt){Nt===void 0&&(ht===null?Nt=i.TEXTURE0+it-1:Nt=ht);let le=Ft[Nt];le===void 0&&(le={type:void 0,texture:void 0},Ft[Nt]=le),(le.type!==G||le.texture!==Pt)&&(ht!==Nt&&(i.activeTexture(Nt),ht=Nt),i.bindTexture(G,Pt||ce[G]),le.type=G,le.texture=Pt)}function Xt(){let G=Ft[ht];G!==void 0&&G.type!==void 0&&(i.bindTexture(G.type,null),G.type=void 0,G.texture=void 0)}function Dt(){try{i.compressedTexImage2D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function Ct(){try{i.compressedTexImage3D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function se(){try{i.texSubImage2D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function ge(){try{i.texSubImage3D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function mt(){try{i.compressedTexSubImage2D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function Ce(){try{i.compressedTexSubImage3D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function we(){try{i.texStorage2D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function Kt(){try{i.texStorage3D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function Qt(){try{i.texImage2D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function Vt(){try{i.texImage3D.apply(i,arguments)}catch(G){console.error("THREE.WebGLState:",G)}}function he(G){Ot.equals(G)===!1&&(i.scissor(G.x,G.y,G.z,G.w),Ot.copy(G))}function Le(G){zt.equals(G)===!1&&(i.viewport(G.x,G.y,G.z,G.w),zt.copy(G))}function Ze(G,Pt){let Nt=f.get(Pt);Nt===void 0&&(Nt=new WeakMap,f.set(Pt,Nt));let le=Nt.get(G);le===void 0&&(le=i.getUniformBlockIndex(Pt,G.name),Nt.set(G,le))}function ne(G,Pt){let le=f.get(Pt).get(G);u.get(Pt)!==le&&(i.uniformBlockBinding(Pt,le,G.__bindingPointIndex),u.set(Pt,le))}function At(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),n===!0&&(i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null)),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),p={},ht=null,Ft={},m={},v=new WeakMap,S=[],_=null,g=!1,A=null,M=null,N=null,V=null,O=null,k=null,J=null,T=new pe(0,0,0),D=0,$=!1,at=null,yt=null,X=null,K=null,Q=null,Ot.set(0,0,i.canvas.width,i.canvas.height),zt.set(0,0,i.canvas.width,i.canvas.height),o.reset(),c.reset(),l.reset()}return{buffers:{color:o,depth:c,stencil:l},enable:jt,disable:Yt,bindFramebuffer:fe,drawBuffers:H,useProgram:Rt,setBlending:ut,setMaterial:Jt,setFlipSided:Ut,setCullFace:P,setLineWidth:E,setPolygonOffset:q,setScissorTest:xt,activeTexture:gt,bindTexture:_t,unbindTexture:Xt,compressedTexImage2D:Dt,compressedTexImage3D:Ct,texImage2D:Qt,texImage3D:Vt,updateUBOMapping:Ze,uniformBlockBinding:ne,texStorage2D:we,texStorage3D:Kt,texSubImage2D:se,texSubImage3D:ge,compressedTexSubImage2D:mt,compressedTexSubImage3D:Ce,scissor:he,viewport:Le,reset:At}}function ox(i,t,e,n,s,r,a){let o=s.isWebGL2,c=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),u=new WeakMap,f,p=new WeakMap,m=!1;try{m=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function v(P,E){return m?new OffscreenCanvas(P,E):Jr("canvas")}function S(P,E,q,xt){let gt=1;if((P.width>xt||P.height>xt)&&(gt=xt/Math.max(P.width,P.height)),gt<1||E===!0)if(typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&P instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&P instanceof ImageBitmap){let _t=E?la:Math.floor,Xt=_t(gt*P.width),Dt=_t(gt*P.height);f===void 0&&(f=v(Xt,Dt));let Ct=q?v(Xt,Dt):f;return Ct.width=Xt,Ct.height=Dt,Ct.getContext("2d").drawImage(P,0,0,Xt,Dt),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+P.width+"x"+P.height+") to ("+Xt+"x"+Dt+")."),Ct}else return"data"in P&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+P.width+"x"+P.height+")."),P;return P}function _(P){return Zc(P.width)&&Zc(P.height)}function g(P){return o?!1:P.wrapS!==Un||P.wrapT!==Un||P.minFilter!==Ln&&P.minFilter!==Jn}function A(P,E){return P.generateMipmaps&&E&&P.minFilter!==Ln&&P.minFilter!==Jn}function M(P){i.generateMipmap(P)}function N(P,E,q,xt,gt=!1){if(o===!1)return E;if(P!==null){if(i[P]!==void 0)return i[P];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+P+"'")}let _t=E;if(E===i.RED&&(q===i.FLOAT&&(_t=i.R32F),q===i.HALF_FLOAT&&(_t=i.R16F),q===i.UNSIGNED_BYTE&&(_t=i.R8)),E===i.RED_INTEGER&&(q===i.UNSIGNED_BYTE&&(_t=i.R8UI),q===i.UNSIGNED_SHORT&&(_t=i.R16UI),q===i.UNSIGNED_INT&&(_t=i.R32UI),q===i.BYTE&&(_t=i.R8I),q===i.SHORT&&(_t=i.R16I),q===i.INT&&(_t=i.R32I)),E===i.RG&&(q===i.FLOAT&&(_t=i.RG32F),q===i.HALF_FLOAT&&(_t=i.RG16F),q===i.UNSIGNED_BYTE&&(_t=i.RG8)),E===i.RGBA){let Xt=gt?ra:Ge.getTransfer(xt);q===i.FLOAT&&(_t=i.RGBA32F),q===i.HALF_FLOAT&&(_t=i.RGBA16F),q===i.UNSIGNED_BYTE&&(_t=Xt===Ye?i.SRGB8_ALPHA8:i.RGBA8),q===i.UNSIGNED_SHORT_4_4_4_4&&(_t=i.RGBA4),q===i.UNSIGNED_SHORT_5_5_5_1&&(_t=i.RGB5_A1)}return(_t===i.R16F||_t===i.R32F||_t===i.RG16F||_t===i.RG32F||_t===i.RGBA16F||_t===i.RGBA32F)&&t.get("EXT_color_buffer_float"),_t}function V(P,E,q){return A(P,q)===!0||P.isFramebufferTexture&&P.minFilter!==Ln&&P.minFilter!==Jn?Math.log2(Math.max(E.width,E.height))+1:P.mipmaps!==void 0&&P.mipmaps.length>0?P.mipmaps.length:P.isCompressedTexture&&Array.isArray(P.image)?E.mipmaps.length:1}function O(P){return P===Ln||P===Hh||P===cc?i.NEAREST:i.LINEAR}function k(P){let E=P.target;E.removeEventListener("dispose",k),T(E),E.isVideoTexture&&u.delete(E)}function J(P){let E=P.target;E.removeEventListener("dispose",J),$(E)}function T(P){let E=n.get(P);if(E.__webglInit===void 0)return;let q=P.source,xt=p.get(q);if(xt){let gt=xt[E.__cacheKey];gt.usedTimes--,gt.usedTimes===0&&D(P),Object.keys(xt).length===0&&p.delete(q)}n.remove(P)}function D(P){let E=n.get(P);i.deleteTexture(E.__webglTexture);let q=P.source,xt=p.get(q);delete xt[E.__cacheKey],a.memory.textures--}function $(P){let E=P.texture,q=n.get(P),xt=n.get(E);if(xt.__webglTexture!==void 0&&(i.deleteTexture(xt.__webglTexture),a.memory.textures--),P.depthTexture&&P.depthTexture.dispose(),P.isWebGLCubeRenderTarget)for(let gt=0;gt<6;gt++){if(Array.isArray(q.__webglFramebuffer[gt]))for(let _t=0;_t<q.__webglFramebuffer[gt].length;_t++)i.deleteFramebuffer(q.__webglFramebuffer[gt][_t]);else i.deleteFramebuffer(q.__webglFramebuffer[gt]);q.__webglDepthbuffer&&i.deleteRenderbuffer(q.__webglDepthbuffer[gt])}else{if(Array.isArray(q.__webglFramebuffer))for(let gt=0;gt<q.__webglFramebuffer.length;gt++)i.deleteFramebuffer(q.__webglFramebuffer[gt]);else i.deleteFramebuffer(q.__webglFramebuffer);if(q.__webglDepthbuffer&&i.deleteRenderbuffer(q.__webglDepthbuffer),q.__webglMultisampledFramebuffer&&i.deleteFramebuffer(q.__webglMultisampledFramebuffer),q.__webglColorRenderbuffer)for(let gt=0;gt<q.__webglColorRenderbuffer.length;gt++)q.__webglColorRenderbuffer[gt]&&i.deleteRenderbuffer(q.__webglColorRenderbuffer[gt]);q.__webglDepthRenderbuffer&&i.deleteRenderbuffer(q.__webglDepthRenderbuffer)}if(P.isWebGLMultipleRenderTargets)for(let gt=0,_t=E.length;gt<_t;gt++){let Xt=n.get(E[gt]);Xt.__webglTexture&&(i.deleteTexture(Xt.__webglTexture),a.memory.textures--),n.remove(E[gt])}n.remove(E),n.remove(P)}let at=0;function yt(){at=0}function X(){let P=at;return P>=s.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+P+" texture units while this GPU supports only "+s.maxTextures),at+=1,P}function K(P){let E=[];return E.push(P.wrapS),E.push(P.wrapT),E.push(P.wrapR||0),E.push(P.magFilter),E.push(P.minFilter),E.push(P.anisotropy),E.push(P.internalFormat),E.push(P.format),E.push(P.type),E.push(P.generateMipmaps),E.push(P.premultiplyAlpha),E.push(P.flipY),E.push(P.unpackAlignment),E.push(P.colorSpace),E.join()}function Q(P,E){let q=n.get(P);if(P.isVideoTexture&&Jt(P),P.isRenderTargetTexture===!1&&P.version>0&&q.__version!==P.version){let xt=P.image;if(xt===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(xt.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{Ot(q,P,E);return}}e.bindTexture(i.TEXTURE_2D,q.__webglTexture,i.TEXTURE0+E)}function it(P,E){let q=n.get(P);if(P.version>0&&q.__version!==P.version){Ot(q,P,E);return}e.bindTexture(i.TEXTURE_2D_ARRAY,q.__webglTexture,i.TEXTURE0+E)}function dt(P,E){let q=n.get(P);if(P.version>0&&q.__version!==P.version){Ot(q,P,E);return}e.bindTexture(i.TEXTURE_3D,q.__webglTexture,i.TEXTURE0+E)}function st(P,E){let q=n.get(P);if(P.version>0&&q.__version!==P.version){zt(q,P,E);return}e.bindTexture(i.TEXTURE_CUBE_MAP,q.__webglTexture,i.TEXTURE0+E)}let lt={[ws]:i.REPEAT,[Un]:i.CLAMP_TO_EDGE,[qc]:i.MIRRORED_REPEAT},ht={[Ln]:i.NEAREST,[Hh]:i.NEAREST_MIPMAP_NEAREST,[cc]:i.NEAREST_MIPMAP_LINEAR,[Jn]:i.LINEAR,[Gd]:i.LINEAR_MIPMAP_NEAREST,[Yr]:i.LINEAR_MIPMAP_LINEAR},Ft={[Qd]:i.NEVER,[rp]:i.ALWAYS,[tp]:i.LESS,[Cf]:i.LEQUAL,[ep]:i.EQUAL,[sp]:i.GEQUAL,[np]:i.GREATER,[ip]:i.NOTEQUAL};function rt(P,E,q){if(q?(i.texParameteri(P,i.TEXTURE_WRAP_S,lt[E.wrapS]),i.texParameteri(P,i.TEXTURE_WRAP_T,lt[E.wrapT]),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,lt[E.wrapR]),i.texParameteri(P,i.TEXTURE_MAG_FILTER,ht[E.magFilter]),i.texParameteri(P,i.TEXTURE_MIN_FILTER,ht[E.minFilter])):(i.texParameteri(P,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(P,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,i.CLAMP_TO_EDGE),(E.wrapS!==Un||E.wrapT!==Un)&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.wrapS and Texture.wrapT should be set to THREE.ClampToEdgeWrapping."),i.texParameteri(P,i.TEXTURE_MAG_FILTER,O(E.magFilter)),i.texParameteri(P,i.TEXTURE_MIN_FILTER,O(E.minFilter)),E.minFilter!==Ln&&E.minFilter!==Jn&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.minFilter should be set to THREE.NearestFilter or THREE.LinearFilter.")),E.compareFunction&&(i.texParameteri(P,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(P,i.TEXTURE_COMPARE_FUNC,Ft[E.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){let xt=t.get("EXT_texture_filter_anisotropic");if(E.magFilter===Ln||E.minFilter!==cc&&E.minFilter!==Yr||E.type===ji&&t.has("OES_texture_float_linear")===!1||o===!1&&E.type===Zr&&t.has("OES_texture_half_float_linear")===!1)return;(E.anisotropy>1||n.get(E).__currentAnisotropy)&&(i.texParameterf(P,xt.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(E.anisotropy,s.getMaxAnisotropy())),n.get(E).__currentAnisotropy=E.anisotropy)}}function ft(P,E){let q=!1;P.__webglInit===void 0&&(P.__webglInit=!0,E.addEventListener("dispose",k));let xt=E.source,gt=p.get(xt);gt===void 0&&(gt={},p.set(xt,gt));let _t=K(E);if(_t!==P.__cacheKey){gt[_t]===void 0&&(gt[_t]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,q=!0),gt[_t].usedTimes++;let Xt=gt[P.__cacheKey];Xt!==void 0&&(gt[P.__cacheKey].usedTimes--,Xt.usedTimes===0&&D(E)),P.__cacheKey=_t,P.__webglTexture=gt[_t].texture}return q}function Ot(P,E,q){let xt=i.TEXTURE_2D;(E.isDataArrayTexture||E.isCompressedArrayTexture)&&(xt=i.TEXTURE_2D_ARRAY),E.isData3DTexture&&(xt=i.TEXTURE_3D);let gt=ft(P,E),_t=E.source;e.bindTexture(xt,P.__webglTexture,i.TEXTURE0+q);let Xt=n.get(_t);if(_t.version!==Xt.__version||gt===!0){e.activeTexture(i.TEXTURE0+q);let Dt=Ge.getPrimaries(Ge.workingColorSpace),Ct=E.colorSpace===Kn?null:Ge.getPrimaries(E.colorSpace),se=E.colorSpace===Kn||Dt===Ct?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,se);let ge=g(E)&&_(E.image)===!1,mt=S(E.image,ge,!1,s.maxTextureSize);mt=Ut(E,mt);let Ce=_(mt)||o,we=r.convert(E.format,E.colorSpace),Kt=r.convert(E.type),Qt=N(E.internalFormat,we,Kt,E.colorSpace,E.isVideoTexture);rt(xt,E,Ce);let Vt,he=E.mipmaps,Le=o&&E.isVideoTexture!==!0&&Qt!==Tf,Ze=Xt.__version===void 0||gt===!0,ne=V(E,mt,Ce);if(E.isDepthTexture)Qt=i.DEPTH_COMPONENT,o?E.type===ji?Qt=i.DEPTH_COMPONENT32F:E.type===Ki?Qt=i.DEPTH_COMPONENT24:E.type===Ss?Qt=i.DEPTH24_STENCIL8:Qt=i.DEPTH_COMPONENT16:E.type===ji&&console.error("WebGLRenderer: Floating point depth texture requires WebGL2."),E.format===bs&&Qt===i.DEPTH_COMPONENT&&E.type!==Nl&&E.type!==Ki&&(console.warn("THREE.WebGLRenderer: Use UnsignedShortType or UnsignedIntType for DepthFormat DepthTexture."),E.type=Ki,Kt=r.convert(E.type)),E.format===mr&&Qt===i.DEPTH_COMPONENT&&(Qt=i.DEPTH_STENCIL,E.type!==Ss&&(console.warn("THREE.WebGLRenderer: Use UnsignedInt248Type for DepthStencilFormat DepthTexture."),E.type=Ss,Kt=r.convert(E.type))),Ze&&(Le?e.texStorage2D(i.TEXTURE_2D,1,Qt,mt.width,mt.height):e.texImage2D(i.TEXTURE_2D,0,Qt,mt.width,mt.height,0,we,Kt,null));else if(E.isDataTexture)if(he.length>0&&Ce){Le&&Ze&&e.texStorage2D(i.TEXTURE_2D,ne,Qt,he[0].width,he[0].height);for(let At=0,G=he.length;At<G;At++)Vt=he[At],Le?e.texSubImage2D(i.TEXTURE_2D,At,0,0,Vt.width,Vt.height,we,Kt,Vt.data):e.texImage2D(i.TEXTURE_2D,At,Qt,Vt.width,Vt.height,0,we,Kt,Vt.data);E.generateMipmaps=!1}else Le?(Ze&&e.texStorage2D(i.TEXTURE_2D,ne,Qt,mt.width,mt.height),e.texSubImage2D(i.TEXTURE_2D,0,0,0,mt.width,mt.height,we,Kt,mt.data)):e.texImage2D(i.TEXTURE_2D,0,Qt,mt.width,mt.height,0,we,Kt,mt.data);else if(E.isCompressedTexture)if(E.isCompressedArrayTexture){Le&&Ze&&e.texStorage3D(i.TEXTURE_2D_ARRAY,ne,Qt,he[0].width,he[0].height,mt.depth);for(let At=0,G=he.length;At<G;At++)Vt=he[At],E.format!==li?we!==null?Le?e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,At,0,0,0,Vt.width,Vt.height,mt.depth,we,Vt.data,0,0):e.compressedTexImage3D(i.TEXTURE_2D_ARRAY,At,Qt,Vt.width,Vt.height,mt.depth,0,Vt.data,0,0):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Le?e.texSubImage3D(i.TEXTURE_2D_ARRAY,At,0,0,0,Vt.width,Vt.height,mt.depth,we,Kt,Vt.data):e.texImage3D(i.TEXTURE_2D_ARRAY,At,Qt,Vt.width,Vt.height,mt.depth,0,we,Kt,Vt.data)}else{Le&&Ze&&e.texStorage2D(i.TEXTURE_2D,ne,Qt,he[0].width,he[0].height);for(let At=0,G=he.length;At<G;At++)Vt=he[At],E.format!==li?we!==null?Le?e.compressedTexSubImage2D(i.TEXTURE_2D,At,0,0,Vt.width,Vt.height,we,Vt.data):e.compressedTexImage2D(i.TEXTURE_2D,At,Qt,Vt.width,Vt.height,0,Vt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Le?e.texSubImage2D(i.TEXTURE_2D,At,0,0,Vt.width,Vt.height,we,Kt,Vt.data):e.texImage2D(i.TEXTURE_2D,At,Qt,Vt.width,Vt.height,0,we,Kt,Vt.data)}else if(E.isDataArrayTexture)Le?(Ze&&e.texStorage3D(i.TEXTURE_2D_ARRAY,ne,Qt,mt.width,mt.height,mt.depth),e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,mt.width,mt.height,mt.depth,we,Kt,mt.data)):e.texImage3D(i.TEXTURE_2D_ARRAY,0,Qt,mt.width,mt.height,mt.depth,0,we,Kt,mt.data);else if(E.isData3DTexture)Le?(Ze&&e.texStorage3D(i.TEXTURE_3D,ne,Qt,mt.width,mt.height,mt.depth),e.texSubImage3D(i.TEXTURE_3D,0,0,0,0,mt.width,mt.height,mt.depth,we,Kt,mt.data)):e.texImage3D(i.TEXTURE_3D,0,Qt,mt.width,mt.height,mt.depth,0,we,Kt,mt.data);else if(E.isFramebufferTexture){if(Ze)if(Le)e.texStorage2D(i.TEXTURE_2D,ne,Qt,mt.width,mt.height);else{let At=mt.width,G=mt.height;for(let Pt=0;Pt<ne;Pt++)e.texImage2D(i.TEXTURE_2D,Pt,Qt,At,G,0,we,Kt,null),At>>=1,G>>=1}}else if(he.length>0&&Ce){Le&&Ze&&e.texStorage2D(i.TEXTURE_2D,ne,Qt,he[0].width,he[0].height);for(let At=0,G=he.length;At<G;At++)Vt=he[At],Le?e.texSubImage2D(i.TEXTURE_2D,At,0,0,we,Kt,Vt):e.texImage2D(i.TEXTURE_2D,At,Qt,we,Kt,Vt);E.generateMipmaps=!1}else Le?(Ze&&e.texStorage2D(i.TEXTURE_2D,ne,Qt,mt.width,mt.height),e.texSubImage2D(i.TEXTURE_2D,0,0,0,we,Kt,mt)):e.texImage2D(i.TEXTURE_2D,0,Qt,we,Kt,mt);A(E,Ce)&&M(xt),Xt.__version=_t.version,E.onUpdate&&E.onUpdate(E)}P.__version=E.version}function zt(P,E,q){if(E.image.length!==6)return;let xt=ft(P,E),gt=E.source;e.bindTexture(i.TEXTURE_CUBE_MAP,P.__webglTexture,i.TEXTURE0+q);let _t=n.get(gt);if(gt.version!==_t.__version||xt===!0){e.activeTexture(i.TEXTURE0+q);let Xt=Ge.getPrimaries(Ge.workingColorSpace),Dt=E.colorSpace===Kn?null:Ge.getPrimaries(E.colorSpace),Ct=E.colorSpace===Kn||Xt===Dt?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Ct);let se=E.isCompressedTexture||E.image[0].isCompressedTexture,ge=E.image[0]&&E.image[0].isDataTexture,mt=[];for(let At=0;At<6;At++)!se&&!ge?mt[At]=S(E.image[At],!1,!0,s.maxCubemapSize):mt[At]=ge?E.image[At].image:E.image[At],mt[At]=Ut(E,mt[At]);let Ce=mt[0],we=_(Ce)||o,Kt=r.convert(E.format,E.colorSpace),Qt=r.convert(E.type),Vt=N(E.internalFormat,Kt,Qt,E.colorSpace),he=o&&E.isVideoTexture!==!0,Le=_t.__version===void 0||xt===!0,Ze=V(E,Ce,we);rt(i.TEXTURE_CUBE_MAP,E,we);let ne;if(se){he&&Le&&e.texStorage2D(i.TEXTURE_CUBE_MAP,Ze,Vt,Ce.width,Ce.height);for(let At=0;At<6;At++){ne=mt[At].mipmaps;for(let G=0;G<ne.length;G++){let Pt=ne[G];E.format!==li?Kt!==null?he?e.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G,0,0,Pt.width,Pt.height,Kt,Pt.data):e.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G,Vt,Pt.width,Pt.height,0,Pt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):he?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G,0,0,Pt.width,Pt.height,Kt,Qt,Pt.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G,Vt,Pt.width,Pt.height,0,Kt,Qt,Pt.data)}}}else{ne=E.mipmaps,he&&Le&&(ne.length>0&&Ze++,e.texStorage2D(i.TEXTURE_CUBE_MAP,Ze,Vt,mt[0].width,mt[0].height));for(let At=0;At<6;At++)if(ge){he?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,0,0,0,mt[At].width,mt[At].height,Kt,Qt,mt[At].data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,0,Vt,mt[At].width,mt[At].height,0,Kt,Qt,mt[At].data);for(let G=0;G<ne.length;G++){let Nt=ne[G].image[At].image;he?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G+1,0,0,Nt.width,Nt.height,Kt,Qt,Nt.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G+1,Vt,Nt.width,Nt.height,0,Kt,Qt,Nt.data)}}else{he?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,0,0,0,Kt,Qt,mt[At]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,0,Vt,Kt,Qt,mt[At]);for(let G=0;G<ne.length;G++){let Pt=ne[G];he?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G+1,0,0,Kt,Qt,Pt.image[At]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+At,G+1,Vt,Kt,Qt,Pt.image[At])}}}A(E,we)&&M(i.TEXTURE_CUBE_MAP),_t.__version=gt.version,E.onUpdate&&E.onUpdate(E)}P.__version=E.version}function Ht(P,E,q,xt,gt,_t){let Xt=r.convert(q.format,q.colorSpace),Dt=r.convert(q.type),Ct=N(q.internalFormat,Xt,Dt,q.colorSpace);if(!n.get(E).__hasExternalTextures){let ge=Math.max(1,E.width>>_t),mt=Math.max(1,E.height>>_t);gt===i.TEXTURE_3D||gt===i.TEXTURE_2D_ARRAY?e.texImage3D(gt,_t,Ct,ge,mt,E.depth,0,Xt,Dt,null):e.texImage2D(gt,_t,Ct,ge,mt,0,Xt,Dt,null)}e.bindFramebuffer(i.FRAMEBUFFER,P),ut(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,xt,gt,n.get(q).__webglTexture,0,wt(E)):(gt===i.TEXTURE_2D||gt>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&gt<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,xt,gt,n.get(q).__webglTexture,_t),e.bindFramebuffer(i.FRAMEBUFFER,null)}function ce(P,E,q){if(i.bindRenderbuffer(i.RENDERBUFFER,P),E.depthBuffer&&!E.stencilBuffer){let xt=o===!0?i.DEPTH_COMPONENT24:i.DEPTH_COMPONENT16;if(q||ut(E)){let gt=E.depthTexture;gt&&gt.isDepthTexture&&(gt.type===ji?xt=i.DEPTH_COMPONENT32F:gt.type===Ki&&(xt=i.DEPTH_COMPONENT24));let _t=wt(E);ut(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,_t,xt,E.width,E.height):i.renderbufferStorageMultisample(i.RENDERBUFFER,_t,xt,E.width,E.height)}else i.renderbufferStorage(i.RENDERBUFFER,xt,E.width,E.height);i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.RENDERBUFFER,P)}else if(E.depthBuffer&&E.stencilBuffer){let xt=wt(E);q&&ut(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,xt,i.DEPTH24_STENCIL8,E.width,E.height):ut(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,xt,i.DEPTH24_STENCIL8,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,i.DEPTH_STENCIL,E.width,E.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.RENDERBUFFER,P)}else{let xt=E.isWebGLMultipleRenderTargets===!0?E.texture:[E.texture];for(let gt=0;gt<xt.length;gt++){let _t=xt[gt],Xt=r.convert(_t.format,_t.colorSpace),Dt=r.convert(_t.type),Ct=N(_t.internalFormat,Xt,Dt,_t.colorSpace),se=wt(E);q&&ut(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,se,Ct,E.width,E.height):ut(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,se,Ct,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,Ct,E.width,E.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function jt(P,E){if(E&&E.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(e.bindFramebuffer(i.FRAMEBUFFER,P),!(E.depthTexture&&E.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");(!n.get(E.depthTexture).__webglTexture||E.depthTexture.image.width!==E.width||E.depthTexture.image.height!==E.height)&&(E.depthTexture.image.width=E.width,E.depthTexture.image.height=E.height,E.depthTexture.needsUpdate=!0),Q(E.depthTexture,0);let xt=n.get(E.depthTexture).__webglTexture,gt=wt(E);if(E.depthTexture.format===bs)ut(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,xt,0,gt):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,xt,0);else if(E.depthTexture.format===mr)ut(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,xt,0,gt):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,xt,0);else throw new Error("Unknown depthTexture format")}function Yt(P){let E=n.get(P),q=P.isWebGLCubeRenderTarget===!0;if(P.depthTexture&&!E.__autoAllocateDepthBuffer){if(q)throw new Error("target.depthTexture not supported in Cube render targets");jt(E.__webglFramebuffer,P)}else if(q){E.__webglDepthbuffer=[];for(let xt=0;xt<6;xt++)e.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer[xt]),E.__webglDepthbuffer[xt]=i.createRenderbuffer(),ce(E.__webglDepthbuffer[xt],P,!1)}else e.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer),E.__webglDepthbuffer=i.createRenderbuffer(),ce(E.__webglDepthbuffer,P,!1);e.bindFramebuffer(i.FRAMEBUFFER,null)}function fe(P,E,q){let xt=n.get(P);E!==void 0&&Ht(xt.__webglFramebuffer,P,P.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),q!==void 0&&Yt(P)}function H(P){let E=P.texture,q=n.get(P),xt=n.get(E);P.addEventListener("dispose",J),P.isWebGLMultipleRenderTargets!==!0&&(xt.__webglTexture===void 0&&(xt.__webglTexture=i.createTexture()),xt.__version=E.version,a.memory.textures++);let gt=P.isWebGLCubeRenderTarget===!0,_t=P.isWebGLMultipleRenderTargets===!0,Xt=_(P)||o;if(gt){q.__webglFramebuffer=[];for(let Dt=0;Dt<6;Dt++)if(o&&E.mipmaps&&E.mipmaps.length>0){q.__webglFramebuffer[Dt]=[];for(let Ct=0;Ct<E.mipmaps.length;Ct++)q.__webglFramebuffer[Dt][Ct]=i.createFramebuffer()}else q.__webglFramebuffer[Dt]=i.createFramebuffer()}else{if(o&&E.mipmaps&&E.mipmaps.length>0){q.__webglFramebuffer=[];for(let Dt=0;Dt<E.mipmaps.length;Dt++)q.__webglFramebuffer[Dt]=i.createFramebuffer()}else q.__webglFramebuffer=i.createFramebuffer();if(_t)if(s.drawBuffers){let Dt=P.texture;for(let Ct=0,se=Dt.length;Ct<se;Ct++){let ge=n.get(Dt[Ct]);ge.__webglTexture===void 0&&(ge.__webglTexture=i.createTexture(),a.memory.textures++)}}else console.warn("THREE.WebGLRenderer: WebGLMultipleRenderTargets can only be used with WebGL2 or WEBGL_draw_buffers extension.");if(o&&P.samples>0&&ut(P)===!1){let Dt=_t?E:[E];q.__webglMultisampledFramebuffer=i.createFramebuffer(),q.__webglColorRenderbuffer=[],e.bindFramebuffer(i.FRAMEBUFFER,q.__webglMultisampledFramebuffer);for(let Ct=0;Ct<Dt.length;Ct++){let se=Dt[Ct];q.__webglColorRenderbuffer[Ct]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,q.__webglColorRenderbuffer[Ct]);let ge=r.convert(se.format,se.colorSpace),mt=r.convert(se.type),Ce=N(se.internalFormat,ge,mt,se.colorSpace,P.isXRRenderTarget===!0),we=wt(P);i.renderbufferStorageMultisample(i.RENDERBUFFER,we,Ce,P.width,P.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Ct,i.RENDERBUFFER,q.__webglColorRenderbuffer[Ct])}i.bindRenderbuffer(i.RENDERBUFFER,null),P.depthBuffer&&(q.__webglDepthRenderbuffer=i.createRenderbuffer(),ce(q.__webglDepthRenderbuffer,P,!0)),e.bindFramebuffer(i.FRAMEBUFFER,null)}}if(gt){e.bindTexture(i.TEXTURE_CUBE_MAP,xt.__webglTexture),rt(i.TEXTURE_CUBE_MAP,E,Xt);for(let Dt=0;Dt<6;Dt++)if(o&&E.mipmaps&&E.mipmaps.length>0)for(let Ct=0;Ct<E.mipmaps.length;Ct++)Ht(q.__webglFramebuffer[Dt][Ct],P,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Dt,Ct);else Ht(q.__webglFramebuffer[Dt],P,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Dt,0);A(E,Xt)&&M(i.TEXTURE_CUBE_MAP),e.unbindTexture()}else if(_t){let Dt=P.texture;for(let Ct=0,se=Dt.length;Ct<se;Ct++){let ge=Dt[Ct],mt=n.get(ge);e.bindTexture(i.TEXTURE_2D,mt.__webglTexture),rt(i.TEXTURE_2D,ge,Xt),Ht(q.__webglFramebuffer,P,ge,i.COLOR_ATTACHMENT0+Ct,i.TEXTURE_2D,0),A(ge,Xt)&&M(i.TEXTURE_2D)}e.unbindTexture()}else{let Dt=i.TEXTURE_2D;if((P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(o?Dt=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY:console.error("THREE.WebGLTextures: THREE.Data3DTexture and THREE.DataArrayTexture only supported with WebGL2.")),e.bindTexture(Dt,xt.__webglTexture),rt(Dt,E,Xt),o&&E.mipmaps&&E.mipmaps.length>0)for(let Ct=0;Ct<E.mipmaps.length;Ct++)Ht(q.__webglFramebuffer[Ct],P,E,i.COLOR_ATTACHMENT0,Dt,Ct);else Ht(q.__webglFramebuffer,P,E,i.COLOR_ATTACHMENT0,Dt,0);A(E,Xt)&&M(Dt),e.unbindTexture()}P.depthBuffer&&Yt(P)}function Rt(P){let E=_(P)||o,q=P.isWebGLMultipleRenderTargets===!0?P.texture:[P.texture];for(let xt=0,gt=q.length;xt<gt;xt++){let _t=q[xt];if(A(_t,E)){let Xt=P.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:i.TEXTURE_2D,Dt=n.get(_t).__webglTexture;e.bindTexture(Xt,Dt),M(Xt),e.unbindTexture()}}}function ot(P){if(o&&P.samples>0&&ut(P)===!1){let E=P.isWebGLMultipleRenderTargets?P.texture:[P.texture],q=P.width,xt=P.height,gt=i.COLOR_BUFFER_BIT,_t=[],Xt=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,Dt=n.get(P),Ct=P.isWebGLMultipleRenderTargets===!0;if(Ct)for(let se=0;se<E.length;se++)e.bindFramebuffer(i.FRAMEBUFFER,Dt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.RENDERBUFFER,null),e.bindFramebuffer(i.FRAMEBUFFER,Dt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.TEXTURE_2D,null,0);e.bindFramebuffer(i.READ_FRAMEBUFFER,Dt.__webglMultisampledFramebuffer),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,Dt.__webglFramebuffer);for(let se=0;se<E.length;se++){_t.push(i.COLOR_ATTACHMENT0+se),P.depthBuffer&&_t.push(Xt);let ge=Dt.__ignoreDepthValues!==void 0?Dt.__ignoreDepthValues:!1;if(ge===!1&&(P.depthBuffer&&(gt|=i.DEPTH_BUFFER_BIT),P.stencilBuffer&&(gt|=i.STENCIL_BUFFER_BIT)),Ct&&i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,Dt.__webglColorRenderbuffer[se]),ge===!0&&(i.invalidateFramebuffer(i.READ_FRAMEBUFFER,[Xt]),i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[Xt])),Ct){let mt=n.get(E[se]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,mt,0)}i.blitFramebuffer(0,0,q,xt,0,0,q,xt,gt,i.NEAREST),l&&i.invalidateFramebuffer(i.READ_FRAMEBUFFER,_t)}if(e.bindFramebuffer(i.READ_FRAMEBUFFER,null),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Ct)for(let se=0;se<E.length;se++){e.bindFramebuffer(i.FRAMEBUFFER,Dt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.RENDERBUFFER,Dt.__webglColorRenderbuffer[se]);let ge=n.get(E[se]).__webglTexture;e.bindFramebuffer(i.FRAMEBUFFER,Dt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.TEXTURE_2D,ge,0)}e.bindFramebuffer(i.DRAW_FRAMEBUFFER,Dt.__webglMultisampledFramebuffer)}}function wt(P){return Math.min(s.maxSamples,P.samples)}function ut(P){let E=n.get(P);return o&&P.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&E.__useRenderToTexture!==!1}function Jt(P){let E=a.render.frame;u.get(P)!==E&&(u.set(P,E),P.update())}function Ut(P,E){let q=P.colorSpace,xt=P.format,gt=P.type;return P.isCompressedTexture===!0||P.isVideoTexture===!0||P.format===Yc||q!==Fi&&q!==Kn&&(Ge.getTransfer(q)===Ye?o===!1?t.has("EXT_sRGB")===!0&&xt===li?(P.format=Yc,P.minFilter=Jn,P.generateMipmaps=!1):E=ha.sRGBToLinear(E):(xt!==li||gt!==es)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",q)),E}this.allocateTextureUnit=X,this.resetTextureUnits=yt,this.setTexture2D=Q,this.setTexture2DArray=it,this.setTexture3D=dt,this.setTextureCube=st,this.rebindTextures=fe,this.setupRenderTarget=H,this.updateRenderTargetMipmap=Rt,this.updateMultisampleRenderTarget=ot,this.setupDepthRenderbuffer=Yt,this.setupFrameBufferTexture=Ht,this.useMultisampledRTT=ut}function ax(i,t,e){let n=e.isWebGL2;function s(r,a=Kn){let o,c=Ge.getTransfer(a);if(r===es)return i.UNSIGNED_BYTE;if(r===Mf)return i.UNSIGNED_SHORT_4_4_4_4;if(r===Sf)return i.UNSIGNED_SHORT_5_5_5_1;if(r===Vd)return i.BYTE;if(r===Wd)return i.SHORT;if(r===Nl)return i.UNSIGNED_SHORT;if(r===yf)return i.INT;if(r===Ki)return i.UNSIGNED_INT;if(r===ji)return i.FLOAT;if(r===Zr)return n?i.HALF_FLOAT:(o=t.get("OES_texture_half_float"),o!==null?o.HALF_FLOAT_OES:null);if(r===Xd)return i.ALPHA;if(r===li)return i.RGBA;if(r===qd)return i.LUMINANCE;if(r===Yd)return i.LUMINANCE_ALPHA;if(r===bs)return i.DEPTH_COMPONENT;if(r===mr)return i.DEPTH_STENCIL;if(r===Yc)return o=t.get("EXT_sRGB"),o!==null?o.SRGB_ALPHA_EXT:null;if(r===Zd)return i.RED;if(r===bf)return i.RED_INTEGER;if(r===$d)return i.RG;if(r===Ef)return i.RG_INTEGER;if(r===wf)return i.RGBA_INTEGER;if(r===lc||r===hc||r===uc||r===fc)if(c===Ye)if(o=t.get("WEBGL_compressed_texture_s3tc_srgb"),o!==null){if(r===lc)return o.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(r===hc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(r===uc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(r===fc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(o=t.get("WEBGL_compressed_texture_s3tc"),o!==null){if(r===lc)return o.COMPRESSED_RGB_S3TC_DXT1_EXT;if(r===hc)return o.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(r===uc)return o.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(r===fc)return o.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(r===Gh||r===Vh||r===Wh||r===Xh)if(o=t.get("WEBGL_compressed_texture_pvrtc"),o!==null){if(r===Gh)return o.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(r===Vh)return o.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(r===Wh)return o.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(r===Xh)return o.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(r===Tf)return o=t.get("WEBGL_compressed_texture_etc1"),o!==null?o.COMPRESSED_RGB_ETC1_WEBGL:null;if(r===qh||r===Yh)if(o=t.get("WEBGL_compressed_texture_etc"),o!==null){if(r===qh)return c===Ye?o.COMPRESSED_SRGB8_ETC2:o.COMPRESSED_RGB8_ETC2;if(r===Yh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:o.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(r===Zh||r===$h||r===Jh||r===Kh||r===jh||r===Qh||r===tu||r===eu||r===nu||r===iu||r===su||r===ru||r===ou||r===au)if(o=t.get("WEBGL_compressed_texture_astc"),o!==null){if(r===Zh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:o.COMPRESSED_RGBA_ASTC_4x4_KHR;if(r===$h)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:o.COMPRESSED_RGBA_ASTC_5x4_KHR;if(r===Jh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:o.COMPRESSED_RGBA_ASTC_5x5_KHR;if(r===Kh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:o.COMPRESSED_RGBA_ASTC_6x5_KHR;if(r===jh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:o.COMPRESSED_RGBA_ASTC_6x6_KHR;if(r===Qh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:o.COMPRESSED_RGBA_ASTC_8x5_KHR;if(r===tu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:o.COMPRESSED_RGBA_ASTC_8x6_KHR;if(r===eu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:o.COMPRESSED_RGBA_ASTC_8x8_KHR;if(r===nu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:o.COMPRESSED_RGBA_ASTC_10x5_KHR;if(r===iu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:o.COMPRESSED_RGBA_ASTC_10x6_KHR;if(r===su)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:o.COMPRESSED_RGBA_ASTC_10x8_KHR;if(r===ru)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:o.COMPRESSED_RGBA_ASTC_10x10_KHR;if(r===ou)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:o.COMPRESSED_RGBA_ASTC_12x10_KHR;if(r===au)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:o.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(r===dc||r===cu||r===lu)if(o=t.get("EXT_texture_compression_bptc"),o!==null){if(r===dc)return c===Ye?o.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:o.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(r===cu)return o.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(r===lu)return o.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(r===Jd||r===hu||r===uu||r===fu)if(o=t.get("EXT_texture_compression_rgtc"),o!==null){if(r===dc)return o.COMPRESSED_RED_RGTC1_EXT;if(r===hu)return o.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(r===uu)return o.COMPRESSED_RED_GREEN_RGTC2_EXT;if(r===fu)return o.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return r===Ss?n?i.UNSIGNED_INT_24_8:(o=t.get("WEBGL_depth_texture"),o!==null?o.UNSIGNED_INT_24_8_WEBGL:null):i[r]!==void 0?i[r]:null}return{convert:s}}var al=class extends wn{constructor(t=[]){super(),this.isArrayCamera=!0,this.cameras=t}},Ni=class extends An{constructor(){super(),this.isGroup=!0,this.type="Group"}},cx={type:"move"},Wr=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Ni,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Ni,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new z,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new z),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Ni,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new z,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new z),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let s=null,r=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(l&&t.hand){a=!0;for(let S of t.hand.values()){let _=e.getJointPose(S,n),g=this._getHandJoint(l,S);_!==null&&(g.matrix.fromArray(_.transform.matrix),g.matrix.decompose(g.position,g.rotation,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=_.radius),g.visible=_!==null}let u=l.joints["index-finger-tip"],f=l.joints["thumb-tip"],p=u.position.distanceTo(f.position),m=.02,v=.005;l.inputState.pinching&&p>m+v?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!l.inputState.pinching&&p<=m-v&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else c!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.rotation,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1));o!==null&&(s=e.getPose(t.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(cx)))}return o!==null&&(o.visible=s!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new Ni;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},cl=class extends ss{constructor(t,e){super();let n=this,s=null,r=1,a=null,o="local-floor",c=1,l=null,u=null,f=null,p=null,m=null,v=null,S=e.getContextAttributes(),_=null,g=null,A=[],M=[],N=new St,V=null,O=new wn;O.layers.enable(1),O.viewport=new Ke;let k=new wn;k.layers.enable(2),k.viewport=new Ke;let J=[O,k],T=new al;T.layers.enable(1),T.layers.enable(2);let D=null,$=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(rt){let ft=A[rt];return ft===void 0&&(ft=new Wr,A[rt]=ft),ft.getTargetRaySpace()},this.getControllerGrip=function(rt){let ft=A[rt];return ft===void 0&&(ft=new Wr,A[rt]=ft),ft.getGripSpace()},this.getHand=function(rt){let ft=A[rt];return ft===void 0&&(ft=new Wr,A[rt]=ft),ft.getHandSpace()};function at(rt){let ft=M.indexOf(rt.inputSource);if(ft===-1)return;let Ot=A[ft];Ot!==void 0&&(Ot.update(rt.inputSource,rt.frame,l||a),Ot.dispatchEvent({type:rt.type,data:rt.inputSource}))}function yt(){s.removeEventListener("select",at),s.removeEventListener("selectstart",at),s.removeEventListener("selectend",at),s.removeEventListener("squeeze",at),s.removeEventListener("squeezestart",at),s.removeEventListener("squeezeend",at),s.removeEventListener("end",yt),s.removeEventListener("inputsourceschange",X);for(let rt=0;rt<A.length;rt++){let ft=M[rt];ft!==null&&(M[rt]=null,A[rt].disconnect(ft))}D=null,$=null,t.setRenderTarget(_),m=null,p=null,f=null,s=null,g=null,Ft.stop(),n.isPresenting=!1,t.setPixelRatio(V),t.setSize(N.width,N.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(rt){r=rt,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(rt){o=rt,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(rt){l=rt},this.getBaseLayer=function(){return p!==null?p:m},this.getBinding=function(){return f},this.getFrame=function(){return v},this.getSession=function(){return s},this.setSession=async function(rt){if(s=rt,s!==null){if(_=t.getRenderTarget(),s.addEventListener("select",at),s.addEventListener("selectstart",at),s.addEventListener("selectend",at),s.addEventListener("squeeze",at),s.addEventListener("squeezestart",at),s.addEventListener("squeezeend",at),s.addEventListener("end",yt),s.addEventListener("inputsourceschange",X),S.xrCompatible!==!0&&await e.makeXRCompatible(),V=t.getPixelRatio(),t.getSize(N),s.renderState.layers===void 0||t.capabilities.isWebGL2===!1){let ft={antialias:s.renderState.layers===void 0?S.antialias:!0,alpha:!0,depth:S.depth,stencil:S.stencil,framebufferScaleFactor:r};m=new XRWebGLLayer(s,e,ft),s.updateRenderState({baseLayer:m}),t.setPixelRatio(1),t.setSize(m.framebufferWidth,m.framebufferHeight,!1),g=new Oi(m.framebufferWidth,m.framebufferHeight,{format:li,type:es,colorSpace:t.outputColorSpace,stencilBuffer:S.stencil})}else{let ft=null,Ot=null,zt=null;S.depth&&(zt=S.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,ft=S.stencil?mr:bs,Ot=S.stencil?Ss:Ki);let Ht={colorFormat:e.RGBA8,depthFormat:zt,scaleFactor:r};f=new XRWebGLBinding(s,e),p=f.createProjectionLayer(Ht),s.updateRenderState({layers:[p]}),t.setPixelRatio(1),t.setSize(p.textureWidth,p.textureHeight,!1),g=new Oi(p.textureWidth,p.textureHeight,{format:li,type:es,depthTexture:new xa(p.textureWidth,p.textureHeight,Ot,void 0,void 0,void 0,void 0,void 0,void 0,ft),stencilBuffer:S.stencil,colorSpace:t.outputColorSpace,samples:S.antialias?4:0});let ce=t.properties.get(g);ce.__ignoreDepthValues=p.ignoreDepthValues}g.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await s.requestReferenceSpace(o),Ft.setContext(s),Ft.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode};function X(rt){for(let ft=0;ft<rt.removed.length;ft++){let Ot=rt.removed[ft],zt=M.indexOf(Ot);zt>=0&&(M[zt]=null,A[zt].disconnect(Ot))}for(let ft=0;ft<rt.added.length;ft++){let Ot=rt.added[ft],zt=M.indexOf(Ot);if(zt===-1){for(let ce=0;ce<A.length;ce++)if(ce>=M.length){M.push(Ot),zt=ce;break}else if(M[ce]===null){M[ce]=Ot,zt=ce;break}if(zt===-1)break}let Ht=A[zt];Ht&&Ht.connect(Ot)}}let K=new z,Q=new z;function it(rt,ft,Ot){K.setFromMatrixPosition(ft.matrixWorld),Q.setFromMatrixPosition(Ot.matrixWorld);let zt=K.distanceTo(Q),Ht=ft.projectionMatrix.elements,ce=Ot.projectionMatrix.elements,jt=Ht[14]/(Ht[10]-1),Yt=Ht[14]/(Ht[10]+1),fe=(Ht[9]+1)/Ht[5],H=(Ht[9]-1)/Ht[5],Rt=(Ht[8]-1)/Ht[0],ot=(ce[8]+1)/ce[0],wt=jt*Rt,ut=jt*ot,Jt=zt/(-Rt+ot),Ut=Jt*-Rt;ft.matrixWorld.decompose(rt.position,rt.quaternion,rt.scale),rt.translateX(Ut),rt.translateZ(Jt),rt.matrixWorld.compose(rt.position,rt.quaternion,rt.scale),rt.matrixWorldInverse.copy(rt.matrixWorld).invert();let P=jt+Jt,E=Yt+Jt,q=wt-Ut,xt=ut+(zt-Ut),gt=fe*Yt/E*P,_t=H*Yt/E*P;rt.projectionMatrix.makePerspective(q,xt,gt,_t,P,E),rt.projectionMatrixInverse.copy(rt.projectionMatrix).invert()}function dt(rt,ft){ft===null?rt.matrixWorld.copy(rt.matrix):rt.matrixWorld.multiplyMatrices(ft.matrixWorld,rt.matrix),rt.matrixWorldInverse.copy(rt.matrixWorld).invert()}this.updateCamera=function(rt){if(s===null)return;T.near=k.near=O.near=rt.near,T.far=k.far=O.far=rt.far,(D!==T.near||$!==T.far)&&(s.updateRenderState({depthNear:T.near,depthFar:T.far}),D=T.near,$=T.far);let ft=rt.parent,Ot=T.cameras;dt(T,ft);for(let zt=0;zt<Ot.length;zt++)dt(Ot[zt],ft);Ot.length===2?it(T,O,k):T.projectionMatrix.copy(O.projectionMatrix),st(rt,T,ft)};function st(rt,ft,Ot){Ot===null?rt.matrix.copy(ft.matrixWorld):(rt.matrix.copy(Ot.matrixWorld),rt.matrix.invert(),rt.matrix.multiply(ft.matrixWorld)),rt.matrix.decompose(rt.position,rt.quaternion,rt.scale),rt.updateMatrixWorld(!0),rt.projectionMatrix.copy(ft.projectionMatrix),rt.projectionMatrixInverse.copy(ft.projectionMatrixInverse),rt.isPerspectiveCamera&&(rt.fov=$r*2*Math.atan(1/rt.projectionMatrix.elements[5]),rt.zoom=1)}this.getCamera=function(){return T},this.getFoveation=function(){if(!(p===null&&m===null))return c},this.setFoveation=function(rt){c=rt,p!==null&&(p.fixedFoveation=rt),m!==null&&m.fixedFoveation!==void 0&&(m.fixedFoveation=rt)};let lt=null;function ht(rt,ft){if(u=ft.getViewerPose(l||a),v=ft,u!==null){let Ot=u.views;m!==null&&(t.setRenderTargetFramebuffer(g,m.framebuffer),t.setRenderTarget(g));let zt=!1;Ot.length!==T.cameras.length&&(T.cameras.length=0,zt=!0);for(let Ht=0;Ht<Ot.length;Ht++){let ce=Ot[Ht],jt=null;if(m!==null)jt=m.getViewport(ce);else{let fe=f.getViewSubImage(p,ce);jt=fe.viewport,Ht===0&&(t.setRenderTargetTextures(g,fe.colorTexture,p.ignoreDepthValues?void 0:fe.depthStencilTexture),t.setRenderTarget(g))}let Yt=J[Ht];Yt===void 0&&(Yt=new wn,Yt.layers.enable(Ht),Yt.viewport=new Ke,J[Ht]=Yt),Yt.matrix.fromArray(ce.transform.matrix),Yt.matrix.decompose(Yt.position,Yt.quaternion,Yt.scale),Yt.projectionMatrix.fromArray(ce.projectionMatrix),Yt.projectionMatrixInverse.copy(Yt.projectionMatrix).invert(),Yt.viewport.set(jt.x,jt.y,jt.width,jt.height),Ht===0&&(T.matrix.copy(Yt.matrix),T.matrix.decompose(T.position,T.quaternion,T.scale)),zt===!0&&T.cameras.push(Yt)}}for(let Ot=0;Ot<A.length;Ot++){let zt=M[Ot],Ht=A[Ot];zt!==null&&Ht!==void 0&&Ht.update(zt,ft,l||a)}lt&&lt(rt,ft),ft.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ft}),v=null}let Ft=new Uf;Ft.setAnimationLoop(ht),this.setAnimationLoop=function(rt){lt=rt},this.dispose=function(){}}};function lx(i,t){function e(_,g){_.matrixAutoUpdate===!0&&_.updateMatrix(),g.value.copy(_.matrix)}function n(_,g){g.color.getRGB(_.fogColor.value,Lf(i)),g.isFog?(_.fogNear.value=g.near,_.fogFar.value=g.far):g.isFogExp2&&(_.fogDensity.value=g.density)}function s(_,g,A,M,N){g.isMeshBasicMaterial||g.isMeshLambertMaterial?r(_,g):g.isMeshToonMaterial?(r(_,g),f(_,g)):g.isMeshPhongMaterial?(r(_,g),u(_,g)):g.isMeshStandardMaterial?(r(_,g),p(_,g),g.isMeshPhysicalMaterial&&m(_,g,N)):g.isMeshMatcapMaterial?(r(_,g),v(_,g)):g.isMeshDepthMaterial?r(_,g):g.isMeshDistanceMaterial?(r(_,g),S(_,g)):g.isMeshNormalMaterial?r(_,g):g.isLineBasicMaterial?(a(_,g),g.isLineDashedMaterial&&o(_,g)):g.isPointsMaterial?c(_,g,A,M):g.isSpriteMaterial?l(_,g):g.isShadowMaterial?(_.color.value.copy(g.color),_.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(_,g){_.opacity.value=g.opacity,g.color&&_.diffuse.value.copy(g.color),g.emissive&&_.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(_.map.value=g.map,e(g.map,_.mapTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.bumpMap&&(_.bumpMap.value=g.bumpMap,e(g.bumpMap,_.bumpMapTransform),_.bumpScale.value=g.bumpScale,g.side===Tn&&(_.bumpScale.value*=-1)),g.normalMap&&(_.normalMap.value=g.normalMap,e(g.normalMap,_.normalMapTransform),_.normalScale.value.copy(g.normalScale),g.side===Tn&&_.normalScale.value.negate()),g.displacementMap&&(_.displacementMap.value=g.displacementMap,e(g.displacementMap,_.displacementMapTransform),_.displacementScale.value=g.displacementScale,_.displacementBias.value=g.displacementBias),g.emissiveMap&&(_.emissiveMap.value=g.emissiveMap,e(g.emissiveMap,_.emissiveMapTransform)),g.specularMap&&(_.specularMap.value=g.specularMap,e(g.specularMap,_.specularMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest);let A=t.get(g).envMap;if(A&&(_.envMap.value=A,_.flipEnvMap.value=A.isCubeTexture&&A.isRenderTargetTexture===!1?-1:1,_.reflectivity.value=g.reflectivity,_.ior.value=g.ior,_.refractionRatio.value=g.refractionRatio),g.lightMap){_.lightMap.value=g.lightMap;let M=i._useLegacyLights===!0?Math.PI:1;_.lightMapIntensity.value=g.lightMapIntensity*M,e(g.lightMap,_.lightMapTransform)}g.aoMap&&(_.aoMap.value=g.aoMap,_.aoMapIntensity.value=g.aoMapIntensity,e(g.aoMap,_.aoMapTransform))}function a(_,g){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,g.map&&(_.map.value=g.map,e(g.map,_.mapTransform))}function o(_,g){_.dashSize.value=g.dashSize,_.totalSize.value=g.dashSize+g.gapSize,_.scale.value=g.scale}function c(_,g,A,M){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,_.size.value=g.size*A,_.scale.value=M*.5,g.map&&(_.map.value=g.map,e(g.map,_.uvTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest)}function l(_,g){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,_.rotation.value=g.rotation,g.map&&(_.map.value=g.map,e(g.map,_.mapTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest)}function u(_,g){_.specular.value.copy(g.specular),_.shininess.value=Math.max(g.shininess,1e-4)}function f(_,g){g.gradientMap&&(_.gradientMap.value=g.gradientMap)}function p(_,g){_.metalness.value=g.metalness,g.metalnessMap&&(_.metalnessMap.value=g.metalnessMap,e(g.metalnessMap,_.metalnessMapTransform)),_.roughness.value=g.roughness,g.roughnessMap&&(_.roughnessMap.value=g.roughnessMap,e(g.roughnessMap,_.roughnessMapTransform)),t.get(g).envMap&&(_.envMapIntensity.value=g.envMapIntensity)}function m(_,g,A){_.ior.value=g.ior,g.sheen>0&&(_.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),_.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(_.sheenColorMap.value=g.sheenColorMap,e(g.sheenColorMap,_.sheenColorMapTransform)),g.sheenRoughnessMap&&(_.sheenRoughnessMap.value=g.sheenRoughnessMap,e(g.sheenRoughnessMap,_.sheenRoughnessMapTransform))),g.clearcoat>0&&(_.clearcoat.value=g.clearcoat,_.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(_.clearcoatMap.value=g.clearcoatMap,e(g.clearcoatMap,_.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(_.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,e(g.clearcoatRoughnessMap,_.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(_.clearcoatNormalMap.value=g.clearcoatNormalMap,e(g.clearcoatNormalMap,_.clearcoatNormalMapTransform),_.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===Tn&&_.clearcoatNormalScale.value.negate())),g.iridescence>0&&(_.iridescence.value=g.iridescence,_.iridescenceIOR.value=g.iridescenceIOR,_.iridescenceThicknessMinimum.value=g.iridescenceThicknessRange[0],_.iridescenceThicknessMaximum.value=g.iridescenceThicknessRange[1],g.iridescenceMap&&(_.iridescenceMap.value=g.iridescenceMap,e(g.iridescenceMap,_.iridescenceMapTransform)),g.iridescenceThicknessMap&&(_.iridescenceThicknessMap.value=g.iridescenceThicknessMap,e(g.iridescenceThicknessMap,_.iridescenceThicknessMapTransform))),g.transmission>0&&(_.transmission.value=g.transmission,_.transmissionSamplerMap.value=A.texture,_.transmissionSamplerSize.value.set(A.width,A.height),g.transmissionMap&&(_.transmissionMap.value=g.transmissionMap,e(g.transmissionMap,_.transmissionMapTransform)),_.thickness.value=g.thickness,g.thicknessMap&&(_.thicknessMap.value=g.thicknessMap,e(g.thicknessMap,_.thicknessMapTransform)),_.attenuationDistance.value=g.attenuationDistance,_.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(_.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(_.anisotropyMap.value=g.anisotropyMap,e(g.anisotropyMap,_.anisotropyMapTransform))),_.specularIntensity.value=g.specularIntensity,_.specularColor.value.copy(g.specularColor),g.specularColorMap&&(_.specularColorMap.value=g.specularColorMap,e(g.specularColorMap,_.specularColorMapTransform)),g.specularIntensityMap&&(_.specularIntensityMap.value=g.specularIntensityMap,e(g.specularIntensityMap,_.specularIntensityMapTransform))}function v(_,g){g.matcap&&(_.matcap.value=g.matcap)}function S(_,g){let A=t.get(g).light;_.referencePosition.value.setFromMatrixPosition(A.matrixWorld),_.nearDistance.value=A.shadow.camera.near,_.farDistance.value=A.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function hx(i,t,e,n){let s={},r={},a=[],o=e.isWebGL2?i.getParameter(i.MAX_UNIFORM_BUFFER_BINDINGS):0;function c(A,M){let N=M.program;n.uniformBlockBinding(A,N)}function l(A,M){let N=s[A.id];N===void 0&&(v(A),N=u(A),s[A.id]=N,A.addEventListener("dispose",_));let V=M.program;n.updateUBOMapping(A,V);let O=t.render.frame;r[A.id]!==O&&(p(A),r[A.id]=O)}function u(A){let M=f();A.__bindingPointIndex=M;let N=i.createBuffer(),V=A.__size,O=A.usage;return i.bindBuffer(i.UNIFORM_BUFFER,N),i.bufferData(i.UNIFORM_BUFFER,V,O),i.bindBuffer(i.UNIFORM_BUFFER,null),i.bindBufferBase(i.UNIFORM_BUFFER,M,N),N}function f(){for(let A=0;A<o;A++)if(a.indexOf(A)===-1)return a.push(A),A;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function p(A){let M=s[A.id],N=A.uniforms,V=A.__cache;i.bindBuffer(i.UNIFORM_BUFFER,M);for(let O=0,k=N.length;O<k;O++){let J=Array.isArray(N[O])?N[O]:[N[O]];for(let T=0,D=J.length;T<D;T++){let $=J[T];if(m($,O,T,V)===!0){let at=$.__offset,yt=Array.isArray($.value)?$.value:[$.value],X=0;for(let K=0;K<yt.length;K++){let Q=yt[K],it=S(Q);typeof Q=="number"||typeof Q=="boolean"?($.__data[0]=Q,i.bufferSubData(i.UNIFORM_BUFFER,at+X,$.__data)):Q.isMatrix3?($.__data[0]=Q.elements[0],$.__data[1]=Q.elements[1],$.__data[2]=Q.elements[2],$.__data[3]=0,$.__data[4]=Q.elements[3],$.__data[5]=Q.elements[4],$.__data[6]=Q.elements[5],$.__data[7]=0,$.__data[8]=Q.elements[6],$.__data[9]=Q.elements[7],$.__data[10]=Q.elements[8],$.__data[11]=0):(Q.toArray($.__data,X),X+=it.storage/Float32Array.BYTES_PER_ELEMENT)}i.bufferSubData(i.UNIFORM_BUFFER,at,$.__data)}}}i.bindBuffer(i.UNIFORM_BUFFER,null)}function m(A,M,N,V){let O=A.value,k=M+"_"+N;if(V[k]===void 0)return typeof O=="number"||typeof O=="boolean"?V[k]=O:V[k]=O.clone(),!0;{let J=V[k];if(typeof O=="number"||typeof O=="boolean"){if(J!==O)return V[k]=O,!0}else if(J.equals(O)===!1)return J.copy(O),!0}return!1}function v(A){let M=A.uniforms,N=0,V=16;for(let k=0,J=M.length;k<J;k++){let T=Array.isArray(M[k])?M[k]:[M[k]];for(let D=0,$=T.length;D<$;D++){let at=T[D],yt=Array.isArray(at.value)?at.value:[at.value];for(let X=0,K=yt.length;X<K;X++){let Q=yt[X],it=S(Q),dt=N%V;dt!==0&&V-dt<it.boundary&&(N+=V-dt),at.__data=new Float32Array(it.storage/Float32Array.BYTES_PER_ELEMENT),at.__offset=N,N+=it.storage}}}let O=N%V;return O>0&&(N+=V-O),A.__size=N,A.__cache={},this}function S(A){let M={boundary:0,storage:0};return typeof A=="number"||typeof A=="boolean"?(M.boundary=4,M.storage=4):A.isVector2?(M.boundary=8,M.storage=8):A.isVector3||A.isColor?(M.boundary=16,M.storage=12):A.isVector4?(M.boundary=16,M.storage=16):A.isMatrix3?(M.boundary=48,M.storage=48):A.isMatrix4?(M.boundary=64,M.storage=64):A.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",A),M}function _(A){let M=A.target;M.removeEventListener("dispose",_);let N=a.indexOf(M.__bindingPointIndex);a.splice(N,1),i.deleteBuffer(s[M.id]),delete s[M.id],delete r[M.id]}function g(){for(let A in s)i.deleteBuffer(s[A]);a=[],s={},r={}}return{bind:c,update:l,dispose:g}}var to=class{constructor(t={}){let{canvas:e=yp(),context:n=null,depth:s=!0,stencil:r=!0,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:f=!1}=t;this.isWebGLRenderer=!0;let p;n!==null?p=n.getContextAttributes().alpha:p=a;let m=new Uint32Array(4),v=new Int32Array(4),S=null,_=null,g=[],A=[];this.domElement=e,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this._outputColorSpace=an,this._useLegacyLights=!1,this.toneMapping=ts,this.toneMappingExposure=1;let M=this,N=!1,V=0,O=0,k=null,J=-1,T=null,D=new Ke,$=new Ke,at=null,yt=new pe(0),X=0,K=e.width,Q=e.height,it=1,dt=null,st=null,lt=new Ke(0,0,K,Q),ht=new Ke(0,0,K,Q),Ft=!1,rt=new Qr,ft=!1,Ot=!1,zt=null,Ht=new Ne,ce=new St,jt=new z,Yt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0};function fe(){return k===null?it:1}let H=n;function Rt(L,Y){for(let nt=0;nt<L.length;nt++){let et=L[nt],tt=e.getContext(et,Y);if(tt!==null)return tt}return null}try{let L={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:u,failIfMajorPerformanceCaveat:f};if("setAttribute"in e&&e.setAttribute("data-engine","three.js r160"),e.addEventListener("webglcontextlost",At,!1),e.addEventListener("webglcontextrestored",G,!1),e.addEventListener("webglcontextcreationerror",Pt,!1),H===null){let Y=["webgl2","webgl","experimental-webgl"];if(M.isWebGL1Renderer===!0&&Y.shift(),H=Rt(Y,L),H===null)throw Rt(Y)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}typeof WebGLRenderingContext<"u"&&H instanceof WebGLRenderingContext&&console.warn("THREE.WebGLRenderer: WebGL 1 support was deprecated in r153 and will be removed in r163."),H.getShaderPrecisionFormat===void 0&&(H.getShaderPrecisionFormat=function(){return{rangeMin:1,rangeMax:1,precision:1}})}catch(L){throw console.error("THREE.WebGLRenderer: "+L.message),L}let ot,wt,ut,Jt,Ut,P,E,q,xt,gt,_t,Xt,Dt,Ct,se,ge,mt,Ce,we,Kt,Qt,Vt,he,Le;function Ze(){ot=new Cg(H),wt=new bg(H,ot,t),ot.init(wt),Vt=new ax(H,ot,wt),ut=new rx(H,ot,wt),Jt=new Lg(H),Ut=new Y_,P=new ox(H,ot,ut,Ut,wt,Vt,Jt),E=new wg(M),q=new Rg(M),xt=new kp(H,wt),he=new Mg(H,ot,xt,wt),gt=new Pg(H,xt,Jt,he),_t=new Fg(H,gt,xt,Jt),we=new Ng(H,wt,P),ge=new Eg(Ut),Xt=new q_(M,E,q,ot,wt,he,ge),Dt=new lx(M,Ut),Ct=new $_,se=new ex(ot,wt),Ce=new yg(M,E,q,ut,_t,p,c),mt=new sx(M,_t,wt),Le=new hx(H,Jt,wt,ut),Kt=new Sg(H,ot,Jt,wt),Qt=new Ig(H,ot,Jt,wt),Jt.programs=Xt.programs,M.capabilities=wt,M.extensions=ot,M.properties=Ut,M.renderLists=Ct,M.shadowMap=mt,M.state=ut,M.info=Jt}Ze();let ne=new cl(M,H);this.xr=ne,this.getContext=function(){return H},this.getContextAttributes=function(){return H.getContextAttributes()},this.forceContextLoss=function(){let L=ot.get("WEBGL_lose_context");L&&L.loseContext()},this.forceContextRestore=function(){let L=ot.get("WEBGL_lose_context");L&&L.restoreContext()},this.getPixelRatio=function(){return it},this.setPixelRatio=function(L){L!==void 0&&(it=L,this.setSize(K,Q,!1))},this.getSize=function(L){return L.set(K,Q)},this.setSize=function(L,Y,nt=!0){if(ne.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}K=L,Q=Y,e.width=Math.floor(L*it),e.height=Math.floor(Y*it),nt===!0&&(e.style.width=L+"px",e.style.height=Y+"px"),this.setViewport(0,0,L,Y)},this.getDrawingBufferSize=function(L){return L.set(K*it,Q*it).floor()},this.setDrawingBufferSize=function(L,Y,nt){K=L,Q=Y,it=nt,e.width=Math.floor(L*nt),e.height=Math.floor(Y*nt),this.setViewport(0,0,L,Y)},this.getCurrentViewport=function(L){return L.copy(D)},this.getViewport=function(L){return L.copy(lt)},this.setViewport=function(L,Y,nt,et){L.isVector4?lt.set(L.x,L.y,L.z,L.w):lt.set(L,Y,nt,et),ut.viewport(D.copy(lt).multiplyScalar(it).floor())},this.getScissor=function(L){return L.copy(ht)},this.setScissor=function(L,Y,nt,et){L.isVector4?ht.set(L.x,L.y,L.z,L.w):ht.set(L,Y,nt,et),ut.scissor($.copy(ht).multiplyScalar(it).floor())},this.getScissorTest=function(){return Ft},this.setScissorTest=function(L){ut.setScissorTest(Ft=L)},this.setOpaqueSort=function(L){dt=L},this.setTransparentSort=function(L){st=L},this.getClearColor=function(L){return L.copy(Ce.getClearColor())},this.setClearColor=function(){Ce.setClearColor.apply(Ce,arguments)},this.getClearAlpha=function(){return Ce.getClearAlpha()},this.setClearAlpha=function(){Ce.setClearAlpha.apply(Ce,arguments)},this.clear=function(L=!0,Y=!0,nt=!0){let et=0;if(L){let tt=!1;if(k!==null){let Mt=k.texture.format;tt=Mt===wf||Mt===Ef||Mt===bf}if(tt){let Mt=k.texture.type,R=Mt===es||Mt===Ki||Mt===Nl||Mt===Ss||Mt===Mf||Mt===Sf,re=Ce.getClearColor(),ae=Ce.getClearAlpha(),_e=re.r,ue=re.g,xe=re.b;R?(m[0]=_e,m[1]=ue,m[2]=xe,m[3]=ae,H.clearBufferuiv(H.COLOR,0,m)):(v[0]=_e,v[1]=ue,v[2]=xe,v[3]=ae,H.clearBufferiv(H.COLOR,0,v))}else et|=H.COLOR_BUFFER_BIT}Y&&(et|=H.DEPTH_BUFFER_BIT),nt&&(et|=H.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),H.clear(et)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){e.removeEventListener("webglcontextlost",At,!1),e.removeEventListener("webglcontextrestored",G,!1),e.removeEventListener("webglcontextcreationerror",Pt,!1),Ct.dispose(),se.dispose(),Ut.dispose(),E.dispose(),q.dispose(),_t.dispose(),he.dispose(),Le.dispose(),Xt.dispose(),ne.dispose(),ne.removeEventListener("sessionstart",xn),ne.removeEventListener("sessionend",Pe),zt&&(zt.dispose(),zt=null),pn.stop()};function At(L){L.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),N=!0}function G(){console.log("THREE.WebGLRenderer: Context Restored."),N=!1;let L=Jt.autoReset,Y=mt.enabled,nt=mt.autoUpdate,et=mt.needsUpdate,tt=mt.type;Ze(),Jt.autoReset=L,mt.enabled=Y,mt.autoUpdate=nt,mt.needsUpdate=et,mt.type=tt}function Pt(L){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",L.statusMessage)}function Nt(L){let Y=L.target;Y.removeEventListener("dispose",Nt),le(Y)}function le(L){te(L),Ut.remove(L)}function te(L){let Y=Ut.get(L).programs;Y!==void 0&&(Y.forEach(function(nt){Xt.releaseProgram(nt)}),L.isShaderMaterial&&Xt.releaseShaderCache(L))}this.renderBufferDirect=function(L,Y,nt,et,tt,Mt){Y===null&&(Y=Yt);let R=tt.isMesh&&tt.matrixWorld.determinant()<0,re=ka(L,Y,nt,et,tt);ut.setMaterial(et,R);let ae=nt.index,_e=1;if(et.wireframe===!0){if(ae=gt.getWireframeAttribute(nt),ae===void 0)return;_e=2}let ue=nt.drawRange,xe=nt.attributes.position,Qe=ue.start*_e,sn=(ue.start+ue.count)*_e;Mt!==null&&(Qe=Math.max(Qe,Mt.start*_e),sn=Math.min(sn,(Mt.start+Mt.count)*_e)),ae!==null?(Qe=Math.max(Qe,0),sn=Math.min(sn,ae.count)):xe!=null&&(Qe=Math.max(Qe,0),sn=Math.min(sn,xe.count));let bt=sn-Qe;if(bt<0||bt===1/0)return;he.setup(tt,et,re,nt,ae);let Gt,kt=Kt;if(ae!==null&&(Gt=xt.get(ae),kt=Qt,kt.setIndex(Gt)),tt.isMesh)et.wireframe===!0?(ut.setLineWidth(et.wireframeLinewidth*fe()),kt.setMode(H.LINES)):kt.setMode(H.TRIANGLES);else if(tt.isLine){let oe=et.linewidth;oe===void 0&&(oe=1),ut.setLineWidth(oe*fe()),tt.isLineSegments?kt.setMode(H.LINES):tt.isLineLoop?kt.setMode(H.LINE_LOOP):kt.setMode(H.LINE_STRIP)}else tt.isPoints?kt.setMode(H.POINTS):tt.isSprite&&kt.setMode(H.TRIANGLES);if(tt.isBatchedMesh)kt.renderMultiDraw(tt._multiDrawStarts,tt._multiDrawCounts,tt._multiDrawCount);else if(tt.isInstancedMesh)kt.renderInstances(Qe,bt,tt.count);else if(nt.isInstancedBufferGeometry){let oe=nt._maxInstanceCount!==void 0?nt._maxInstanceCount:1/0,Fs=Math.min(nt.instanceCount,oe);kt.renderInstances(Qe,bt,Fs)}else kt.render(Qe,bt)};function Fe(L,Y,nt){L.transparent===!0&&L.side===un&&L.forceSinglePass===!1?(L.side=Tn,L.needsUpdate=!0,Mi(L,Y,nt),L.side=is,L.needsUpdate=!0,Mi(L,Y,nt),L.side=un):Mi(L,Y,nt)}this.compile=function(L,Y,nt=null){nt===null&&(nt=L),_=se.get(nt),_.init(),A.push(_),nt.traverseVisible(function(tt){tt.isLight&&tt.layers.test(Y.layers)&&(_.pushLight(tt),tt.castShadow&&_.pushShadow(tt))}),L!==nt&&L.traverseVisible(function(tt){tt.isLight&&tt.layers.test(Y.layers)&&(_.pushLight(tt),tt.castShadow&&_.pushShadow(tt))}),_.setupLights(M._useLegacyLights);let et=new Set;return L.traverse(function(tt){let Mt=tt.material;if(Mt)if(Array.isArray(Mt))for(let R=0;R<Mt.length;R++){let re=Mt[R];Fe(re,nt,tt),et.add(re)}else Fe(Mt,nt,tt),et.add(Mt)}),A.pop(),_=null,et},this.compileAsync=function(L,Y,nt=null){let et=this.compile(L,Y,nt);return new Promise(tt=>{function Mt(){if(et.forEach(function(R){Ut.get(R).currentProgram.isReady()&&et.delete(R)}),et.size===0){tt(L);return}setTimeout(Mt,10)}ot.get("KHR_parallel_shader_compile")!==null?Mt():setTimeout(Mt,10)})};let ze=null;function cn(L){ze&&ze(L)}function xn(){pn.stop()}function Pe(){pn.start()}let pn=new Uf;pn.setAnimationLoop(cn),typeof self<"u"&&pn.setContext(self),this.setAnimationLoop=function(L){ze=L,ne.setAnimationLoop(L),L===null?pn.stop():pn.start()},ne.addEventListener("sessionstart",xn),ne.addEventListener("sessionend",Pe),this.render=function(L,Y){if(Y!==void 0&&Y.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(N===!0)return;L.matrixWorldAutoUpdate===!0&&L.updateMatrixWorld(),Y.parent===null&&Y.matrixWorldAutoUpdate===!0&&Y.updateMatrixWorld(),ne.enabled===!0&&ne.isPresenting===!0&&(ne.cameraAutoUpdate===!0&&ne.updateCamera(Y),Y=ne.getCamera()),L.isScene===!0&&L.onBeforeRender(M,L,Y,k),_=se.get(L,A.length),_.init(),A.push(_),Ht.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse),rt.setFromProjectionMatrix(Ht),Ot=this.localClippingEnabled,ft=ge.init(this.clippingPlanes,Ot),S=Ct.get(L,g.length),S.init(),g.push(S),Gn(L,Y,0,M.sortObjects),S.finish(),M.sortObjects===!0&&S.sort(dt,st),this.info.render.frame++,ft===!0&&ge.beginShadows();let nt=_.state.shadowsArray;if(mt.render(nt,L,Y),ft===!0&&ge.endShadows(),this.info.autoReset===!0&&this.info.reset(),Ce.render(S,L),_.setupLights(M._useLegacyLights),Y.isArrayCamera){let et=Y.cameras;for(let tt=0,Mt=et.length;tt<Mt;tt++){let R=et[tt];hs(S,L,R,R.viewport)}}else hs(S,L,Y);k!==null&&(P.updateMultisampleRenderTarget(k),P.updateRenderTargetMipmap(k)),L.isScene===!0&&L.onAfterRender(M,L,Y),he.resetDefaultState(),J=-1,T=null,A.pop(),A.length>0?_=A[A.length-1]:_=null,g.pop(),g.length>0?S=g[g.length-1]:S=null};function Gn(L,Y,nt,et){if(L.visible===!1)return;if(L.layers.test(Y.layers)){if(L.isGroup)nt=L.renderOrder;else if(L.isLOD)L.autoUpdate===!0&&L.update(Y);else if(L.isLight)_.pushLight(L),L.castShadow&&_.pushShadow(L);else if(L.isSprite){if(!L.frustumCulled||rt.intersectsSprite(L)){et&&jt.setFromMatrixPosition(L.matrixWorld).applyMatrix4(Ht);let R=_t.update(L),re=L.material;re.visible&&S.push(L,R,re,nt,jt.z,null)}}else if((L.isMesh||L.isLine||L.isPoints)&&(!L.frustumCulled||rt.intersectsObject(L))){let R=_t.update(L),re=L.material;if(et&&(L.boundingSphere!==void 0?(L.boundingSphere===null&&L.computeBoundingSphere(),jt.copy(L.boundingSphere.center)):(R.boundingSphere===null&&R.computeBoundingSphere(),jt.copy(R.boundingSphere.center)),jt.applyMatrix4(L.matrixWorld).applyMatrix4(Ht)),Array.isArray(re)){let ae=R.groups;for(let _e=0,ue=ae.length;_e<ue;_e++){let xe=ae[_e],Qe=re[xe.materialIndex];Qe&&Qe.visible&&S.push(L,R,Qe,nt,jt.z,xe)}}else re.visible&&S.push(L,R,re,nt,jt.z,null)}}let Mt=L.children;for(let R=0,re=Mt.length;R<re;R++)Gn(Mt[R],Y,nt,et)}function hs(L,Y,nt,et){let tt=L.opaque,Mt=L.transmissive,R=L.transparent;_.setupLightsView(nt),ft===!0&&ge.setGlobalState(M.clippingPlanes,nt),Mt.length>0&&za(tt,Mt,Y,nt),et&&ut.viewport(D.copy(et)),tt.length>0&&Ns(tt,Y,nt),Mt.length>0&&Ns(Mt,Y,nt),R.length>0&&Ns(R,Y,nt),ut.buffers.depth.setTest(!0),ut.buffers.depth.setMask(!0),ut.buffers.color.setMask(!0),ut.setPolygonOffset(!1)}function za(L,Y,nt,et){if((nt.isScene===!0?nt.overrideMaterial:null)!==null)return;let Mt=wt.isWebGL2;zt===null&&(zt=new Oi(1,1,{generateMipmaps:!0,type:ot.has("EXT_color_buffer_half_float")?Zr:es,minFilter:Yr,samples:Mt?4:0})),M.getDrawingBufferSize(ce),Mt?zt.setSize(ce.x,ce.y):zt.setSize(la(ce.x),la(ce.y));let R=M.getRenderTarget();M.setRenderTarget(zt),M.getClearColor(yt),X=M.getClearAlpha(),X<1&&M.setClearColor(16777215,.5),M.clear();let re=M.toneMapping;M.toneMapping=ts,Ns(L,nt,et),P.updateMultisampleRenderTarget(zt),P.updateRenderTargetMipmap(zt);let ae=!1;for(let _e=0,ue=Y.length;_e<ue;_e++){let xe=Y[_e],Qe=xe.object,sn=xe.geometry,bt=xe.material,Gt=xe.group;if(bt.side===un&&Qe.layers.test(et.layers)){let kt=bt.side;bt.side=Tn,bt.needsUpdate=!0,us(Qe,nt,et,sn,bt,Gt),bt.side=kt,bt.needsUpdate=!0,ae=!0}}ae===!0&&(P.updateMultisampleRenderTarget(zt),P.updateRenderTargetMipmap(zt)),M.setRenderTarget(R),M.setClearColor(yt,X),M.toneMapping=re}function Ns(L,Y,nt){let et=Y.isScene===!0?Y.overrideMaterial:null;for(let tt=0,Mt=L.length;tt<Mt;tt++){let R=L[tt],re=R.object,ae=R.geometry,_e=et===null?R.material:et,ue=R.group;re.layers.test(nt.layers)&&us(re,Y,nt,ae,_e,ue)}}function us(L,Y,nt,et,tt,Mt){L.onBeforeRender(M,Y,nt,et,tt,Mt),L.modelViewMatrix.multiplyMatrices(nt.matrixWorldInverse,L.matrixWorld),L.normalMatrix.getNormalMatrix(L.modelViewMatrix),tt.onBeforeRender(M,Y,nt,et,L,Mt),tt.transparent===!0&&tt.side===un&&tt.forceSinglePass===!1?(tt.side=Tn,tt.needsUpdate=!0,M.renderBufferDirect(nt,Y,et,tt,L,Mt),tt.side=is,tt.needsUpdate=!0,M.renderBufferDirect(nt,Y,et,tt,L,Mt),tt.side=un):M.renderBufferDirect(nt,Y,et,tt,L,Mt),L.onAfterRender(M,Y,nt,et,tt,Mt)}function Mi(L,Y,nt){Y.isScene!==!0&&(Y=Yt);let et=Ut.get(L),tt=_.state.lights,Mt=_.state.shadowsArray,R=tt.state.version,re=Xt.getParameters(L,tt.state,Mt,Y,nt),ae=Xt.getProgramCacheKey(re),_e=et.programs;et.environment=L.isMeshStandardMaterial?Y.environment:null,et.fog=Y.fog,et.envMap=(L.isMeshStandardMaterial?q:E).get(L.envMap||et.environment),_e===void 0&&(L.addEventListener("dispose",Nt),_e=new Map,et.programs=_e);let ue=_e.get(ae);if(ue!==void 0){if(et.currentProgram===ue&&et.lightsStateVersion===R)return Si(L,re),ue}else re.uniforms=Xt.getUniforms(L),L.onBuild(nt,re,M),L.onBeforeCompile(re,M),ue=Xt.acquireProgram(re,ae),_e.set(ae,ue),et.uniforms=re.uniforms;let xe=et.uniforms;return(!L.isShaderMaterial&&!L.isRawShaderMaterial||L.clipping===!0)&&(xe.clippingPlanes=ge.uniform),Si(L,re),et.needsLights=Vn(L),et.lightsStateVersion=R,et.needsLights&&(xe.ambientLightColor.value=tt.state.ambient,xe.lightProbe.value=tt.state.probe,xe.directionalLights.value=tt.state.directional,xe.directionalLightShadows.value=tt.state.directionalShadow,xe.spotLights.value=tt.state.spot,xe.spotLightShadows.value=tt.state.spotShadow,xe.rectAreaLights.value=tt.state.rectArea,xe.ltc_1.value=tt.state.rectAreaLTC1,xe.ltc_2.value=tt.state.rectAreaLTC2,xe.pointLights.value=tt.state.point,xe.pointLightShadows.value=tt.state.pointShadow,xe.hemisphereLights.value=tt.state.hemi,xe.directionalShadowMap.value=tt.state.directionalShadowMap,xe.directionalShadowMatrix.value=tt.state.directionalShadowMatrix,xe.spotShadowMap.value=tt.state.spotShadowMap,xe.spotLightMatrix.value=tt.state.spotLightMatrix,xe.spotLightMap.value=tt.state.spotLightMap,xe.pointShadowMap.value=tt.state.pointShadowMap,xe.pointShadowMatrix.value=tt.state.pointShadowMatrix),et.currentProgram=ue,et.uniformsList=null,ue}function mo(L){if(L.uniformsList===null){let Y=L.currentProgram.getUniforms();L.uniformsList=ur.seqWithValue(Y.seq,L.uniforms)}return L.uniformsList}function Si(L,Y){let nt=Ut.get(L);nt.outputColorSpace=Y.outputColorSpace,nt.batching=Y.batching,nt.instancing=Y.instancing,nt.instancingColor=Y.instancingColor,nt.skinning=Y.skinning,nt.morphTargets=Y.morphTargets,nt.morphNormals=Y.morphNormals,nt.morphColors=Y.morphColors,nt.morphTargetsCount=Y.morphTargetsCount,nt.numClippingPlanes=Y.numClippingPlanes,nt.numIntersection=Y.numClipIntersection,nt.vertexAlphas=Y.vertexAlphas,nt.vertexTangents=Y.vertexTangents,nt.toneMapping=Y.toneMapping}function ka(L,Y,nt,et,tt){Y.isScene!==!0&&(Y=Yt),P.resetTextureUnits();let Mt=Y.fog,R=et.isMeshStandardMaterial?Y.environment:null,re=k===null?M.outputColorSpace:k.isXRRenderTarget===!0?k.texture.colorSpace:Fi,ae=(et.isMeshStandardMaterial?q:E).get(et.envMap||R),_e=et.vertexColors===!0&&!!nt.attributes.color&&nt.attributes.color.itemSize===4,ue=!!nt.attributes.tangent&&(!!et.normalMap||et.anisotropy>0),xe=!!nt.morphAttributes.position,Qe=!!nt.morphAttributes.normal,sn=!!nt.morphAttributes.color,bt=ts;et.toneMapped&&(k===null||k.isXRRenderTarget===!0)&&(bt=M.toneMapping);let Gt=nt.morphAttributes.position||nt.morphAttributes.normal||nt.morphAttributes.color,kt=Gt!==void 0?Gt.length:0,oe=Ut.get(et),Fs=_.state.lights;if(ft===!0&&(Ot===!0||L!==T)){let Sn=L===T&&et.id===J;ge.setState(et,L,Sn)}let Ue=!1;et.version===oe.__version?(oe.needsLights&&oe.lightsStateVersion!==Fs.state.version||oe.outputColorSpace!==re||tt.isBatchedMesh&&oe.batching===!1||!tt.isBatchedMesh&&oe.batching===!0||tt.isInstancedMesh&&oe.instancing===!1||!tt.isInstancedMesh&&oe.instancing===!0||tt.isSkinnedMesh&&oe.skinning===!1||!tt.isSkinnedMesh&&oe.skinning===!0||tt.isInstancedMesh&&oe.instancingColor===!0&&tt.instanceColor===null||tt.isInstancedMesh&&oe.instancingColor===!1&&tt.instanceColor!==null||oe.envMap!==ae||et.fog===!0&&oe.fog!==Mt||oe.numClippingPlanes!==void 0&&(oe.numClippingPlanes!==ge.numPlanes||oe.numIntersection!==ge.numIntersection)||oe.vertexAlphas!==_e||oe.vertexTangents!==ue||oe.morphTargets!==xe||oe.morphNormals!==Qe||oe.morphColors!==sn||oe.toneMapping!==bt||wt.isWebGL2===!0&&oe.morphTargetsCount!==kt)&&(Ue=!0):(Ue=!0,oe.__version=et.version);let en=oe.currentProgram;Ue===!0&&(en=Mi(et,Y,tt));let ui=!1,Vi=!1,bi=!1,ln=en.getUniforms(),fi=oe.uniforms;if(ut.useProgram(en.program)&&(ui=!0,Vi=!0,bi=!0),et.id!==J&&(J=et.id,Vi=!0),ui||T!==L){ln.setValue(H,"projectionMatrix",L.projectionMatrix),ln.setValue(H,"viewMatrix",L.matrixWorldInverse);let Sn=ln.map.cameraPosition;Sn!==void 0&&Sn.setValue(H,jt.setFromMatrixPosition(L.matrixWorld)),wt.logarithmicDepthBuffer&&ln.setValue(H,"logDepthBufFC",2/(Math.log(L.far+1)/Math.LN2)),(et.isMeshPhongMaterial||et.isMeshToonMaterial||et.isMeshLambertMaterial||et.isMeshBasicMaterial||et.isMeshStandardMaterial||et.isShaderMaterial)&&ln.setValue(H,"isOrthographic",L.isOrthographicCamera===!0),T!==L&&(T=L,Vi=!0,bi=!0)}if(tt.isSkinnedMesh){ln.setOptional(H,tt,"bindMatrix"),ln.setOptional(H,tt,"bindMatrixInverse");let Sn=tt.skeleton;Sn&&(wt.floatVertexTextures?(Sn.boneTexture===null&&Sn.computeBoneTexture(),ln.setValue(H,"boneTexture",Sn.boneTexture,P)):console.warn("THREE.WebGLRenderer: SkinnedMesh can only be used with WebGL 2. With WebGL 1 OES_texture_float and vertex textures support is required."))}tt.isBatchedMesh&&(ln.setOptional(H,tt,"batchingTexture"),ln.setValue(H,"batchingTexture",tt._matricesTexture,P));let ei=nt.morphAttributes;if((ei.position!==void 0||ei.normal!==void 0||ei.color!==void 0&&wt.isWebGL2===!0)&&we.update(tt,nt,en),(Vi||oe.receiveShadow!==tt.receiveShadow)&&(oe.receiveShadow=tt.receiveShadow,ln.setValue(H,"receiveShadow",tt.receiveShadow)),et.isMeshGouraudMaterial&&et.envMap!==null&&(fi.envMap.value=ae,fi.flipEnvMap.value=ae.isCubeTexture&&ae.isRenderTargetTexture===!1?-1:1),Vi&&(ln.setValue(H,"toneMappingExposure",M.toneMappingExposure),oe.needsLights&&Ve(fi,bi),Mt&&et.fog===!0&&Dt.refreshFogUniforms(fi,Mt),Dt.refreshMaterialUniforms(fi,et,it,Q,zt),ur.upload(H,mo(oe),fi,P)),et.isShaderMaterial&&et.uniformsNeedUpdate===!0&&(ur.upload(H,mo(oe),fi,P),et.uniformsNeedUpdate=!1),et.isSpriteMaterial&&ln.setValue(H,"center",tt.center),ln.setValue(H,"modelViewMatrix",tt.modelViewMatrix),ln.setValue(H,"normalMatrix",tt.normalMatrix),ln.setValue(H,"modelMatrix",tt.matrixWorld),et.isShaderMaterial||et.isRawShaderMaterial){let Sn=et.uniformsGroups;for(let Wi=0,Os=Sn.length;Wi<Os;Wi++)if(wt.isWebGL2){let We=Sn[Wi];Le.update(We,en),Le.bind(We,en)}else console.warn("THREE.WebGLRenderer: Uniform Buffer Objects can only be used with WebGL 2.")}return en}function Ve(L,Y){L.ambientLightColor.needsUpdate=Y,L.lightProbe.needsUpdate=Y,L.directionalLights.needsUpdate=Y,L.directionalLightShadows.needsUpdate=Y,L.pointLights.needsUpdate=Y,L.pointLightShadows.needsUpdate=Y,L.spotLights.needsUpdate=Y,L.spotLightShadows.needsUpdate=Y,L.rectAreaLights.needsUpdate=Y,L.hemisphereLights.needsUpdate=Y}function Vn(L){return L.isMeshLambertMaterial||L.isMeshToonMaterial||L.isMeshPhongMaterial||L.isMeshStandardMaterial||L.isShadowMaterial||L.isShaderMaterial&&L.lights===!0}this.getActiveCubeFace=function(){return V},this.getActiveMipmapLevel=function(){return O},this.getRenderTarget=function(){return k},this.setRenderTargetTextures=function(L,Y,nt){Ut.get(L.texture).__webglTexture=Y,Ut.get(L.depthTexture).__webglTexture=nt;let et=Ut.get(L);et.__hasExternalTextures=!0,et.__hasExternalTextures&&(et.__autoAllocateDepthBuffer=nt===void 0,et.__autoAllocateDepthBuffer||ot.has("WEBGL_multisampled_render_to_texture")===!0&&(console.warn("THREE.WebGLRenderer: Render-to-texture extension was disabled because an external texture was provided"),et.__useRenderToTexture=!1))},this.setRenderTargetFramebuffer=function(L,Y){let nt=Ut.get(L);nt.__webglFramebuffer=Y,nt.__useDefaultFramebuffer=Y===void 0},this.setRenderTarget=function(L,Y=0,nt=0){k=L,V=Y,O=nt;let et=!0,tt=null,Mt=!1,R=!1;if(L){let ae=Ut.get(L);ae.__useDefaultFramebuffer!==void 0?(ut.bindFramebuffer(H.FRAMEBUFFER,null),et=!1):ae.__webglFramebuffer===void 0?P.setupRenderTarget(L):ae.__hasExternalTextures&&P.rebindTextures(L,Ut.get(L.texture).__webglTexture,Ut.get(L.depthTexture).__webglTexture);let _e=L.texture;(_e.isData3DTexture||_e.isDataArrayTexture||_e.isCompressedArrayTexture)&&(R=!0);let ue=Ut.get(L).__webglFramebuffer;L.isWebGLCubeRenderTarget?(Array.isArray(ue[Y])?tt=ue[Y][nt]:tt=ue[Y],Mt=!0):wt.isWebGL2&&L.samples>0&&P.useMultisampledRTT(L)===!1?tt=Ut.get(L).__webglMultisampledFramebuffer:Array.isArray(ue)?tt=ue[nt]:tt=ue,D.copy(L.viewport),$.copy(L.scissor),at=L.scissorTest}else D.copy(lt).multiplyScalar(it).floor(),$.copy(ht).multiplyScalar(it).floor(),at=Ft;if(ut.bindFramebuffer(H.FRAMEBUFFER,tt)&&wt.drawBuffers&&et&&ut.drawBuffers(L,tt),ut.viewport(D),ut.scissor($),ut.setScissorTest(at),Mt){let ae=Ut.get(L.texture);H.framebufferTexture2D(H.FRAMEBUFFER,H.COLOR_ATTACHMENT0,H.TEXTURE_CUBE_MAP_POSITIVE_X+Y,ae.__webglTexture,nt)}else if(R){let ae=Ut.get(L.texture),_e=Y||0;H.framebufferTextureLayer(H.FRAMEBUFFER,H.COLOR_ATTACHMENT0,ae.__webglTexture,nt||0,_e)}J=-1},this.readRenderTargetPixels=function(L,Y,nt,et,tt,Mt,R){if(!(L&&L.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let re=Ut.get(L).__webglFramebuffer;if(L.isWebGLCubeRenderTarget&&R!==void 0&&(re=re[R]),re){ut.bindFramebuffer(H.FRAMEBUFFER,re);try{let ae=L.texture,_e=ae.format,ue=ae.type;if(_e!==li&&Vt.convert(_e)!==H.getParameter(H.IMPLEMENTATION_COLOR_READ_FORMAT)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}let xe=ue===Zr&&(ot.has("EXT_color_buffer_half_float")||wt.isWebGL2&&ot.has("EXT_color_buffer_float"));if(ue!==es&&Vt.convert(ue)!==H.getParameter(H.IMPLEMENTATION_COLOR_READ_TYPE)&&!(ue===ji&&(wt.isWebGL2||ot.has("OES_texture_float")||ot.has("WEBGL_color_buffer_float")))&&!xe){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}Y>=0&&Y<=L.width-et&&nt>=0&&nt<=L.height-tt&&H.readPixels(Y,nt,et,tt,Vt.convert(_e),Vt.convert(ue),Mt)}finally{let ae=k!==null?Ut.get(k).__webglFramebuffer:null;ut.bindFramebuffer(H.FRAMEBUFFER,ae)}}},this.copyFramebufferToTexture=function(L,Y,nt=0){let et=Math.pow(2,-nt),tt=Math.floor(Y.image.width*et),Mt=Math.floor(Y.image.height*et);P.setTexture2D(Y,0),H.copyTexSubImage2D(H.TEXTURE_2D,nt,0,0,L.x,L.y,tt,Mt),ut.unbindTexture()},this.copyTextureToTexture=function(L,Y,nt,et=0){let tt=Y.image.width,Mt=Y.image.height,R=Vt.convert(nt.format),re=Vt.convert(nt.type);P.setTexture2D(nt,0),H.pixelStorei(H.UNPACK_FLIP_Y_WEBGL,nt.flipY),H.pixelStorei(H.UNPACK_PREMULTIPLY_ALPHA_WEBGL,nt.premultiplyAlpha),H.pixelStorei(H.UNPACK_ALIGNMENT,nt.unpackAlignment),Y.isDataTexture?H.texSubImage2D(H.TEXTURE_2D,et,L.x,L.y,tt,Mt,R,re,Y.image.data):Y.isCompressedTexture?H.compressedTexSubImage2D(H.TEXTURE_2D,et,L.x,L.y,Y.mipmaps[0].width,Y.mipmaps[0].height,R,Y.mipmaps[0].data):H.texSubImage2D(H.TEXTURE_2D,et,L.x,L.y,R,re,Y.image),et===0&&nt.generateMipmaps&&H.generateMipmap(H.TEXTURE_2D),ut.unbindTexture()},this.copyTextureToTexture3D=function(L,Y,nt,et,tt=0){if(M.isWebGL1Renderer){console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: can only be used with WebGL2.");return}let Mt=L.max.x-L.min.x+1,R=L.max.y-L.min.y+1,re=L.max.z-L.min.z+1,ae=Vt.convert(et.format),_e=Vt.convert(et.type),ue;if(et.isData3DTexture)P.setTexture3D(et,0),ue=H.TEXTURE_3D;else if(et.isDataArrayTexture||et.isCompressedArrayTexture)P.setTexture2DArray(et,0),ue=H.TEXTURE_2D_ARRAY;else{console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: only supports THREE.DataTexture3D and THREE.DataTexture2DArray.");return}H.pixelStorei(H.UNPACK_FLIP_Y_WEBGL,et.flipY),H.pixelStorei(H.UNPACK_PREMULTIPLY_ALPHA_WEBGL,et.premultiplyAlpha),H.pixelStorei(H.UNPACK_ALIGNMENT,et.unpackAlignment);let xe=H.getParameter(H.UNPACK_ROW_LENGTH),Qe=H.getParameter(H.UNPACK_IMAGE_HEIGHT),sn=H.getParameter(H.UNPACK_SKIP_PIXELS),bt=H.getParameter(H.UNPACK_SKIP_ROWS),Gt=H.getParameter(H.UNPACK_SKIP_IMAGES),kt=nt.isCompressedTexture?nt.mipmaps[tt]:nt.image;H.pixelStorei(H.UNPACK_ROW_LENGTH,kt.width),H.pixelStorei(H.UNPACK_IMAGE_HEIGHT,kt.height),H.pixelStorei(H.UNPACK_SKIP_PIXELS,L.min.x),H.pixelStorei(H.UNPACK_SKIP_ROWS,L.min.y),H.pixelStorei(H.UNPACK_SKIP_IMAGES,L.min.z),nt.isDataTexture||nt.isData3DTexture?H.texSubImage3D(ue,tt,Y.x,Y.y,Y.z,Mt,R,re,ae,_e,kt.data):nt.isCompressedArrayTexture?(console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: untested support for compressed srcTexture."),H.compressedTexSubImage3D(ue,tt,Y.x,Y.y,Y.z,Mt,R,re,ae,kt.data)):H.texSubImage3D(ue,tt,Y.x,Y.y,Y.z,Mt,R,re,ae,_e,kt),H.pixelStorei(H.UNPACK_ROW_LENGTH,xe),H.pixelStorei(H.UNPACK_IMAGE_HEIGHT,Qe),H.pixelStorei(H.UNPACK_SKIP_PIXELS,sn),H.pixelStorei(H.UNPACK_SKIP_ROWS,bt),H.pixelStorei(H.UNPACK_SKIP_IMAGES,Gt),tt===0&&et.generateMipmaps&&H.generateMipmap(ue),ut.unbindTexture()},this.initTexture=function(L){L.isCubeTexture?P.setTextureCube(L,0):L.isData3DTexture?P.setTexture3D(L,0):L.isDataArrayTexture||L.isCompressedArrayTexture?P.setTexture2DArray(L,0):P.setTexture2D(L,0),ut.unbindTexture()},this.resetState=function(){V=0,O=0,k=null,ut.reset(),he.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Di}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=t===Ol?"display-p3":"srgb",e.unpackColorSpace=Ge.workingColorSpace===Na?"display-p3":"srgb"}get outputEncoding(){return console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace===an?Es:Af}set outputEncoding(t){console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace=t===Es?an:Fi}get useLegacyLights(){return console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights}set useLegacyLights(t){console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights=t}},ll=class extends to{};ll.prototype.isWebGL1Renderer=!0;var va=class i{constructor(t,e=25e-5){this.isFogExp2=!0,this.name="",this.color=new pe(t),this.density=e}clone(){return new i(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}};var eo=class extends An{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),t.background!==null&&(this.background=t.background.clone()),t.environment!==null&&(this.environment=t.environment.clone()),t.fog!==null&&(this.fog=t.fog.clone()),this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,t.overrideMaterial!==null&&(this.overrideMaterial=t.overrideMaterial.clone()),this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(e.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(e.object.backgroundIntensity=this.backgroundIntensity),e}};var zi=class extends yn{constructor(t,e,n,s=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},ir=new Ne,sf=new Ne,$o=[],rf=new Bi,ux=new Ne,Br=new De,zr=new rs,no=class extends De{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new zi(new Float32Array(n*16),16),this.instanceColor=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<n;s++)this.setMatrixAt(s,ux)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new Bi),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,ir),rf.copy(t.boundingBox).applyMatrix4(ir),this.boundingBox.union(rf)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new rs),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,ir),zr.copy(t.boundingSphere).applyMatrix4(ir),this.boundingSphere.union(zr)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),t.instanceColor!==null&&(this.instanceColor=t.instanceColor.clone()),this.count=t.count,t.boundingBox!==null&&(this.boundingBox=t.boundingBox.clone()),t.boundingSphere!==null&&(this.boundingSphere=t.boundingSphere.clone()),this}getColorAt(t,e){e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){e.fromArray(this.instanceMatrix.array,t*16)}raycast(t,e){let n=this.matrixWorld,s=this.count;if(Br.geometry=this.geometry,Br.material=this.material,Br.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),zr.copy(this.boundingSphere),zr.applyMatrix4(n),t.ray.intersectsSphere(zr)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,ir),sf.multiplyMatrices(n,ir),Br.matrixWorld=sf,Br.raycast(t,$o);for(let a=0,o=$o.length;a<o;a++){let c=$o[a];c.instanceId=r,c.object=this,e.push(c)}$o.length=0}}setColorAt(t,e){this.instanceColor===null&&(this.instanceColor=new zi(new Float32Array(this.instanceMatrix.count*3),3)),e.toArray(this.instanceColor.array,t*3)}setMatrixAt(t,e){e.toArray(this.instanceMatrix.array,t*16)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"})}};var io=class extends yi{constructor(t){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new pe(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.alphaMap=t.alphaMap,this.size=t.size,this.sizeAttenuation=t.sizeAttenuation,this.fog=t.fog,this}},of=new Ne,hl=new Kr,Jo=new rs,Ko=new z,ya=class extends An{constructor(t=new je,e=new io){super(),this.isPoints=!0,this.type="Points",this.geometry=t,this.material=e,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}raycast(t,e){let n=this.geometry,s=this.matrixWorld,r=t.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Jo.copy(n.boundingSphere),Jo.applyMatrix4(s),Jo.radius+=r,t.ray.intersectsSphere(Jo)===!1)return;of.copy(s).invert(),hl.copy(t.ray).applyMatrix4(of);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),c=o*o,l=n.index,f=n.attributes.position;if(l!==null){let p=Math.max(0,a.start),m=Math.min(l.count,a.start+a.count);for(let v=p,S=m;v<S;v++){let _=l.getX(v);Ko.fromBufferAttribute(f,_),af(Ko,_,c,s,t,e,this)}}else{let p=Math.max(0,a.start),m=Math.min(f.count,a.start+a.count);for(let v=p,S=m;v<S;v++)Ko.fromBufferAttribute(f,v),af(Ko,v,c,s,t,e,this)}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function af(i,t,e,n,s,r,a){let o=hl.distanceSqToPoint(i);if(o<e){let c=new z;hl.closestPointToPoint(i,c),c.applyMatrix4(n);let l=s.ray.origin.distanceTo(c);if(l<s.near||l>s.far)return;r.push({distance:l,distanceToRay:Math.sqrt(o),point:c,index:t,face:null,object:a})}}var Ma=class extends Hn{constructor(t,e,n,s,r,a,o,c,l){super(t,e,n,s,r,a,o,c,l),this.isCanvasTexture=!0,this.needsUpdate=!0}},jn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200}getPoint(){return console.warn("THREE.Curve: .getPoint() not implemented."),null}getPointAt(t,e){let n=this.getUtoTmapping(t);return this.getPoint(n,e)}getPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return e}getSpacedPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPointAt(n/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],n,s=this.getPoint(0),r=0;e.push(0);for(let a=1;a<=t;a++)n=this.getPoint(a/t),r+=n.distanceTo(s),e.push(r),s=n;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e){let n=this.getLengths(),s=0,r=n.length,a;e?a=e:a=t*n[r-1];let o=0,c=r-1,l;for(;o<=c;)if(s=Math.floor(o+(c-o)/2),l=n[s]-a,l<0)o=s+1;else if(l>0)c=s-1;else{c=s;break}if(s=c,n[s]===a)return s/(r-1);let u=n[s],p=n[s+1]-u,m=(a-u)/p;return(s+m)/(r-1)}getTangent(t,e){let s=t-1e-4,r=t+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),c=e||(a.isVector2?new St:new z);return c.copy(o).sub(a).normalize(),c}getTangentAt(t,e){let n=this.getUtoTmapping(t);return this.getTangent(n,e)}computeFrenetFrames(t,e){let n=new z,s=[],r=[],a=[],o=new z,c=new Ne;for(let m=0;m<=t;m++){let v=m/t;s[m]=this.getTangentAt(v,new z)}r[0]=new z,a[0]=new z;let l=Number.MAX_VALUE,u=Math.abs(s[0].x),f=Math.abs(s[0].y),p=Math.abs(s[0].z);u<=l&&(l=u,n.set(1,0,0)),f<=l&&(l=f,n.set(0,1,0)),p<=l&&n.set(0,0,1),o.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let m=1;m<=t;m++){if(r[m]=r[m-1].clone(),a[m]=a[m-1].clone(),o.crossVectors(s[m-1],s[m]),o.length()>Number.EPSILON){o.normalize();let v=Math.acos(gn(s[m-1].dot(s[m]),-1,1));r[m].applyMatrix4(c.makeRotationAxis(o,v))}a[m].crossVectors(s[m],r[m])}if(e===!0){let m=Math.acos(gn(r[0].dot(r[t]),-1,1));m/=t,s[0].dot(o.crossVectors(r[0],r[t]))>0&&(m=-m);for(let v=1;v<=t;v++)r[v].applyMatrix4(c.makeRotationAxis(s[v],m*v)),a[v].crossVectors(s[v],r[v])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}toJSON(){let t={metadata:{version:4.6,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}},so=class extends jn{constructor(t=0,e=0,n=1,s=1,r=0,a=Math.PI*2,o=!1,c=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=c}getPoint(t,e){let n=e||new St,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+t*r,c=this.aX+this.xRadius*Math.cos(o),l=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),f=Math.sin(this.aRotation),p=c-this.aX,m=l-this.aY;c=p*u-m*f+this.aX,l=p*f+m*u+this.aY}return n.set(c,l)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},ul=class extends so{constructor(t,e,n,s,r,a){super(t,e,n,n,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function Hl(){let i=0,t=0,e=0,n=0;function s(r,a,o,c){i=r,t=o,e=-3*r+3*a-2*o-c,n=2*r-2*a+o+c}return{initCatmullRom:function(r,a,o,c,l){s(a,o,l*(o-r),l*(c-a))},initNonuniformCatmullRom:function(r,a,o,c,l,u,f){let p=(a-r)/l-(o-r)/(l+u)+(o-a)/u,m=(o-a)/u-(c-a)/(u+f)+(c-o)/f;p*=u,m*=u,s(a,o,p,m)},calc:function(r){let a=r*r,o=a*r;return i+t*r+e*a+n*o}}}var jo=new z,Oc=new Hl,Bc=new Hl,zc=new Hl,fl=class extends jn{constructor(t=[],e=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=n,this.tension=s}getPoint(t,e=new z){let n=e,s=this.points,r=s.length,a=(r-(this.closed?0:1))*t,o=Math.floor(a),c=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:c===0&&o===r-1&&(o=r-2,c=1);let l,u;this.closed||o>0?l=s[(o-1)%r]:(jo.subVectors(s[0],s[1]).add(s[0]),l=jo);let f=s[o%r],p=s[(o+1)%r];if(this.closed||o+2<r?u=s[(o+2)%r]:(jo.subVectors(s[r-1],s[r-2]).add(s[r-1]),u=jo),this.curveType==="centripetal"||this.curveType==="chordal"){let m=this.curveType==="chordal"?.5:.25,v=Math.pow(l.distanceToSquared(f),m),S=Math.pow(f.distanceToSquared(p),m),_=Math.pow(p.distanceToSquared(u),m);S<1e-4&&(S=1),v<1e-4&&(v=S),_<1e-4&&(_=S),Oc.initNonuniformCatmullRom(l.x,f.x,p.x,u.x,v,S,_),Bc.initNonuniformCatmullRom(l.y,f.y,p.y,u.y,v,S,_),zc.initNonuniformCatmullRom(l.z,f.z,p.z,u.z,v,S,_)}else this.curveType==="catmullrom"&&(Oc.initCatmullRom(l.x,f.x,p.x,u.x,this.tension),Bc.initCatmullRom(l.y,f.y,p.y,u.y,this.tension),zc.initCatmullRom(l.z,f.z,p.z,u.z,this.tension));return n.set(Oc.calc(c),Bc.calc(c),zc.calc(c)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(s.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let s=this.points[e];t.points.push(s.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(new z().fromArray(s))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};function cf(i,t,e,n,s){let r=(n-t)*.5,a=(s-e)*.5,o=i*i,c=i*o;return(2*e-2*n+r+a)*c+(-3*e+3*n-2*r-a)*o+r*i+e}function fx(i,t){let e=1-i;return e*e*t}function dx(i,t){return 2*(1-i)*i*t}function px(i,t){return i*i*t}function Xr(i,t,e,n){return fx(i,t)+dx(i,e)+px(i,n)}function mx(i,t){let e=1-i;return e*e*e*t}function gx(i,t){let e=1-i;return 3*e*e*i*t}function _x(i,t){return 3*(1-i)*i*i*t}function xx(i,t){return i*i*i*t}function qr(i,t,e,n,s){return mx(i,t)+gx(i,e)+_x(i,n)+xx(i,s)}var Sa=class extends jn{constructor(t=new St,e=new St,n=new St,s=new St){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=n,this.v3=s}getPoint(t,e=new St){let n=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(qr(t,s.x,r.x,a.x,o.x),qr(t,s.y,r.y,a.y,o.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},dl=class extends jn{constructor(t=new z,e=new z,n=new z,s=new z){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=n,this.v3=s}getPoint(t,e=new z){let n=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(qr(t,s.x,r.x,a.x,o.x),qr(t,s.y,r.y,a.y,o.y),qr(t,s.z,r.z,a.z,o.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},ba=class extends jn{constructor(t=new St,e=new St){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new St){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new St){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},pl=class extends jn{constructor(t=new z,e=new z){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new z){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new z){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Ea=class extends jn{constructor(t=new St,e=new St,n=new St){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new St){let n=e,s=this.v0,r=this.v1,a=this.v2;return n.set(Xr(t,s.x,r.x,a.x),Xr(t,s.y,r.y,a.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},ml=class extends jn{constructor(t=new z,e=new z,n=new z){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new z){let n=e,s=this.v0,r=this.v1,a=this.v2;return n.set(Xr(t,s.x,r.x,a.x),Xr(t,s.y,r.y,a.y),Xr(t,s.z,r.z,a.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},wa=class extends jn{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new St){let n=e,s=this.points,r=(s.length-1)*t,a=Math.floor(r),o=r-a,c=s[a===0?a:a-1],l=s[a],u=s[a>s.length-2?s.length-1:a+1],f=s[a>s.length-3?s.length-1:a+2];return n.set(cf(o,c.x,l.x,u.x,f.x),cf(o,c.y,l.y,u.y,f.y)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let s=this.points[e];t.points.push(s.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(new St().fromArray(s))}return this}},gl=Object.freeze({__proto__:null,ArcCurve:ul,CatmullRomCurve3:fl,CubicBezierCurve:Sa,CubicBezierCurve3:dl,EllipseCurve:so,LineCurve:ba,LineCurve3:pl,QuadraticBezierCurve:Ea,QuadraticBezierCurve3:ml,SplineCurve:wa}),_l=class extends jn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let n=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new gl[n](e,t))}return this}getPoint(t,e){let n=t*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let a=s[r]-n,o=this.curves[r],c=o.getLength(),l=c===0?0:1-a/c;return o.getPointAt(l,e)}r++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let n=0,s=this.curves.length;n<s;n++)e+=this.curves[n].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],n;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?t*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?t*a.points.length:t,c=a.getPoints(o);for(let l=0;l<c.length;l++){let u=c[l];n&&n.equals(u)||(e.push(u),n=u)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let s=t.curves[e];this.curves.push(s.clone())}return this.autoClose=t.autoClose,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,n=this.curves.length;e<n;e++){let s=this.curves[e];t.curves.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let s=t.curves[e];this.curves.push(new gl[s.type]().fromJSON(s))}return this}},As=class extends _l{constructor(t){super(),this.type="Path",this.currentPoint=new St,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,n=t.length;e<n;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let n=new ba(this.currentPoint.clone(),new St(t,e));return this.curves.push(n),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,n,s){let r=new Ea(this.currentPoint.clone(),new St(t,e),new St(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(t,e,n,s,r,a){let o=new Sa(this.currentPoint.clone(),new St(t,e),new St(n,s),new St(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),n=new wa(e);return this.curves.push(n),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,n,s,r,a){let o=this.currentPoint.x,c=this.currentPoint.y;return this.absarc(t+o,e+c,n,s,r,a),this}absarc(t,e,n,s,r,a){return this.absellipse(t,e,n,n,s,r,a),this}ellipse(t,e,n,s,r,a,o,c){let l=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(t+l,e+u,n,s,r,a,o,c),this}absellipse(t,e,n,s,r,a,o,c){let l=new so(t,e,n,s,r,a,o,c);if(this.curves.length>0){let f=l.getPoint(0);f.equals(this.currentPoint)||this.lineTo(f.x,f.y)}this.curves.push(l);let u=l.getPoint(1);return this.currentPoint.copy(u),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},Rs=class i extends je{constructor(t=[new St(0,-.5),new St(.5,0),new St(0,.5)],e=12,n=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:t,segments:e,phiStart:n,phiLength:s},e=Math.floor(e),s=gn(s,0,Math.PI*2);let r=[],a=[],o=[],c=[],l=[],u=1/e,f=new z,p=new St,m=new z,v=new z,S=new z,_=0,g=0;for(let A=0;A<=t.length-1;A++)switch(A){case 0:_=t[A+1].x-t[A].x,g=t[A+1].y-t[A].y,m.x=g*1,m.y=-_,m.z=g*0,S.copy(m),m.normalize(),c.push(m.x,m.y,m.z);break;case t.length-1:c.push(S.x,S.y,S.z);break;default:_=t[A+1].x-t[A].x,g=t[A+1].y-t[A].y,m.x=g*1,m.y=-_,m.z=g*0,v.copy(m),m.x+=S.x,m.y+=S.y,m.z+=S.z,m.normalize(),c.push(m.x,m.y,m.z),S.copy(v)}for(let A=0;A<=e;A++){let M=n+A*u*s,N=Math.sin(M),V=Math.cos(M);for(let O=0;O<=t.length-1;O++){f.x=t[O].x*N,f.y=t[O].y,f.z=t[O].x*V,a.push(f.x,f.y,f.z),p.x=A/e,p.y=O/(t.length-1),o.push(p.x,p.y);let k=c[3*O+0]*N,J=c[3*O+1],T=c[3*O+0]*V;l.push(k,J,T)}}for(let A=0;A<e;A++)for(let M=0;M<t.length-1;M++){let N=M+A*t.length,V=N,O=N+t.length,k=N+t.length+1,J=N+1;r.push(V,O,J),r.push(k,J,O)}this.setIndex(r),this.setAttribute("position",new me(a,3)),this.setAttribute("uv",new me(o,2)),this.setAttribute("normal",new me(l,3))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.points,t.segments,t.phiStart,t.phiLength)}},Cs=class i extends Rs{constructor(t=1,e=1,n=4,s=8){let r=new As;r.absarc(0,-e/2,t,Math.PI*1.5,0),r.absarc(0,e/2,t,0,Math.PI*.5),super(r.getPoints(n),s),this.type="CapsuleGeometry",this.parameters={radius:t,length:e,capSegments:n,radialSegments:s}}static fromJSON(t){return new i(t.radius,t.length,t.capSegments,t.radialSegments)}},xr=class i extends je{constructor(t=1,e=32,n=0,s=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:s},e=Math.max(3,e);let r=[],a=[],o=[],c=[],l=new z,u=new St;a.push(0,0,0),o.push(0,0,1),c.push(.5,.5);for(let f=0,p=3;f<=e;f++,p+=3){let m=n+f/e*s;l.x=t*Math.cos(m),l.y=t*Math.sin(m),a.push(l.x,l.y,l.z),o.push(0,0,1),u.x=(a[p]/t+1)/2,u.y=(a[p+1]/t+1)/2,c.push(u.x,u.y)}for(let f=1;f<=e;f++)r.push(f,f+1,0);this.setIndex(r),this.setAttribute("position",new me(a,3)),this.setAttribute("normal",new me(o,3)),this.setAttribute("uv",new me(c,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.segments,t.thetaStart,t.thetaLength)}},nn=class i extends je{constructor(t=1,e=1,n=1,s=32,r=1,a=!1,o=0,c=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:c};let l=this;s=Math.floor(s),r=Math.floor(r);let u=[],f=[],p=[],m=[],v=0,S=[],_=n/2,g=0;A(),a===!1&&(t>0&&M(!0),e>0&&M(!1)),this.setIndex(u),this.setAttribute("position",new me(f,3)),this.setAttribute("normal",new me(p,3)),this.setAttribute("uv",new me(m,2));function A(){let N=new z,V=new z,O=0,k=(e-t)/n;for(let J=0;J<=r;J++){let T=[],D=J/r,$=D*(e-t)+t;for(let at=0;at<=s;at++){let yt=at/s,X=yt*c+o,K=Math.sin(X),Q=Math.cos(X);V.x=$*K,V.y=-D*n+_,V.z=$*Q,f.push(V.x,V.y,V.z),N.set(K,k,Q).normalize(),p.push(N.x,N.y,N.z),m.push(yt,1-D),T.push(v++)}S.push(T)}for(let J=0;J<s;J++)for(let T=0;T<r;T++){let D=S[T][J],$=S[T+1][J],at=S[T+1][J+1],yt=S[T][J+1];u.push(D,$,yt),u.push($,at,yt),O+=6}l.addGroup(g,O,0),g+=O}function M(N){let V=v,O=new St,k=new z,J=0,T=N===!0?t:e,D=N===!0?1:-1;for(let at=1;at<=s;at++)f.push(0,_*D,0),p.push(0,D,0),m.push(.5,.5),v++;let $=v;for(let at=0;at<=s;at++){let X=at/s*c+o,K=Math.cos(X),Q=Math.sin(X);k.x=T*Q,k.y=_*D,k.z=T*K,f.push(k.x,k.y,k.z),p.push(0,D,0),O.x=K*.5+.5,O.y=Q*.5*D+.5,m.push(O.x,O.y),v++}for(let at=0;at<s;at++){let yt=V+at,X=$+at;N===!0?u.push(X,X+1,yt):u.push(X+1,X,yt),J+=3}l.addGroup(g,J,N===!0?1:2),g+=J}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},vr=class i extends nn{constructor(t=1,e=1,n=32,s=1,r=!1,a=0,o=Math.PI*2){super(0,t,e,n,s,r,a,o),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:a,thetaLength:o}}static fromJSON(t){return new i(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},ro=class i extends je{constructor(t=[],e=[],n=1,s=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:t,indices:e,radius:n,detail:s};let r=[],a=[];o(s),l(n),u(),this.setAttribute("position",new me(r,3)),this.setAttribute("normal",new me(r.slice(),3)),this.setAttribute("uv",new me(a,2)),s===0?this.computeVertexNormals():this.normalizeNormals();function o(A){let M=new z,N=new z,V=new z;for(let O=0;O<e.length;O+=3)m(e[O+0],M),m(e[O+1],N),m(e[O+2],V),c(M,N,V,A)}function c(A,M,N,V){let O=V+1,k=[];for(let J=0;J<=O;J++){k[J]=[];let T=A.clone().lerp(N,J/O),D=M.clone().lerp(N,J/O),$=O-J;for(let at=0;at<=$;at++)at===0&&J===O?k[J][at]=T:k[J][at]=T.clone().lerp(D,at/$)}for(let J=0;J<O;J++)for(let T=0;T<2*(O-J)-1;T++){let D=Math.floor(T/2);T%2===0?(p(k[J][D+1]),p(k[J+1][D]),p(k[J][D])):(p(k[J][D+1]),p(k[J+1][D+1]),p(k[J+1][D]))}}function l(A){let M=new z;for(let N=0;N<r.length;N+=3)M.x=r[N+0],M.y=r[N+1],M.z=r[N+2],M.normalize().multiplyScalar(A),r[N+0]=M.x,r[N+1]=M.y,r[N+2]=M.z}function u(){let A=new z;for(let M=0;M<r.length;M+=3){A.x=r[M+0],A.y=r[M+1],A.z=r[M+2];let N=_(A)/2/Math.PI+.5,V=g(A)/Math.PI+.5;a.push(N,1-V)}v(),f()}function f(){for(let A=0;A<a.length;A+=6){let M=a[A+0],N=a[A+2],V=a[A+4],O=Math.max(M,N,V),k=Math.min(M,N,V);O>.9&&k<.1&&(M<.2&&(a[A+0]+=1),N<.2&&(a[A+2]+=1),V<.2&&(a[A+4]+=1))}}function p(A){r.push(A.x,A.y,A.z)}function m(A,M){let N=A*3;M.x=t[N+0],M.y=t[N+1],M.z=t[N+2]}function v(){let A=new z,M=new z,N=new z,V=new z,O=new St,k=new St,J=new St;for(let T=0,D=0;T<r.length;T+=9,D+=6){A.set(r[T+0],r[T+1],r[T+2]),M.set(r[T+3],r[T+4],r[T+5]),N.set(r[T+6],r[T+7],r[T+8]),O.set(a[D+0],a[D+1]),k.set(a[D+2],a[D+3]),J.set(a[D+4],a[D+5]),V.copy(A).add(M).add(N).divideScalar(3);let $=_(V);S(O,D+0,A,$),S(k,D+2,M,$),S(J,D+4,N,$)}}function S(A,M,N,V){V<0&&A.x===1&&(a[M]=A.x-1),N.x===0&&N.z===0&&(a[M]=V/2/Math.PI+.5)}function _(A){return Math.atan2(A.z,-A.x)}function g(A){return Math.atan2(-A.y,Math.sqrt(A.x*A.x+A.z*A.z))}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.vertices,t.indices,t.radius,t.details)}},oo=class i extends ro{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,s=1/n,r=[-1,-1,-1,-1,-1,1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,1,1,1,-1,1,1,1,0,-s,-n,0,-s,n,0,s,-n,0,s,n,-s,-n,0,-s,n,0,s,-n,0,s,n,0,-n,0,-s,n,0,-s,-n,0,s,n,0,s],a=[3,11,7,3,7,15,3,15,13,7,19,17,7,17,6,7,6,15,17,4,8,17,8,10,17,10,6,8,0,16,8,16,2,8,2,10,0,12,1,0,1,18,0,18,16,6,10,2,6,2,13,6,13,15,2,16,18,2,18,3,2,3,13,18,1,9,18,9,11,18,11,3,4,14,12,4,12,0,4,0,8,11,9,5,11,5,19,11,19,7,19,5,14,19,14,4,19,4,17,1,12,14,1,14,5,1,5,9];super(r,a,t,e),this.type="DodecahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}};var Qn=class extends As{constructor(t){super(t),this.uuid=Us(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let n=0,s=this.holes.length;n<s;n++)e[n]=this.holes[n].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let s=t.holes[e];this.holes.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,n=this.holes.length;e<n;e++){let s=this.holes[e];t.holes.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let s=t.holes[e];this.holes.push(new As().fromJSON(s))}return this}},vx={triangulate:function(i,t,e=2){let n=t&&t.length,s=n?t[0]*e:i.length,r=zf(i,0,s,e,!0),a=[];if(!r||r.next===r.prev)return a;let o,c,l,u,f,p,m;if(n&&(r=Ex(i,t,r,e)),i.length>80*e){o=l=i[0],c=u=i[1];for(let v=e;v<s;v+=e)f=i[v],p=i[v+1],f<o&&(o=f),p<c&&(c=p),f>l&&(l=f),p>u&&(u=p);m=Math.max(l-o,u-c),m=m!==0?32767/m:0}return ao(r,a,e,o,c,m,0),a}};function zf(i,t,e,n,s){let r,a;if(s===Nx(i,t,e,n)>0)for(r=t;r<e;r+=n)a=lf(r,i[r],i[r+1],a);else for(r=e-n;r>=t;r-=n)a=lf(r,i[r],i[r+1],a);return a&&Oa(a,a.next)&&(lo(a),a=a.next),a}function Ps(i,t){if(!i)return i;t||(t=i);let e=i,n;do if(n=!1,!e.steiner&&(Oa(e,e.next)||tn(e.prev,e,e.next)===0)){if(lo(e),e=t=e.prev,e===e.next)break;n=!0}else e=e.next;while(n||e!==t);return t}function ao(i,t,e,n,s,r,a){if(!i)return;!a&&r&&Cx(i,n,s,r);let o=i,c,l;for(;i.prev!==i.next;){if(c=i.prev,l=i.next,r?Mx(i,n,s,r):yx(i)){t.push(c.i/e|0),t.push(i.i/e|0),t.push(l.i/e|0),lo(i),i=l.next,o=l.next;continue}if(i=l,i===o){a?a===1?(i=Sx(Ps(i),t,e),ao(i,t,e,n,s,r,2)):a===2&&bx(i,t,e,n,s,r):ao(Ps(i),t,e,n,s,r,1);break}}}function yx(i){let t=i.prev,e=i,n=i.next;if(tn(t,e,n)>=0)return!1;let s=t.x,r=e.x,a=n.x,o=t.y,c=e.y,l=n.y,u=s<r?s<a?s:a:r<a?r:a,f=o<c?o<l?o:l:c<l?c:l,p=s>r?s>a?s:a:r>a?r:a,m=o>c?o>l?o:l:c>l?c:l,v=n.next;for(;v!==t;){if(v.x>=u&&v.x<=p&&v.y>=f&&v.y<=m&&cr(s,o,r,c,a,l,v.x,v.y)&&tn(v.prev,v,v.next)>=0)return!1;v=v.next}return!0}function Mx(i,t,e,n){let s=i.prev,r=i,a=i.next;if(tn(s,r,a)>=0)return!1;let o=s.x,c=r.x,l=a.x,u=s.y,f=r.y,p=a.y,m=o<c?o<l?o:l:c<l?c:l,v=u<f?u<p?u:p:f<p?f:p,S=o>c?o>l?o:l:c>l?c:l,_=u>f?u>p?u:p:f>p?f:p,g=xl(m,v,t,e,n),A=xl(S,_,t,e,n),M=i.prevZ,N=i.nextZ;for(;M&&M.z>=g&&N&&N.z<=A;){if(M.x>=m&&M.x<=S&&M.y>=v&&M.y<=_&&M!==s&&M!==a&&cr(o,u,c,f,l,p,M.x,M.y)&&tn(M.prev,M,M.next)>=0||(M=M.prevZ,N.x>=m&&N.x<=S&&N.y>=v&&N.y<=_&&N!==s&&N!==a&&cr(o,u,c,f,l,p,N.x,N.y)&&tn(N.prev,N,N.next)>=0))return!1;N=N.nextZ}for(;M&&M.z>=g;){if(M.x>=m&&M.x<=S&&M.y>=v&&M.y<=_&&M!==s&&M!==a&&cr(o,u,c,f,l,p,M.x,M.y)&&tn(M.prev,M,M.next)>=0)return!1;M=M.prevZ}for(;N&&N.z<=A;){if(N.x>=m&&N.x<=S&&N.y>=v&&N.y<=_&&N!==s&&N!==a&&cr(o,u,c,f,l,p,N.x,N.y)&&tn(N.prev,N,N.next)>=0)return!1;N=N.nextZ}return!0}function Sx(i,t,e){let n=i;do{let s=n.prev,r=n.next.next;!Oa(s,r)&&kf(s,n,n.next,r)&&co(s,r)&&co(r,s)&&(t.push(s.i/e|0),t.push(n.i/e|0),t.push(r.i/e|0),lo(n),lo(n.next),n=i=r),n=n.next}while(n!==i);return Ps(n)}function bx(i,t,e,n,s,r){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Lx(a,o)){let c=Hf(a,o);a=Ps(a,a.next),c=Ps(c,c.next),ao(a,t,e,n,s,r,0),ao(c,t,e,n,s,r,0);return}o=o.next}a=a.next}while(a!==i)}function Ex(i,t,e,n){let s=[],r,a,o,c,l;for(r=0,a=t.length;r<a;r++)o=t[r]*n,c=r<a-1?t[r+1]*n:i.length,l=zf(i,o,c,n,!1),l===l.next&&(l.steiner=!0),s.push(Ix(l));for(s.sort(wx),r=0;r<s.length;r++)e=Tx(s[r],e);return e}function wx(i,t){return i.x-t.x}function Tx(i,t){let e=Ax(i,t);if(!e)return t;let n=Hf(e,i);return Ps(n,n.next),Ps(e,e.next)}function Ax(i,t){let e=t,n=-1/0,s,r=i.x,a=i.y;do{if(a<=e.y&&a>=e.next.y&&e.next.y!==e.y){let p=e.x+(a-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(p<=r&&p>n&&(n=p,s=e.x<e.next.x?e:e.next,p===r))return s}e=e.next}while(e!==t);if(!s)return null;let o=s,c=s.x,l=s.y,u=1/0,f;e=s;do r>=e.x&&e.x>=c&&r!==e.x&&cr(a<l?r:n,a,c,l,a<l?n:r,a,e.x,e.y)&&(f=Math.abs(a-e.y)/(r-e.x),co(e,i)&&(f<u||f===u&&(e.x>s.x||e.x===s.x&&Rx(s,e)))&&(s=e,u=f)),e=e.next;while(e!==o);return s}function Rx(i,t){return tn(i.prev,i,t.prev)<0&&tn(t.next,i,i.next)<0}function Cx(i,t,e,n){let s=i;do s.z===0&&(s.z=xl(s.x,s.y,t,e,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,Px(s)}function Px(i){let t,e,n,s,r,a,o,c,l=1;do{for(e=i,i=null,r=null,a=0;e;){for(a++,n=e,o=0,t=0;t<l&&(o++,n=n.nextZ,!!n);t++);for(c=l;o>0||c>0&&n;)o!==0&&(c===0||!n||e.z<=n.z)?(s=e,e=e.nextZ,o--):(s=n,n=n.nextZ,c--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;e=n}r.nextZ=null,l*=2}while(a>1);return i}function xl(i,t,e,n,s){return i=(i-e)*s|0,t=(t-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,i|t<<1}function Ix(i){let t=i,e=i;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==i);return e}function cr(i,t,e,n,s,r,a,o){return(s-a)*(t-o)>=(i-a)*(r-o)&&(i-a)*(n-o)>=(e-a)*(t-o)&&(e-a)*(r-o)>=(s-a)*(n-o)}function Lx(i,t){return i.next.i!==t.i&&i.prev.i!==t.i&&!Ux(i,t)&&(co(i,t)&&co(t,i)&&Dx(i,t)&&(tn(i.prev,i,t.prev)||tn(i,t.prev,t))||Oa(i,t)&&tn(i.prev,i,i.next)>0&&tn(t.prev,t,t.next)>0)}function tn(i,t,e){return(t.y-i.y)*(e.x-t.x)-(t.x-i.x)*(e.y-t.y)}function Oa(i,t){return i.x===t.x&&i.y===t.y}function kf(i,t,e,n){let s=ta(tn(i,t,e)),r=ta(tn(i,t,n)),a=ta(tn(e,n,i)),o=ta(tn(e,n,t));return!!(s!==r&&a!==o||s===0&&Qo(i,e,t)||r===0&&Qo(i,n,t)||a===0&&Qo(e,i,n)||o===0&&Qo(e,t,n))}function Qo(i,t,e){return t.x<=Math.max(i.x,e.x)&&t.x>=Math.min(i.x,e.x)&&t.y<=Math.max(i.y,e.y)&&t.y>=Math.min(i.y,e.y)}function ta(i){return i>0?1:i<0?-1:0}function Ux(i,t){let e=i;do{if(e.i!==i.i&&e.next.i!==i.i&&e.i!==t.i&&e.next.i!==t.i&&kf(e,e.next,i,t))return!0;e=e.next}while(e!==i);return!1}function co(i,t){return tn(i.prev,i,i.next)<0?tn(i,t,i.next)>=0&&tn(i,i.prev,t)>=0:tn(i,t,i.prev)<0||tn(i,i.next,t)<0}function Dx(i,t){let e=i,n=!1,s=(i.x+t.x)/2,r=(i.y+t.y)/2;do e.y>r!=e.next.y>r&&e.next.y!==e.y&&s<(e.next.x-e.x)*(r-e.y)/(e.next.y-e.y)+e.x&&(n=!n),e=e.next;while(e!==i);return n}function Hf(i,t){let e=new vl(i.i,i.x,i.y),n=new vl(t.i,t.x,t.y),s=i.next,r=t.prev;return i.next=t,t.prev=i,e.next=s,s.prev=e,n.next=e,e.prev=n,r.next=n,n.prev=r,n}function lf(i,t,e,n){let s=new vl(i,t,e);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function lo(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function vl(i,t,e){this.i=i,this.x=t,this.y=e,this.prev=null,this.next=null,this.z=0,this.prevZ=null,this.nextZ=null,this.steiner=!1}function Nx(i,t,e,n){let s=0;for(let r=t,a=e-n;r<e;r+=n)s+=(i[a]-i[r])*(i[r+1]+i[a+1]),a=r;return s}var ns=class i{static area(t){let e=t.length,n=0;for(let s=e-1,r=0;r<e;s=r++)n+=t[s].x*t[r].y-t[r].x*t[s].y;return n*.5}static isClockWise(t){return i.area(t)<0}static triangulateShape(t,e){let n=[],s=[],r=[];hf(t),uf(n,t);let a=t.length;e.forEach(hf);for(let c=0;c<e.length;c++)s.push(a),a+=e[c].length,uf(n,e[c]);let o=vx.triangulate(n,s);for(let c=0;c<o.length;c+=3)r.push(o.slice(c,c+3));return r}};function hf(i){let t=i.length;t>2&&i[t-1].equals(i[0])&&i.pop()}function uf(i,t){for(let e=0;e<t.length;e++)i.push(t[e].x),i.push(t[e].y)}var ki=class i extends je{constructor(t=new Qn([new St(.5,.5),new St(-.5,.5),new St(-.5,-.5),new St(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let n=this,s=[],r=[];for(let o=0,c=t.length;o<c;o++){let l=t[o];a(l)}this.setAttribute("position",new me(s,3)),this.setAttribute("uv",new me(r,2)),this.computeVertexNormals();function a(o){let c=[],l=e.curveSegments!==void 0?e.curveSegments:12,u=e.steps!==void 0?e.steps:1,f=e.depth!==void 0?e.depth:1,p=e.bevelEnabled!==void 0?e.bevelEnabled:!0,m=e.bevelThickness!==void 0?e.bevelThickness:.2,v=e.bevelSize!==void 0?e.bevelSize:m-.1,S=e.bevelOffset!==void 0?e.bevelOffset:0,_=e.bevelSegments!==void 0?e.bevelSegments:3,g=e.extrudePath,A=e.UVGenerator!==void 0?e.UVGenerator:Fx,M,N=!1,V,O,k,J;g&&(M=g.getSpacedPoints(u),N=!0,p=!1,V=g.computeFrenetFrames(u,!1),O=new z,k=new z,J=new z),p||(_=0,m=0,v=0,S=0);let T=o.extractPoints(l),D=T.shape,$=T.holes;if(!ns.isClockWise(D)){D=D.reverse();for(let H=0,Rt=$.length;H<Rt;H++){let ot=$[H];ns.isClockWise(ot)&&($[H]=ot.reverse())}}let yt=ns.triangulateShape(D,$),X=D;for(let H=0,Rt=$.length;H<Rt;H++){let ot=$[H];D=D.concat(ot)}function K(H,Rt,ot){return Rt||console.error("THREE.ExtrudeGeometry: vec does not exist"),H.clone().addScaledVector(Rt,ot)}let Q=D.length,it=yt.length;function dt(H,Rt,ot){let wt,ut,Jt,Ut=H.x-Rt.x,P=H.y-Rt.y,E=ot.x-H.x,q=ot.y-H.y,xt=Ut*Ut+P*P,gt=Ut*q-P*E;if(Math.abs(gt)>Number.EPSILON){let _t=Math.sqrt(xt),Xt=Math.sqrt(E*E+q*q),Dt=Rt.x-P/_t,Ct=Rt.y+Ut/_t,se=ot.x-q/Xt,ge=ot.y+E/Xt,mt=((se-Dt)*q-(ge-Ct)*E)/(Ut*q-P*E);wt=Dt+Ut*mt-H.x,ut=Ct+P*mt-H.y;let Ce=wt*wt+ut*ut;if(Ce<=2)return new St(wt,ut);Jt=Math.sqrt(Ce/2)}else{let _t=!1;Ut>Number.EPSILON?E>Number.EPSILON&&(_t=!0):Ut<-Number.EPSILON?E<-Number.EPSILON&&(_t=!0):Math.sign(P)===Math.sign(q)&&(_t=!0),_t?(wt=-P,ut=Ut,Jt=Math.sqrt(xt)):(wt=Ut,ut=P,Jt=Math.sqrt(xt/2))}return new St(wt/Jt,ut/Jt)}let st=[];for(let H=0,Rt=X.length,ot=Rt-1,wt=H+1;H<Rt;H++,ot++,wt++)ot===Rt&&(ot=0),wt===Rt&&(wt=0),st[H]=dt(X[H],X[ot],X[wt]);let lt=[],ht,Ft=st.concat();for(let H=0,Rt=$.length;H<Rt;H++){let ot=$[H];ht=[];for(let wt=0,ut=ot.length,Jt=ut-1,Ut=wt+1;wt<ut;wt++,Jt++,Ut++)Jt===ut&&(Jt=0),Ut===ut&&(Ut=0),ht[wt]=dt(ot[wt],ot[Jt],ot[Ut]);lt.push(ht),Ft=Ft.concat(ht)}for(let H=0;H<_;H++){let Rt=H/_,ot=m*Math.cos(Rt*Math.PI/2),wt=v*Math.sin(Rt*Math.PI/2)+S;for(let ut=0,Jt=X.length;ut<Jt;ut++){let Ut=K(X[ut],st[ut],wt);Ht(Ut.x,Ut.y,-ot)}for(let ut=0,Jt=$.length;ut<Jt;ut++){let Ut=$[ut];ht=lt[ut];for(let P=0,E=Ut.length;P<E;P++){let q=K(Ut[P],ht[P],wt);Ht(q.x,q.y,-ot)}}}let rt=v+S;for(let H=0;H<Q;H++){let Rt=p?K(D[H],Ft[H],rt):D[H];N?(k.copy(V.normals[0]).multiplyScalar(Rt.x),O.copy(V.binormals[0]).multiplyScalar(Rt.y),J.copy(M[0]).add(k).add(O),Ht(J.x,J.y,J.z)):Ht(Rt.x,Rt.y,0)}for(let H=1;H<=u;H++)for(let Rt=0;Rt<Q;Rt++){let ot=p?K(D[Rt],Ft[Rt],rt):D[Rt];N?(k.copy(V.normals[H]).multiplyScalar(ot.x),O.copy(V.binormals[H]).multiplyScalar(ot.y),J.copy(M[H]).add(k).add(O),Ht(J.x,J.y,J.z)):Ht(ot.x,ot.y,f/u*H)}for(let H=_-1;H>=0;H--){let Rt=H/_,ot=m*Math.cos(Rt*Math.PI/2),wt=v*Math.sin(Rt*Math.PI/2)+S;for(let ut=0,Jt=X.length;ut<Jt;ut++){let Ut=K(X[ut],st[ut],wt);Ht(Ut.x,Ut.y,f+ot)}for(let ut=0,Jt=$.length;ut<Jt;ut++){let Ut=$[ut];ht=lt[ut];for(let P=0,E=Ut.length;P<E;P++){let q=K(Ut[P],ht[P],wt);N?Ht(q.x,q.y+M[u-1].y,M[u-1].x+ot):Ht(q.x,q.y,f+ot)}}}ft(),Ot();function ft(){let H=s.length/3;if(p){let Rt=0,ot=Q*Rt;for(let wt=0;wt<it;wt++){let ut=yt[wt];ce(ut[2]+ot,ut[1]+ot,ut[0]+ot)}Rt=u+_*2,ot=Q*Rt;for(let wt=0;wt<it;wt++){let ut=yt[wt];ce(ut[0]+ot,ut[1]+ot,ut[2]+ot)}}else{for(let Rt=0;Rt<it;Rt++){let ot=yt[Rt];ce(ot[2],ot[1],ot[0])}for(let Rt=0;Rt<it;Rt++){let ot=yt[Rt];ce(ot[0]+Q*u,ot[1]+Q*u,ot[2]+Q*u)}}n.addGroup(H,s.length/3-H,0)}function Ot(){let H=s.length/3,Rt=0;zt(X,Rt),Rt+=X.length;for(let ot=0,wt=$.length;ot<wt;ot++){let ut=$[ot];zt(ut,Rt),Rt+=ut.length}n.addGroup(H,s.length/3-H,1)}function zt(H,Rt){let ot=H.length;for(;--ot>=0;){let wt=ot,ut=ot-1;ut<0&&(ut=H.length-1);for(let Jt=0,Ut=u+_*2;Jt<Ut;Jt++){let P=Q*Jt,E=Q*(Jt+1),q=Rt+wt+P,xt=Rt+ut+P,gt=Rt+ut+E,_t=Rt+wt+E;jt(q,xt,gt,_t)}}}function Ht(H,Rt,ot){c.push(H),c.push(Rt),c.push(ot)}function ce(H,Rt,ot){Yt(H),Yt(Rt),Yt(ot);let wt=s.length/3,ut=A.generateTopUV(n,s,wt-3,wt-2,wt-1);fe(ut[0]),fe(ut[1]),fe(ut[2])}function jt(H,Rt,ot,wt){Yt(H),Yt(Rt),Yt(wt),Yt(Rt),Yt(ot),Yt(wt);let ut=s.length/3,Jt=A.generateSideWallUV(n,s,ut-6,ut-3,ut-2,ut-1);fe(Jt[0]),fe(Jt[1]),fe(Jt[3]),fe(Jt[1]),fe(Jt[2]),fe(Jt[3])}function Yt(H){s.push(c[H*3+0]),s.push(c[H*3+1]),s.push(c[H*3+2])}function fe(H){r.push(H.x),r.push(H.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,n=this.parameters.options;return Ox(e,n,t)}static fromJSON(t,e){let n=[];for(let r=0,a=t.shapes.length;r<a;r++){let o=e[t.shapes[r]];n.push(o)}let s=t.options.extrudePath;return s!==void 0&&(t.options.extrudePath=new gl[s.type]().fromJSON(s)),new i(n,t.options)}},Fx={generateTopUV:function(i,t,e,n,s){let r=t[e*3],a=t[e*3+1],o=t[n*3],c=t[n*3+1],l=t[s*3],u=t[s*3+1];return[new St(r,a),new St(o,c),new St(l,u)]},generateSideWallUV:function(i,t,e,n,s,r){let a=t[e*3],o=t[e*3+1],c=t[e*3+2],l=t[n*3],u=t[n*3+1],f=t[n*3+2],p=t[s*3],m=t[s*3+1],v=t[s*3+2],S=t[r*3],_=t[r*3+1],g=t[r*3+2];return Math.abs(o-u)<Math.abs(a-l)?[new St(a,1-c),new St(l,1-f),new St(p,1-v),new St(S,1-g)]:[new St(o,1-c),new St(u,1-f),new St(m,1-v),new St(_,1-g)]}};function Ox(i,t,e){if(e.shapes=[],Array.isArray(i))for(let n=0,s=i.length;n<s;n++){let r=i[n];e.shapes.push(r.uuid)}else e.shapes.push(i.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}var Ta=class i extends ro{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,s=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(s,r,t,e),this.type="IcosahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}},Aa=class i extends ro{constructor(t=1,e=0){let n=[1,0,0,-1,0,0,0,1,0,0,-1,0,0,0,1,0,0,-1],s=[0,2,4,0,4,3,0,3,5,0,5,2,1,2,5,1,5,3,1,3,4,1,4,2];super(n,s,t,e),this.type="OctahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}};var Ra=class i extends je{constructor(t=new Qn([new St(0,.5),new St(-.5,-.5),new St(.5,-.5)]),e=12){super(),this.type="ShapeGeometry",this.parameters={shapes:t,curveSegments:e};let n=[],s=[],r=[],a=[],o=0,c=0;if(Array.isArray(t)===!1)l(t);else for(let u=0;u<t.length;u++)l(t[u]),this.addGroup(o,c,u),o+=c,c=0;this.setIndex(n),this.setAttribute("position",new me(s,3)),this.setAttribute("normal",new me(r,3)),this.setAttribute("uv",new me(a,2));function l(u){let f=s.length/3,p=u.extractPoints(e),m=p.shape,v=p.holes;ns.isClockWise(m)===!1&&(m=m.reverse());for(let _=0,g=v.length;_<g;_++){let A=v[_];ns.isClockWise(A)===!0&&(v[_]=A.reverse())}let S=ns.triangulateShape(m,v);for(let _=0,g=v.length;_<g;_++){let A=v[_];m=m.concat(A)}for(let _=0,g=m.length;_<g;_++){let A=m[_];s.push(A.x,A.y,0),r.push(0,0,1),a.push(A.x,A.y)}for(let _=0,g=S.length;_<g;_++){let A=S[_],M=A[0]+f,N=A[1]+f,V=A[2]+f;n.push(M,N,V),c+=3}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes;return Bx(e,t)}static fromJSON(t,e){let n=[];for(let s=0,r=t.shapes.length;s<r;s++){let a=e[t.shapes[s]];n.push(a)}return new i(n,t.curveSegments)}};function Bx(i,t){if(t.shapes=[],Array.isArray(i))for(let e=0,n=i.length;e<n;e++){let s=i[e];t.shapes.push(s.uuid)}else t.shapes.push(i.uuid);return t}var Rn=class i extends je{constructor(t=1,e=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,u=[],f=new z,p=new z,m=[],v=[],S=[],_=[];for(let g=0;g<=n;g++){let A=[],M=g/n,N=0;g===0&&a===0?N=.5/e:g===n&&c===Math.PI&&(N=-.5/e);for(let V=0;V<=e;V++){let O=V/e;f.x=-t*Math.cos(s+O*r)*Math.sin(a+M*o),f.y=t*Math.cos(a+M*o),f.z=t*Math.sin(s+O*r)*Math.sin(a+M*o),v.push(f.x,f.y,f.z),p.copy(f).normalize(),S.push(p.x,p.y,p.z),_.push(O+N,1-M),A.push(l++)}u.push(A)}for(let g=0;g<n;g++)for(let A=0;A<e;A++){let M=u[g][A+1],N=u[g][A],V=u[g+1][A],O=u[g+1][A+1];(g!==0||a>0)&&m.push(M,N,O),(g!==n-1||c<Math.PI)&&m.push(N,V,O)}this.setIndex(m),this.setAttribute("position",new me(v,3)),this.setAttribute("normal",new me(S,3)),this.setAttribute("uv",new me(_,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var yr=class i extends je{constructor(t=1,e=.4,n=12,s=48,r=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:s,arc:r},n=Math.floor(n),s=Math.floor(s);let a=[],o=[],c=[],l=[],u=new z,f=new z,p=new z;for(let m=0;m<=n;m++)for(let v=0;v<=s;v++){let S=v/s*r,_=m/n*Math.PI*2;f.x=(t+e*Math.cos(_))*Math.cos(S),f.y=(t+e*Math.cos(_))*Math.sin(S),f.z=e*Math.sin(_),o.push(f.x,f.y,f.z),u.x=t*Math.cos(S),u.y=t*Math.sin(S),p.subVectors(f,u).normalize(),c.push(p.x,p.y,p.z),l.push(v/s),l.push(m/n)}for(let m=1;m<=n;m++)for(let v=1;v<=s;v++){let S=(s+1)*m+v-1,_=(s+1)*(m-1)+v-1,g=(s+1)*(m-1)+v,A=(s+1)*m+v;a.push(S,_,A),a.push(_,g,A)}this.setIndex(a),this.setAttribute("position",new me(o,3)),this.setAttribute("normal",new me(c,3)),this.setAttribute("uv",new me(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc)}};var ti=class extends yi{constructor(t){super(),this.isMeshStandardMaterial=!0,this.defines={STANDARD:""},this.type="MeshStandardMaterial",this.color=new pe(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new pe(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Rf,this.normalScale=new St(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}};function ea(i,t,e){return!i||!e&&i.constructor===t?i:typeof t.BYTES_PER_ELEMENT=="number"?new t(i):Array.prototype.slice.call(i)}function zx(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}var Mr=class{constructor(t,e,n,s){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,s=e[n],r=e[n-1];n:{t:{let a;e:{i:if(!(t<s)){for(let o=n+2;;){if(s===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=e[++n],t<s)break t}a=e.length;break e}if(!(t>=r)){let o=e[1];t<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(s=r,r=e[--n-1],t>=r)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(s=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,t,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=t*s;for(let a=0;a!==s;++a)e[a]=n[r+a];return e}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},yl=class extends Mr{constructor(t,e,n,s){super(t,e,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:du,endingEnd:du}}intervalChanged_(t,e,n){let s=this.parameterPositions,r=t-2,a=t+1,o=s[r],c=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case pu:r=t,o=2*e-n;break;case mu:r=s.length-2,o=e+s[r]-s[r+1];break;default:r=t,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case pu:a=t,c=2*n-e;break;case mu:a=1,c=n+s[1]-s[0];break;default:a=t-1,c=e}let l=(n-e)*.5,u=this.valueSize;this._weightPrev=l/(e-o),this._weightNext=l/(c-n),this._offsetPrev=r*u,this._offsetNext=a*u}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,u=this._offsetPrev,f=this._offsetNext,p=this._weightPrev,m=this._weightNext,v=(n-e)/(s-e),S=v*v,_=S*v,g=-p*_+2*p*S-p*v,A=(1+p)*_+(-1.5-2*p)*S+(-.5+p)*v+1,M=(-1-m)*_+(1.5+m)*S+.5*v,N=m*_-m*S;for(let V=0;V!==o;++V)r[V]=g*a[u+V]+A*a[l+V]+M*a[c+V]+N*a[f+V];return r}},Ml=class extends Mr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,u=(n-e)/(s-e),f=1-u;for(let p=0;p!==o;++p)r[p]=a[l+p]*f+a[c+p]*u;return r}},Sl=class extends Mr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t){return this.copySampleValue_(t-1)}},hi=class{constructor(t,e,n,s){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=ea(e,this.TimeBufferType),this.values=ea(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:ea(t.times,Array),values:ea(t.values,Array)};let s=t.getInterpolation();s!==t.DefaultInterpolation&&(n.interpolation=s)}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Sl(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new Ml(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new yl(this.times,this.values,this.getValueSize(),t)}setInterpolation(t){let e;switch(t){case ia:e=this.InterpolantFactoryMethodDiscrete;break;case sa:e=this.InterpolantFactoryMethodLinear;break;case pc:e=this.InterpolantFactoryMethodSmooth;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return ia;case this.InterpolantFactoryMethodLinear:return sa;case this.InterpolantFactoryMethodSmooth:return pc}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]+=t}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]*=t}return this}trim(t,e){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<t;)++r;for(;a!==-1&&n[a]>e;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,s=this.values,r=n.length;r===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,o,c),t=!1;break}if(a!==null&&a>c){console.error("THREE.KeyframeTrack: Out of order keys.",this,o,c,a),t=!1;break}a=c}if(s!==void 0&&zx(s))for(let o=0,c=s.length;o!==c;++o){let l=s[o];if(isNaN(l)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,o,l),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===pc,r=t.length-1,a=1;for(let o=1;o<r;++o){let c=!1,l=t[o],u=t[o+1];if(l!==u&&(o!==1||l!==t[0]))if(s)c=!0;else{let f=o*n,p=f-n,m=f+n;for(let v=0;v!==n;++v){let S=e[f+v];if(S!==e[p+v]||S!==e[m+v]){c=!0;break}}}if(c){if(o!==a){t[a]=t[o];let f=o*n,p=a*n;for(let m=0;m!==n;++m)e[p+m]=e[f+m]}++a}}if(r>0){t[a]=t[r];for(let o=r*n,c=a*n,l=0;l!==n;++l)e[c+l]=e[o+l];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,s=new n(this.name,t,e);return s.createInterpolant=this.createInterpolant,s}};hi.prototype.TimeBufferType=Float32Array;hi.prototype.ValueBufferType=Float32Array;hi.prototype.DefaultInterpolation=sa;var Is=class extends hi{};Is.prototype.ValueTypeName="bool";Is.prototype.ValueBufferType=Array;Is.prototype.DefaultInterpolation=ia;Is.prototype.InterpolantFactoryMethodLinear=void 0;Is.prototype.InterpolantFactoryMethodSmooth=void 0;var bl=class extends hi{};bl.prototype.ValueTypeName="color";var El=class extends hi{};El.prototype.ValueTypeName="number";var wl=class extends Mr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-e)/(s-e),l=t*o;for(let u=l+o;l!==u;l+=4)On.slerpFlat(r,0,a,l-o,a,l,c);return r}},ho=class extends hi{InterpolantFactoryMethodLinear(t){return new wl(this.times,this.values,this.getValueSize(),t)}};ho.prototype.ValueTypeName="quaternion";ho.prototype.DefaultInterpolation=sa;ho.prototype.InterpolantFactoryMethodSmooth=void 0;var Ls=class extends hi{};Ls.prototype.ValueTypeName="string";Ls.prototype.ValueBufferType=Array;Ls.prototype.DefaultInterpolation=ia;Ls.prototype.InterpolantFactoryMethodLinear=void 0;Ls.prototype.InterpolantFactoryMethodSmooth=void 0;var Tl=class extends hi{};Tl.prototype.ValueTypeName="vector";var ff={enabled:!1,files:{},add:function(i,t){this.enabled!==!1&&(this.files[i]=t)},get:function(i){if(this.enabled!==!1)return this.files[i]},remove:function(i){delete this.files[i]},clear:function(){this.files={}}},Al=class{constructor(t,e,n){let s=this,r=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this.itemStart=function(u){o++,r===!1&&s.onStart!==void 0&&s.onStart(u,a,o),r=!0},this.itemEnd=function(u){a++,s.onProgress!==void 0&&s.onProgress(u,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(u){s.onError!==void 0&&s.onError(u)},this.resolveURL=function(u){return c?c(u):u},this.setURLModifier=function(u){return c=u,this},this.addHandler=function(u,f){return l.push(u,f),this},this.removeHandler=function(u){let f=l.indexOf(u);return f!==-1&&l.splice(f,2),this},this.getHandler=function(u){for(let f=0,p=l.length;f<p;f+=2){let m=l[f],v=l[f+1];if(m.global&&(m.lastIndex=0),m.test(u))return v}return null}}},kx=new Al,uo=class{constructor(t){this.manager=t!==void 0?t:kx,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(t,e){let n=this;return new Promise(function(s,r){n.load(t,s,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}};uo.DEFAULT_MATERIAL_NAME="__DEFAULT";var Rl=class extends uo{constructor(t){super(t)}load(t,e,n,s){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,a=ff.get(t);if(a!==void 0)return r.manager.itemStart(t),setTimeout(function(){e&&e(a),r.manager.itemEnd(t)},0),a;let o=Jr("img");function c(){u(),ff.add(t,this),e&&e(this),r.manager.itemEnd(t)}function l(f){u(),s&&s(f),r.manager.itemError(t),r.manager.itemEnd(t)}function u(){o.removeEventListener("load",c,!1),o.removeEventListener("error",l,!1)}return o.addEventListener("load",c,!1),o.addEventListener("error",l,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),r.manager.itemStart(t),o.src=t,o}};var Ca=class extends uo{constructor(t){super(t)}load(t,e,n,s){let r=new Hn,a=new Rl(this.manager);return a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(t,function(o){r.image=o,r.needsUpdate=!0,e!==void 0&&e(r)},n,s),r}},fo=class extends An{constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new pe(t),this.intensity=e}dispose(){}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,this.groundColor!==void 0&&(e.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(e.object.distance=this.distance),this.angle!==void 0&&(e.object.angle=this.angle),this.decay!==void 0&&(e.object.decay=this.decay),this.penumbra!==void 0&&(e.object.penumbra=this.penumbra),this.shadow!==void 0&&(e.object.shadow=this.shadow.toJSON()),e}},Pa=class extends fo{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(An.DEFAULT_UP),this.updateMatrix(),this.groundColor=new pe(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}},kc=new Ne,df=new z,pf=new z,Ia=class{constructor(t){this.camera=t,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new St(512,512),this.map=null,this.mapPass=null,this.matrix=new Ne,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Qr,this._frameExtents=new St(1,1),this._viewportCount=1,this._viewports=[new Ke(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera,n=this.matrix;df.setFromMatrixPosition(t.matrixWorld),e.position.copy(df),pf.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(pf),e.updateMatrixWorld(),kc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),this._frustum.setFromProjectionMatrix(kc),n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(kc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.bias=t.bias,this.radius=t.radius,this.mapSize.copy(t.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return this.bias!==0&&(t.bias=this.bias),this.normalBias!==0&&(t.normalBias=this.normalBias),this.radius!==1&&(t.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(t.mapSize=this.mapSize.toArray()),t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}};var mf=new Ne,kr=new z,Hc=new z,Cl=class extends Ia{constructor(){super(new wn(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new St(4,2),this._viewportCount=6,this._viewports=[new Ke(2,1,1,1),new Ke(0,1,1,1),new Ke(3,1,1,1),new Ke(1,1,1,1),new Ke(3,0,1,1),new Ke(1,0,1,1)],this._cubeDirections=[new z(1,0,0),new z(-1,0,0),new z(0,0,1),new z(0,0,-1),new z(0,1,0),new z(0,-1,0)],this._cubeUps=[new z(0,1,0),new z(0,1,0),new z(0,1,0),new z(0,1,0),new z(0,0,1),new z(0,0,-1)]}updateMatrices(t,e=0){let n=this.camera,s=this.matrix,r=t.distance||n.far;r!==n.far&&(n.far=r,n.updateProjectionMatrix()),kr.setFromMatrixPosition(t.matrixWorld),n.position.copy(kr),Hc.copy(n.position),Hc.add(this._cubeDirections[e]),n.up.copy(this._cubeUps[e]),n.lookAt(Hc),n.updateMatrixWorld(),s.makeTranslation(-kr.x,-kr.y,-kr.z),mf.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse),this._frustum.setFromProjectionMatrix(mf)}},as=class extends fo{constructor(t,e,n=0,s=2){super(t,e),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=s,this.shadow=new Cl}get power(){return this.intensity*4*Math.PI}set power(t){this.intensity=t/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.decay=t.decay,this.shadow=t.shadow.clone(),this}},Pl=class extends Ia{constructor(){super(new _a(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},La=class extends fo{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(An.DEFAULT_UP),this.updateMatrix(),this.target=new An,this.shadow=new Pl}dispose(){this.shadow.dispose()}copy(t){return super.copy(t),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}};var po=class extends je{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Gl="\\[\\]\\.:\\/",Hx=new RegExp("["+Gl+"]","g"),Vl="[^"+Gl+"]",Gx="[^"+Gl.replace("\\.","")+"]",Vx=/((?:WC+[\/:])*)/.source.replace("WC",Vl),Wx=/(WCOD+)?/.source.replace("WCOD",Gx),Xx=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Vl),qx=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Vl),Yx=new RegExp("^"+Vx+Wx+Xx+qx+"$"),Zx=["material","materials","bones","map"],Il=class{constructor(t,e,n){let s=n||Je.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,s)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},Je=class i{constructor(t,e,n){this.path=e,this.parsedPath=n||i.parseTrackName(e),this.node=i.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new i.Composite(t,e,n):new i(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(Hx,"")}static parseTrackName(t){let e=Yx.exec(t);if(e===null)throw new Error("PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);Zx.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let c=n(o.children);if(c)return c}return null},s=n(t.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)t[e++]=n[s]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,s=e.propertyName,r=e.propertyIndex;if(t||(t=i.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let l=e.objectIndex;switch(n){case"materials":if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let u=0;u<t.length;u++)if(t[u].name===l){l=u;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(l!==void 0){if(t[l]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[l]}}let a=t[s];if(a===void 0){let l=e.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+l+"."+s+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.needsUpdate!==void 0?o=this.Versioning.NeedsUpdate:t.matrixWorldNeedsUpdate!==void 0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!t.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Je.Composite=Il;Je.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Je.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Je.prototype.GetterByBindingType=[Je.prototype._getValue_direct,Je.prototype._getValue_array,Je.prototype._getValue_arrayElement,Je.prototype._getValue_toArray];Je.prototype.SetterByBindingTypeAndVersioning=[[Je.prototype._setValue_direct,Je.prototype._setValue_direct_setNeedsUpdate,Je.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_array,Je.prototype._setValue_array_setNeedsUpdate,Je.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_arrayElement,Je.prototype._setValue_arrayElement_setNeedsUpdate,Je.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_fromArray,Je.prototype._setValue_fromArray_setNeedsUpdate,Je.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var jx=new Float32Array(1);var Ua=class{constructor(t,e,n=0,s=1/0){this.ray=new Kr(t,e),this.near=n,this.far=s,this.camera=null,this.layers=new jr,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(t,e){this.ray.set(t,e)}setFromCamera(t,e){e.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(e.matrixWorld),this.ray.direction.set(t.x,t.y,.5).unproject(e).sub(this.ray.origin).normalize(),this.camera=e):e.isOrthographicCamera?(this.ray.origin.set(t.x,t.y,(e.near+e.far)/(e.near-e.far)).unproject(e),this.ray.direction.set(0,0,-1).transformDirection(e.matrixWorld),this.camera=e):console.error("THREE.Raycaster: Unsupported camera type: "+e.type)}intersectObject(t,e=!0,n=[]){return Ll(t,this,n,e),n.sort(gf),n}intersectObjects(t,e=!0,n=[]){for(let s=0,r=t.length;s<r;s++)Ll(t[s],this,n,e);return n.sort(gf),n}};function gf(i,t){return i.distance-t.distance}function Ll(i,t,e,n){if(i.layers.test(t.layers)&&i.raycast(t,e),n===!0){let s=i.children;for(let r=0,a=s.length;r<a;r++)Ll(s[r],t,e,!0)}}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"160"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="160");function cs(i,t=!1){let e=i[0].index!==null,n=new Set(Object.keys(i[0].attributes)),s=new Set(Object.keys(i[0].morphAttributes)),r={},a={},o=i[0].morphTargetsRelative,c=new je,l=0;for(let u=0;u<i.length;++u){let f=i[u],p=0;if(e!==(f.index!==null))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". All geometries must have compatible attributes; make sure index attribute exists among all geometries, or in none of them."),null;for(let m in f.attributes){if(!n.has(m))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+'. All geometries must have compatible attributes; make sure "'+m+'" attribute exists among all geometries, or in none of them.'),null;r[m]===void 0&&(r[m]=[]),r[m].push(f.attributes[m]),p++}if(p!==n.size)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". Make sure all geometries have the same number of attributes."),null;if(o!==f.morphTargetsRelative)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". .morphTargetsRelative must be consistent throughout all geometries."),null;for(let m in f.morphAttributes){if(!s.has(m))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+".  .morphAttributes must be consistent throughout all geometries."),null;a[m]===void 0&&(a[m]=[]),a[m].push(f.morphAttributes[m])}if(t){let m;if(e)m=f.index.count;else if(f.attributes.position!==void 0)m=f.attributes.position.count;else return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". The geometry must have either an index or a position attribute"),null;c.addGroup(l,m,u),l+=m}}if(e){let u=0,f=[];for(let p=0;p<i.length;++p){let m=i[p].index;for(let v=0;v<m.count;++v)f.push(m.getX(v)+u);u+=i[p].attributes.position.count}c.setIndex(f)}for(let u in r){let f=Gf(r[u]);if(!f)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+u+" attribute."),null;c.setAttribute(u,f)}for(let u in a){let f=a[u][0].length;if(f===0)break;c.morphAttributes=c.morphAttributes||{},c.morphAttributes[u]=[];for(let p=0;p<f;++p){let m=[];for(let S=0;S<a[u].length;++S)m.push(a[u][S][p]);let v=Gf(m);if(!v)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+u+" morphAttribute."),null;c.morphAttributes[u].push(v)}}return c}function Gf(i){let t,e,n,s=-1,r=0;for(let l=0;l<i.length;++l){let u=i[l];if(u.isInterleavedBufferAttribute)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. InterleavedBufferAttributes are not supported."),null;if(t===void 0&&(t=u.array.constructor),t!==u.array.constructor)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.array must be of consistent array types across matching attributes."),null;if(e===void 0&&(e=u.itemSize),e!==u.itemSize)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.itemSize must be consistent across matching attributes."),null;if(n===void 0&&(n=u.normalized),n!==u.normalized)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.normalized must be consistent across matching attributes."),null;if(s===-1&&(s=u.gpuType),s!==u.gpuType)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.gpuType must be consistent across matching attributes."),null;r+=u.array.length}let a=new t(r),o=0;for(let l=0;l<i.length;++l)a.set(i[l].array,o),o+=i[l].array.length;let c=new yn(a,e,n);return s!==void 0&&(c.gpuType=s),c}var br=class i extends De{constructor(){let t=i.SkyShader,e=new Mn({name:t.name,uniforms:zl.clone(t.uniforms),vertexShader:t.vertexShader,fragmentShader:t.fragmentShader,side:Tn,depthWrite:!1});super(new Ie(1,1,1),e),this.isSky=!0}};br.SkyShader={name:"SkyShader",uniforms:{turbidity:{value:2},rayleigh:{value:1},mieCoefficient:{value:.005},mieDirectionalG:{value:.8},sunPosition:{value:new z},up:{value:new z(0,1,0)}},vertexShader:`
		uniform vec3 sunPosition;
		uniform float rayleigh;
		uniform float turbidity;
		uniform float mieCoefficient;
		uniform vec3 up;

		varying vec3 vWorldPosition;
		varying vec3 vSunDirection;
		varying float vSunfade;
		varying vec3 vBetaR;
		varying vec3 vBetaM;
		varying float vSunE;

		// constants for atmospheric scattering
		const float e = 2.71828182845904523536028747135266249775724709369995957;
		const float pi = 3.141592653589793238462643383279502884197169;

		// wavelength of used primaries, according to preetham
		const vec3 lambda = vec3( 680E-9, 550E-9, 450E-9 );
		// this pre-calcuation replaces older TotalRayleigh(vec3 lambda) function:
		// (8.0 * pow(pi, 3.0) * pow(pow(n, 2.0) - 1.0, 2.0) * (6.0 + 3.0 * pn)) / (3.0 * N * pow(lambda, vec3(4.0)) * (6.0 - 7.0 * pn))
		const vec3 totalRayleigh = vec3( 5.804542996261093E-6, 1.3562911419845635E-5, 3.0265902468824876E-5 );

		// mie stuff
		// K coefficient for the primaries
		const float v = 4.0;
		const vec3 K = vec3( 0.686, 0.678, 0.666 );
		// MieConst = pi * pow( ( 2.0 * pi ) / lambda, vec3( v - 2.0 ) ) * K
		const vec3 MieConst = vec3( 1.8399918514433978E14, 2.7798023919660528E14, 4.0790479543861094E14 );

		// earth shadow hack
		// cutoffAngle = pi / 1.95;
		const float cutoffAngle = 1.6110731556870734;
		const float steepness = 1.5;
		const float EE = 1000.0;

		float sunIntensity( float zenithAngleCos ) {
			zenithAngleCos = clamp( zenithAngleCos, -1.0, 1.0 );
			return EE * max( 0.0, 1.0 - pow( e, -( ( cutoffAngle - acos( zenithAngleCos ) ) / steepness ) ) );
		}

		vec3 totalMie( float T ) {
			float c = ( 0.2 * T ) * 10E-18;
			return 0.434 * c * MieConst;
		}

		void main() {

			vec4 worldPosition = modelMatrix * vec4( position, 1.0 );
			vWorldPosition = worldPosition.xyz;

			gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			gl_Position.z = gl_Position.w; // set z to camera.far

			vSunDirection = normalize( sunPosition );

			vSunE = sunIntensity( dot( vSunDirection, up ) );

			vSunfade = 1.0 - clamp( 1.0 - exp( ( sunPosition.y / 450000.0 ) ), 0.0, 1.0 );

			float rayleighCoefficient = rayleigh - ( 1.0 * ( 1.0 - vSunfade ) );

			// extinction (absorbtion + out scattering)
			// rayleigh coefficients
			vBetaR = totalRayleigh * rayleighCoefficient;

			// mie coefficients
			vBetaM = totalMie( turbidity ) * mieCoefficient;

		}`,fragmentShader:`
		varying vec3 vWorldPosition;
		varying vec3 vSunDirection;
		varying float vSunfade;
		varying vec3 vBetaR;
		varying vec3 vBetaM;
		varying float vSunE;

		uniform float mieDirectionalG;
		uniform vec3 up;

		// constants for atmospheric scattering
		const float pi = 3.141592653589793238462643383279502884197169;

		const float n = 1.0003; // refractive index of air
		const float N = 2.545E25; // number of molecules per unit volume for air at 288.15K and 1013mb (sea level -45 celsius)

		// optical length at zenith for molecules
		const float rayleighZenithLength = 8.4E3;
		const float mieZenithLength = 1.25E3;
		// 66 arc seconds -> degrees, and the cosine of that
		const float sunAngularDiameterCos = 0.999956676946448443553574619906976478926848692873900859324;

		// 3.0 / ( 16.0 * pi )
		const float THREE_OVER_SIXTEENPI = 0.05968310365946075;
		// 1.0 / ( 4.0 * pi )
		const float ONE_OVER_FOURPI = 0.07957747154594767;

		float rayleighPhase( float cosTheta ) {
			return THREE_OVER_SIXTEENPI * ( 1.0 + pow( cosTheta, 2.0 ) );
		}

		float hgPhase( float cosTheta, float g ) {
			float g2 = pow( g, 2.0 );
			float inverse = 1.0 / pow( 1.0 - 2.0 * g * cosTheta + g2, 1.5 );
			return ONE_OVER_FOURPI * ( ( 1.0 - g2 ) * inverse );
		}

		void main() {

			vec3 direction = normalize( vWorldPosition - cameraPosition );

			// optical length
			// cutoff angle at 90 to avoid singularity in next formula.
			float zenithAngle = acos( max( 0.0, dot( up, direction ) ) );
			float inverse = 1.0 / ( cos( zenithAngle ) + 0.15 * pow( 93.885 - ( ( zenithAngle * 180.0 ) / pi ), -1.253 ) );
			float sR = rayleighZenithLength * inverse;
			float sM = mieZenithLength * inverse;

			// combined extinction factor
			vec3 Fex = exp( -( vBetaR * sR + vBetaM * sM ) );

			// in scattering
			float cosTheta = dot( direction, vSunDirection );

			float rPhase = rayleighPhase( cosTheta * 0.5 + 0.5 );
			vec3 betaRTheta = vBetaR * rPhase;

			float mPhase = hgPhase( cosTheta, mieDirectionalG );
			vec3 betaMTheta = vBetaM * mPhase;

			vec3 Lin = pow( vSunE * ( ( betaRTheta + betaMTheta ) / ( vBetaR + vBetaM ) ) * ( 1.0 - Fex ), vec3( 1.5 ) );
			Lin *= mix( vec3( 1.0 ), pow( vSunE * ( ( betaRTheta + betaMTheta ) / ( vBetaR + vBetaM ) ) * Fex, vec3( 1.0 / 2.0 ) ), clamp( pow( 1.0 - dot( up, vSunDirection ), 5.0 ), 0.0, 1.0 ) );

			// nightsky
			float theta = acos( direction.y ); // elevation --> y-axis, [-pi/2, pi/2]
			float phi = atan( direction.z, direction.x ); // azimuth --> x-axis [-pi/2, pi/2]
			vec2 uv = vec2( phi, theta ) / vec2( 2.0 * pi, pi ) + vec2( 0.5, 0.0 );
			vec3 L0 = vec3( 0.1 ) * Fex;

			// composition + solar disc
			float sundisk = smoothstep( sunAngularDiameterCos, sunAngularDiameterCos + 0.00002, cosTheta );
			L0 += ( vSunE * 19000.0 * Fex ) * sundisk;

			vec3 texColor = ( Lin + L0 ) * 0.04 + vec3( 0.0, 0.0003, 0.00075 );

			vec3 retColor = pow( texColor, vec3( 1.0 / ( 1.2 + ( 1.2 * vSunfade ) ) ) );

			gl_FragColor = vec4( retColor, 1.0 );

			#include <tonemapping_fragment>
			#include <colorspace_fragment>

		}`};var Er={gate:[[55,4],[10,2.5,-4]],hall:[[-13.4,-11.2],[-28,2.3,-12]],hearth:[[-16.4,-14.6],[-19.6,.5,-12]],seat:[[-23.2,-12],[-28,2.1,-12]],chamber:[[-4.6,-18.2],[3.2,.9,-21.6]],kitchen:[[-20.6,14.6],[-27,1.1,13.6]],stables:[[10,12.5],[6,1.6,23]],wall:[[60,-44],[19300,950,10400]],sands:[[-50,44],[-2600,-52,3600]]},ls=[228,17],Ba=48.9,Gi=32e3;function Jx(i){return function(){i|=0,i=i+1831565813|0;let t=Math.imul(i^i>>>15,1|i);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296}}var Ds=(i,t,e)=>{let n=Math.max(0,Math.min(1,(e-i)/(t-i)));return n*n*(3-2*n)},Bn=(i,t,e)=>Math.max(t,Math.min(e,i));async function hv(i,t){let e=!!t.cy,n=h=>e?h[1]:h[0],s=Math.min(screen.width,screen.height)<=600,r=matchMedia("(pointer: coarse)").matches,a=matchMedia("(prefers-reduced-motion: reduce)").matches,o=Jx(1237),c=h=>new URL(h,document.baseURI).href,l=document.createElement("canvas");l.className="ll-canvas",l.tabIndex=0,l.setAttribute("role","img"),l.setAttribute("aria-label",n(t.ui.canvas)),i.appendChild(l);let u;try{u=new to({canvas:l,antialias:!s,powerPreference:"high-performance",logarithmicDepthBuffer:!0})}catch{i.classList.add("fail"),l.remove();return}let f=Math.min(devicePixelRatio||1,s?1.6:2),p=s?Math.min(f,1.25):f;u.setPixelRatio(p),u.outputColorSpace=an,u.toneMapping=Dl,u.toneMappingExposure=.62,u.shadowMap.enabled=!0,u.shadowMap.type=Ul;let m=Math.min(8,u.capabilities.getMaxAnisotropy()),v={grass:s?2600:9e3,fireShadow:!s,shadow:s?1024:2048},S=s?"-m":"",_=new Ca,g=(h,d)=>new Promise((y,x)=>_.load(c(h),b=>{d&&(b.colorSpace=an),b.anisotropy=m,y(b)},void 0,x)),A=h=>new Promise((d,y)=>{let x=new Image;x.onload=()=>d(x),x.onerror=y,x.src=c(h)}),M;try{M=await Promise.all([A("llys-h.png"),g(`llys-n${S}.webp`),g(`llys-c${S}.webp`,!0),g(`stone${S}.webp`,!0),g(`stone-n${S}.webp`)])}catch{i.classList.add("fail"),l.remove();return}let[N,V,O,k,J]=M,T=N.width,D=document.createElement("canvas");D.width=D.height=T;let $=D.getContext("2d",{willReadFrequently:!0});$.drawImage(N,0,0);let at=$.getImageData(0,0,T,T).data,yt=new Float32Array(T*T);for(let h=0;h<T*T;h++)yt[h]=(at[h*4]*256+at[h*4+1])/20-50;function X(h,d){let y=Bn((h+Gi)/(2*Gi)*T-.5,0,T-1.001),x=Bn((d+Gi)/(2*Gi)*T-.5,0,T-1.001),b=Math.floor(y),w=Math.floor(x),I=y-b,U=x-w,C=w*T+b;return yt[C]*(1-I)*(1-U)+yt[C+1]*I*(1-U)+yt[C+T]*(1-I)*U+yt[C+T+1]*I*U}let K=h=>h*h/(2*6371e3*1.15);function Q(h,d){let y=Math.hypot(h,d),b=(.6*Math.sin(h*.031+1.3)*Math.cos(d*.027)+.35*Math.sin(h*.07+d*.05)+.15*Math.sin(h*.19-d*.13))*Ds(48,110,Math.max(Math.abs(h)*1.25,Math.abs(d)*1.6)),w=Ds(220,760,y);return b*(1-w)+(X(h,d)-Ba)*w-K(y)}let it=new eo,dt=new pe(9676733);it.fog=new va(dt,21e-6);let st=new wn(s?68:60,1,.1,8e4);st.rotation.order="YXZ";let lt=h=>{let d=document.createElement("canvas");return d.width=d.height=h,[d,d.getContext("2d")]};function ht(h,d,y=!0){let x=new Ma(h);return x.wrapS=x.wrapT=ws,x.anisotropy=m,y&&(x.colorSpace=an),d&&x.repeat.set(d[0],d[1]),x}function Ft(h,d=2){let y=h.width,x=h.getContext("2d").getImageData(0,0,y,y).data,[b,w]=lt(y),I=w.createImageData(y,y),U=I.data,C=(F,B)=>x[((B+y)%y*y+(F+y)%y)*4]/255;for(let F=0;F<y;F++)for(let B=0;B<y;B++){let W=(C(B+1,F)-C(B-1,F))*d,Z=(C(B,F+1)-C(B,F-1))*d,pt=Math.hypot(W,Z,1),Et=(F*y+B)*4;U[Et]=(-W/pt*.5+.5)*255,U[Et+1]=(Z/pt*.5+.5)*255,U[Et+2]=(1/pt*.5+.5)*255,U[Et+3]=255}return w.putImageData(I,0,0),ht(b,null,!1)}let rt=(h,d,y,x,b,w,I,U)=>{for(let C=0;C<y;C++){h.fillStyle=`rgba(${x},${b+o()*(w-b)})`;let F=I+o()*(U-I);h.fillRect(o()*d,o()*d,F,F)}},ft=(h,d,y,x,b,w,I)=>{for(let U=0;U<y;U++){let C=o()*d,F=o()*d,B=w+o()*(I-w);for(let W of[-d,0,d])for(let Z of[-d,0,d]){let pt=h.createRadialGradient(C+W,F+Z,0,C+W,F+Z,B);pt.addColorStop(0,`rgba(${x},${b})`),pt.addColorStop(1,`rgba(${x},0)`),h.fillStyle=pt,h.fillRect(C+W-B,F+Z-B,2*B,2*B)}}},[Ot,zt]=lt(512);zt.fillStyle="#e8e2d4",zt.fillRect(0,0,512,512),ft(zt,512,60,"214,205,186",.35,30,120),ft(zt,512,40,"246,243,236",.5,20,90),ft(zt,512,14,"180,178,160",.12,40,140),rt(zt,512,5e3,"120,110,95",.02,.1,1,3);for(let h=0;h<70;h++){zt.strokeStyle=`rgba(150,140,120,${.03+o()*.05})`,zt.lineWidth=1+o()*3;let d=o()*512,y=o()*512;zt.beginPath(),zt.moveTo(d,y),zt.lineTo(d+(o()-.5)*6,y+40+o()*90),zt.stroke()}let Ht=ht(Ot),[ce,jt]=lt(256);jt.drawImage(Ot,0,0,256,256),jt.strokeStyle="rgba(150,48,30,.85)",jt.lineWidth=2.2;for(let h=0;h<4;h++){jt.beginPath(),jt.moveTo(0,h*64+1),jt.lineTo(256,h*64+1),jt.stroke();for(let d=0;d<3;d++){let y=d*96+h%2*48;jt.beginPath(),jt.moveTo(y,h*64),jt.lineTo(y,h*64+64),jt.stroke()}}let Yt=ht(ce),[fe,H]=lt(512),[Rt,ot]=lt(512);H.fillStyle="#6d5a3e",H.fillRect(0,0,512,512),ot.fillStyle="#555",ot.fillRect(0,0,512,512);for(let h=0;h<9e3;h++){let d=o()*512,y=o()*512,x=18+o()*34,b=.6+o()*1.6,w=o(),I=w<.45?[118+o()*40,100+o()*30,70+o()*20]:w<.85?[150+o()*50,122+o()*35,72+o()*25]:[110,108,100];for(let U of[-512,0,512])for(let C of[-512,0,512]){H.strokeStyle=`rgba(${I[0]|0},${I[1]|0},${I[2]|0},.75)`,H.lineWidth=b,H.beginPath(),H.moveTo(d+U,y+C),H.lineTo(d+U+(o()-.5)*3,y+C+x),H.stroke();let F=110+w*120;ot.strokeStyle=`rgba(${F},${F},${F},.7)`,ot.lineWidth=b,ot.beginPath(),ot.moveTo(d+U,y+C),ot.lineTo(d+U+(o()-.5)*3,y+C+x),ot.stroke()}}for(let h=0;h<512;h+=64){let d=H.createLinearGradient(0,h,0,h+64);d.addColorStop(0,"rgba(30,22,12,.0)"),d.addColorStop(.85,"rgba(30,22,12,.12)"),d.addColorStop(1,"rgba(30,22,12,.4)"),H.fillStyle=d,H.fillRect(0,h,512,64);let y=ot.createLinearGradient(0,h,0,h+64);y.addColorStop(0,"rgba(255,255,255,.15)"),y.addColorStop(1,"rgba(0,0,0,.45)"),ot.fillStyle=y,ot.fillRect(0,h,512,64)}ft(H,512,16,"70,72,60",.25,30,90);let wt=ht(fe),ut=Ft(Rt,3),[Jt,Ut]=lt(256);Ut.fillStyle="#2a2119",Ut.fillRect(0,0,256,256);for(let h=0;h<2500;h++){let d=30+o()*45;Ut.strokeStyle=`rgba(${d+10},${d},${d-8},.6)`,Ut.lineWidth=.5+o();let y=o()*256,x=o()*256;Ut.beginPath(),Ut.moveTo(y,x),Ut.lineTo(y+(o()-.5)*2,x+10+o()*16),Ut.stroke()}let P=ht(Jt),[E,q]=lt(512),[xt,gt]=lt(512);q.fillStyle="#6a5440",q.fillRect(0,0,512,512),gt.fillStyle="#808080",gt.fillRect(0,0,512,512);for(let h=0;h<700;h++){let d=o()*512,y=o()<.2?50:25,x=.08+o()*.25,b=.5+o()*2.5,w=(o()-.5)*16;q.strokeStyle=`rgba(${y+20},${y+8},${y-5},${x})`,gt.strokeStyle=`rgba(40,40,40,${x})`,q.lineWidth=gt.lineWidth=b;for(let I of[q,gt])for(let U of[-512,0,512])I.beginPath(),I.moveTo(0,d+U),I.bezierCurveTo(170,d+U+w,340,d+U-w,512,d+U),I.stroke()}ft(q,512,20,"140,118,92",.18,20,80),ft(q,512,12,"40,30,22",.2,10,50);for(let h=0;h<26;h++){let d=o()*512,y=o()*512;q.fillStyle="rgba(35,25,15,.5)",q.beginPath(),q.ellipse(d,y,5+o()*6,2+o()*3,0,0,7),q.fill()}let _t=ht(E),Xt=Ft(xt,1.5),[Dt,Ct]=lt(256);Ct.fillStyle="#e6dfcf",Ct.fillRect(0,0,256,256),Ct.fillStyle="#93331f";for(let h=-1;h<5;h++){let d=h*64;Ct.beginPath(),Ct.moveTo(0,d),Ct.lineTo(128,d+40),Ct.lineTo(256,d),Ct.lineTo(256,d+32),Ct.lineTo(128,d+72),Ct.lineTo(0,d+32),Ct.closePath(),Ct.fill()}Ct.globalAlpha=.25,Ct.drawImage(E,0,0,256,256),Ct.globalAlpha=1,rt(Ct,256,900,"60,40,30",.03,.12,1,3);let se=ht(Dt),[ge,mt]=lt(512);mt.fillStyle="#4e3f2e",mt.fillRect(0,0,512,512),ft(mt,512,50,"70,58,42",.5,20,70),ft(mt,512,30,"38,30,22",.45,15,60);for(let h=0;h<2600;h++){let d=o()*512,y=o()*512,x=o()*Math.PI,b=14+o()*30,w=o();mt.strokeStyle=w<.6?`rgba(${150+o()*40},${140+o()*30},${70+o()*20},.75)`:`rgba(${90+o()*30},${110+o()*30},50,.7)`,mt.lineWidth=.8+o()*1.4,mt.beginPath(),mt.moveTo(d,y),mt.lineTo(d+Math.cos(x)*b,y+Math.sin(x)*b),mt.stroke()}let Ce=ht(ge),[we,Kt]=lt(512);Kt.fillStyle="#58693c",Kt.fillRect(0,0,512,512),ft(Kt,512,40,"90,104,58",.45,20,80),ft(Kt,512,30,"66,80,42",.4,20,70),ft(Kt,512,10,"120,120,60",.25,30,90);for(let h=0;h<16e3;h++){let d=o()*512,y=o()*512,x=o();Kt.strokeStyle=x<.5?`rgba(${76+o()*44},${96+o()*40},${42+o()*20},.55)`:x<.9?`rgba(${40+o()*30},${60+o()*30},20,.5)`:`rgba(${150+o()*40},${150+o()*30},90,.5)`,Kt.lineWidth=.7+o(),Kt.beginPath(),Kt.moveTo(d,y),Kt.lineTo(d+(o()-.5)*5,y-4-o()*8),Kt.stroke()}let Qt=ht(we),[Vt,he]=lt(256);he.fillStyle="#6b5a44",he.fillRect(0,0,256,256),ft(he,256,40,"92,78,58",.5,10,40),ft(he,256,20,"60,50,38",.5,10,30),rt(he,256,3e3,"150,140,120",.1,.4,1,3),rt(he,256,1500,"40,32,24",.1,.4,1,2);let Le=ht(Vt),[Ze,ne]=lt(512),At=160,G=h=>(h+At/2)/At*512;ne.fillStyle="#000",ne.fillRect(0,0,512,512),ne.lineCap="round",ne.lineJoin="round",ne.strokeStyle="rgba(255,255,255,.9)";let Pt=(h,d)=>{ne.lineWidth=d/At*512,ne.beginPath(),h.forEach(([y,x],b)=>b?ne.lineTo(G(y),G(x)):ne.moveTo(G(y),G(x))),ne.stroke()};Pt([[75,6],[44,1],[20,2],[0,-2],[-14.5,-5.5]],4.2),Pt([[0,-2],[-4,-15.5]],2.6),Pt([[20,2],[10,14],[8,19.5]],3.2),Pt([[0,-2],[-12,8],[-18.5,13.5]],2.8),Pt([[20,2],[22,-15.5]],3),Pt([[20,2],[30,11]],2),Pt([[8,2.5],[8,2.5]],7);for(let[h,d,y]of[[42,1,7],[-14.5,-5,4],[-14.5,-18.5,3.5],[8,19,6],[-18,14,4],[22,-15,5]]){let x=ne.createRadialGradient(G(h),G(d),0,G(h),G(d),y/At*512);x.addColorStop(0,"rgba(255,255,255,.85)"),x.addColorStop(1,"rgba(255,255,255,0)"),ne.fillStyle=x,ne.fillRect(0,0,512,512)}let Nt=ne.getImageData(0,0,512,512).data,le=(h,d)=>{let y=Bn(Math.round(G(h)),0,511),x=Bn(Math.round(G(d)),0,511);return Nt[(x*512+y)*4]/255},te=ht(Ze,null,!1);te.wrapS=te.wrapT=Un,te.flipY=!1;function Fe(h,d,y,x){let[b,w]=lt(256);w.fillStyle=h,w.fillRect(0,0,256,256);for(let I=0;I<4;I++)for(let U=0;U<4;U++){let C=32+U*64,F=32+I*64;w.fillStyle=d,w.beginPath(),w.moveTo(C,F-26),w.lineTo(C+26,F),w.lineTo(C,F+26),w.lineTo(C-26,F),w.closePath(),w.fill(),w.fillStyle=h,w.beginPath(),w.moveTo(C,F-20),w.lineTo(C+20,F),w.lineTo(C,F+20),w.lineTo(C-20,F),w.closePath(),w.fill(),w.fillStyle=y,x==="cross"?(w.fillRect(C-3,F-12,6,24),w.fillRect(C-12,F-3,24,6)):(w.beginPath(),w.arc(C,F,8,0,7),w.fill(),w.fillStyle=d,w.beginPath(),w.arc(C,F,3.5,0,7),w.fill())}for(let I=0;I<2600;I++)w.fillStyle=`rgba(0,0,0,${o()*.08})`,w.fillRect(o()*256,o()*256,1,3);return ht(b)}let ze=Fe("#7d1d1a","#c9962e","#2f5a3a","cross"),cn=Fe("#2c4a35","#c9962e","#8e2a20","ring"),[xn,Pe]=lt(128);Pe.fillStyle="#d8d1c0",Pe.fillRect(0,0,128,128);for(let h=0;h<128;h+=2)Pe.fillStyle="rgba(160,150,130,.12)",Pe.fillRect(h,0,1,128),Pe.fillRect(0,h,128,1);ft(Pe,128,6,"200,190,170",.25,10,30);let pn=ht(xn),[Gn,hs]=lt(512);function za(h,d,y,x,b,w){h.save(),h.translate(d,y),h.scale(x,x),h.fillStyle=b,h.strokeStyle=b,h.lineCap="round",h.lineJoin="round";let I=(B,W,Z)=>{for(let pt=0;pt<B.length-1;pt++){let Et=pt/(B.length-1);h.lineWidth=W+(Z-W)*Et,h.beginPath(),h.moveTo(...B[pt]),h.lineTo(...B[pt+1]),h.stroke()}},U=(B,W,Z)=>{h.lineWidth=1.6;for(let pt=-1;pt<=1;pt++){let Et=Z+pt*.45;h.beginPath(),h.moveTo(B,W),h.quadraticCurveTo(B+Math.cos(Et)*6,W+Math.sin(Et)*6,B+Math.cos(Et+.5)*8,W+Math.sin(Et+.5)*8),h.stroke()}};h.lineWidth=4,h.beginPath(),h.moveTo(34,-4),h.bezierCurveTo(50,-12,48,-34,30,-34),h.bezierCurveTo(18,-34,14,-26,8,-30),h.stroke(),h.beginPath(),h.moveTo(10,-30),h.quadraticCurveTo(-2,-42,-6,-34),h.quadraticCurveTo(0,-34,-4,-26),h.quadraticCurveTo(4,-30,8,-24),h.closePath(),h.fill(),h.beginPath(),h.moveTo(-34,-12),h.bezierCurveTo(-30,-20,-10,-14,10,-12),h.bezierCurveTo(26,-12,38,-12,38,0),h.bezierCurveTo(38,10,28,12,16,10),h.bezierCurveTo(4,8,-8,12,-22,14),h.bezierCurveTo(-34,14,-38,2,-34,-12),h.fill(),I([[28,4],[36,18],[30,34],[22,36]],12,5.5),U(20,36,Math.PI*.95),I([[18,6],[12,20],[16,34],[8,36]],11,5.5),U(6,36,Math.PI*.95),I([[-22,6],[-24,22],[-26,34],[-34,36]],10,5.5),U(-36,36,Math.PI*.95),I([[-30,2],[-44,4],[-48,-6],[-56,-8]],10,5.5),U(-57,-8,Math.PI*1.05),h.beginPath();let C=-34,F=-18;for(let B=0;B<=24;B++){let W=B/24*Math.PI*2,Z=B%2?15:21;h.lineTo(C+Math.cos(W)*Z,F+Math.sin(W)*Z)}h.closePath(),h.fill(),h.fillStyle=w,h.beginPath(),h.arc(C,F,12.5,0,7),h.fill(),h.fillStyle=b,h.beginPath(),h.arc(C,F,11,0,7),h.fill();for(let B of[-1,1])h.beginPath(),h.moveTo(C+B*7,F-10),h.lineTo(C+B*12,F-18),h.lineTo(C+B*13,F-8),h.closePath(),h.fill();h.fillStyle=w;for(let B of[-1,1])h.beginPath(),h.ellipse(C+B*4.5,F-3,2.2,1.6,0,0,7),h.fill();h.lineWidth=1.6,h.strokeStyle=w,h.beginPath(),h.moveTo(C,F),h.lineTo(C,F+4),h.moveTo(C-4,F+6),h.quadraticCurveTo(C,F+8.5,C+4,F+6),h.stroke(),h.beginPath(),h.moveTo(4,-6),h.quadraticCurveTo(14,0,24,-2),h.stroke(),h.restore()}let Ns=(h,d,y,x,b,w)=>za(h,d+8,y-12,x*.66,b,w),us="#d4a22a",Mi="#a51f1b";[[0,0,us,Mi],[256,0,Mi,us],[0,256,Mi,us],[256,256,us,Mi]].forEach(([h,d,y,x])=>{hs.fillStyle=y,hs.fillRect(h,d,256,256),Ns(hs,h+128,d+140,2.9,x,y)}),rt(hs,512,4e3,"0,0,0",.02,.08,1,3);let mo=ht(Gn),Si=1800,[ka,Ve]=lt(1024),Vn=h=>(h+Si/2)/Si*1024,L=[];{let d=Si/14,y=[];for(let b=0;b<15;b++){y.push([]);for(let w=0;w<15;w++)y[b].push([-Si/2+b*d+(b&&b<14?(o()-.5)*d*.5:0),-Si/2+w*d+(w&&w<14?(o()-.5)*d*.5:0)])}Ve.fillStyle="#5b7a36",Ve.fillRect(0,0,1024,1024);let x=[["#587a34",0],["#62843a",0],["#4f6f2e",0],["#a39a52",1],["#b4a65c",1],["#8c9248",1],["#7b8a44",2],["#7a6648",3]];for(let b=0;b<14;b++)for(let w=0;w<14;w++){let I=[y[b][w],y[b+1][w],y[b+1][w+1],y[b][w+1]],U=I.reduce((W,Z)=>W+Z[0],0)/4,C=I.reduce((W,Z)=>W+Z[1],0)/4;if(Math.hypot(U,C)<110)continue;let[F,B]=x[Math.floor(o()*x.length)];if(Ve.save(),Ve.beginPath(),I.forEach(([W,Z],pt)=>pt?Ve.lineTo(Vn(W),Vn(Z)):Ve.moveTo(Vn(W),Vn(Z))),Ve.closePath(),Ve.clip(),Ve.fillStyle=F,Ve.fillRect(0,0,1024,1024),B===1||B===3){let W=Math.atan2(I[1][1]-I[0][1],I[1][0]-I[0][0])+(o()<.5?0:Math.PI/2);Ve.translate(Vn(U),Vn(C)),Ve.rotate(W);for(let Z=-40;Z<40;Z++)Ve.fillStyle=`rgba(${o()<.5?"255,240,200":"40,50,20"},${.04+o()*.1})`,Ve.fillRect(-200,Z*5.7,400,5.7*(.5+o()*.5))}Ve.restore(),Ve.strokeStyle="rgba(48,58,30,.9)",Ve.lineWidth=2.2,Ve.beginPath(),I.forEach(([W,Z],pt)=>pt?Ve.lineTo(Vn(W),Vn(Z)):Ve.moveTo(Vn(W),Vn(Z))),Ve.closePath(),Ve.stroke(),L.push(I)}ft(Ve,1024,70,"120,110,70",.08,20,80),ft(Ve,1024,60,"30,50,20",.08,20,70)}let Y=ht(ka,null);Y.wrapS=Y.wrapT=Un,Y.flipY=!1;let[nt,et]=lt(128);et.fillStyle="#cfc6b2",et.fillRect(0,0,128,128);for(let h=0;h<900;h++){let d=o()*128,y=o()*128,x=1.5+o()*3,b=o();et.strokeStyle=b<.5?"rgba(255,250,236,.55)":"rgba(120,108,88,.45)",et.lineWidth=.8+o(),et.beginPath(),et.arc(d,y,x,o()*6,o()*6+3.5),et.stroke()}let tt=ht(nt),Mt=h=>new ti(Object.assign({roughness:.9,vertexColors:!0},h)),R={stone:Mt({map:k,normalMap:J,normalScale:new St(1.1,1.1),roughness:.95}),lime:Mt({map:Ht,normalMap:J,normalScale:new St(.45,.45),roughness:.93}),ash:Mt({map:Yt,normalMap:J,normalScale:new St(.25,.25)}),thatch:Mt({map:wt,normalMap:ut,normalScale:new St(1.4,1.4),roughness:1}),soot:Mt({map:P,roughness:1}),oak:Mt({map:_t,normalMap:Xt,roughness:.8}),chev:Mt({map:se,normalMap:Xt,normalScale:new St(.4,.4),roughness:.75}),floor:Mt({map:Ce,roughness:1}),linen:Mt({map:pn,roughness:.95}),hangR:Mt({map:ze,roughness:.95,side:un}),hangG:Mt({map:cn,roughness:.95,side:un}),arms:Mt({map:mo,roughness:.9,side:un}),red:Mt({color:9052186,roughness:.9}),green:Mt({color:3034419,roughness:.9}),iron:Mt({color:2828840,roughness:.55,metalness:.7}),gold:Mt({color:13146666,roughness:.35,metalness:.85}),clay:Mt({color:10185285,roughness:.8}),glaze:Mt({color:7305781,roughness:.35}),horn:Mt({color:10519631,roughness:.45}),straw:Mt({map:wt,color:14205066,roughness:1}),wattle:Mt({map:_t,color:10127986,roughness:1}),daub:Mt({map:Ht,color:13352870,normalMap:J,normalScale:new St(.3,.3)}),bread:Mt({color:11039802,roughness:.9}),turf:Mt({map:Qt,color:12108954,roughness:1}),cloth:Mt({map:pn,roughness:.95,side:un}),skin:Mt({roughness:.6}),coat:Mt({roughness:.72}),wool:Mt({map:tt,roughness:1})},re=Object.values(R);R.stone.map.wrapS=R.stone.map.wrapT=ws,J.wrapS=J.wrapT=ws;let ae=new Map,_e=[],ue=(h,d,y=0)=>_e.find(x=>h>x[0]-y&&h<x[2]+y&&d>x[1]-y&&d<x[3]+y),xe=(h,d,y)=>{let x=h[2]-h[0]>=h[3]-h[1],b=x?(h[3]-h[1])/2:(h[2]-h[0])/2,w=Math.abs(x?y-(h[1]+h[3])/2:d-(h[0]+h[2])/2);return h[4]+(h[5]-h[4])*(1-w/b)};function Qe(h,d,y,x,b,w){let I=1,U=h+x*.3,C=d+b*.3,F=y+w*.3,B=ue(U,F);if(B&&C<xe(B,U,F)-.2){I*=1-.62*Ds(1.6,B[5],d);let W=Math.min(h-B[0],B[2]-h,y-B[1],B[3]-y);I*=.78+.22*Ds(0,1.6,W),I*=.86+.14*Ds(0,.8,d)}else b<.5&&(I*=.74+.26*Ds(0,1.1,d));return I}let sn=null;function bt(h,d,y,x,b){sn&&(x=!0),y&&h.applyMatrix4(y),h.index&&(h=h.toNonIndexed()),h.attributes.normal||h.computeVertexNormals(),h.attributes.uv||h.setAttribute("uv",new me(new Float32Array(h.attributes.position.count*2),2));let w=h.attributes.position,I=h.attributes.normal,U=new Float32Array(w.count*3);for(let F=0;F<w.count;F++){let B=x?1:Qe(w.getX(F),w.getY(F),w.getZ(F),I.getX(F),I.getY(F),I.getZ(F));U[F*3]=B*(b?b.r:1),U[F*3+1]=B*(b?b.g:1),U[F*3+2]=B*(b?b.b:1)}h.setAttribute("color",new me(U,3));for(let F of Object.keys(h.attributes))["position","normal","uv","color"].includes(F)||h.deleteAttribute(F);h.clearGroups();let C=sn||ae;C.has(d)||C.set(d,[]),C.get(d).push(h)}let Gt=(h,d,y,x=0,b=0,w=0,I=1)=>new Ne().compose(new z(h,d,y),new On().setFromEuler(new os(b,x,w,"YXZ")),new z(I,I,I));function kt(h,d,y,x,b,w,I,U=0,C=2,F=1){let B=new Ie(h,d,y,1,F,1),W=B.attributes.uv,Z=[[y,d],[y,d],[h,y],[h,y],[h,d],[h,d]],pt=W.count/6;for(let Et=0;Et<6;Et++)for(let qt=0;qt<pt;qt++){let It=Et*pt+qt;W.setXY(It,W.getX(It)*Z[Et][0]/C,W.getY(It)*Z[Et][1]/C)}bt(B,x,Gt(b,w,I,U))}function oe(h,d,y,x,b,w,I,U=8,C=0,F=0,B=0,W=1){let Z=new nn(h,d,y,U,1),pt=Z.attributes.uv;for(let Et=0;Et<pt.count;Et++)pt.setXY(Et,pt.getX(Et)*Math.PI*(h+d)/W,pt.getY(Et)*y/W);bt(Z,x,Gt(b,w,I,F,C,B))}function Fs(h){let d=h.index?h.toNonIndexed():h,y=[],x=h.groups.length?h.groups:[{start:0,count:d.attributes.position.count,materialIndex:0}];for(let b of x){let w=new je;for(let I of["position","normal","uv"]){let U=d.attributes[I];U&&w.setAttribute(I,new me(U.array.slice(b.start*U.itemSize,(b.start+b.count)*U.itemSize),U.itemSize))}y[b.materialIndex]=y[b.materialIndex]?cs([y[b.materialIndex],w]):w}return y}let Ue=[],en=[],ui=(h,d,y,x,b=0)=>{let w=Math.cos(b),I=Math.sin(b),U=[[-y/2,-x/2],[y/2,-x/2],[y/2,x/2],[-y/2,x/2]].map(([C,F])=>[h+C*w+F*I,d-C*I+F*w]);for(let C=0;C<4;C++)Ue.push([...U[C],...U[(C+1)%4],.05])};function Vi(h,d,y){let x=new Qn;h.forEach(([U,C],F)=>F?x.lineTo(U,C):x.moveTo(U,C)),x.closePath();for(let U of d){let C=new As,F=U.at-U.w/2,B=U.at+U.w/2,W=U.y+U.h;C.moveTo(F,U.y),C.lineTo(B,U.y),U.arch?(C.lineTo(B,W-U.w/2),C.absarc(U.at,W-U.w/2,U.w/2,0,Math.PI,!1)):(C.lineTo(B,W),C.lineTo(F,W)),C.closePath(),x.holes.push(C)}let b=new ki(x,{depth:y,bevelEnabled:!1,curveSegments:12});b.translate(0,0,-y/2);let[w,I]=Fs(b);for(let U of[w,I])if(U){let C=U.attributes.uv;for(let F=0;F<C.count;F++)C.setXY(F,C.getX(F)/2.2,C.getY(F)/2.2)}return[w,I]}function bi(h,d,y,x,b,w,I,U=[],C=null,F=R.ash){let B=Math.hypot(y-h,x-d),W=-Math.atan2(x-d,y-h),Z=Gt(h,0,d,W),pt=(j,vt,Bt=0,ie=0,Zt=0)=>{j&&bt(j,vt,Z.clone().multiply(Gt(Bt,ie,Zt)))},Et=U.filter(j=>!j.y).sort((j,vt)=>j.at-vt.at),qt=U.filter(j=>j.y),It=qt.filter(j=>j.y+j.h<=b-.15),Wt=qt.filter(j=>j.y+j.h>b-.15),$t=0,ct=[];for(let j of Et)ct.push([$t,j.at-j.w/2]),$t=j.at+j.w/2;ct.push([$t,B]);for(let[j,vt]of ct){if(vt-j<.02)continue;let[Bt,ie]=Vi([[0,0],[vt-j,0],[vt-j,b],[0,b]],It.filter(Zt=>Zt.at>j&&Zt.at<vt).map(Zt=>Object.assign({},Zt,{at:Zt.at-j})),w);if(pt(Bt,I,j),pt(ie,F,j),Ue.push([h+(y-h)*j/B,d+(x-d)*j/B,h+(y-h)*vt/B,d+(x-d)*vt/B,w/2]),I!==R.stone){let Zt=new Ie(vt-j,.42,w+.14);Zt.translate((j+vt)/2,.21,0);let ee=Zt.attributes.uv,Re=Math.max(vt-j,w)/2.2;for(let Be=0;Be<ee.count;Be++)ee.setXY(Be,ee.getX(Be)*Re,ee.getY(Be)*.2);bt(Zt,R.stone,Z.clone())}}for(let j of Et){let vt=j.at-j.w/2,Bt=j.at+j.w/2,ie=j.w/2;if(j.arch){let Zt=new Qn;Zt.moveTo(vt,j.h-ie),Zt.absarc(j.at,j.h-ie,ie,Math.PI,0,!0),Zt.lineTo(Bt,b),Zt.lineTo(vt,b),Zt.closePath();let ee=new ki(Zt,{depth:w,bevelEnabled:!1,curveSegments:12});ee.translate(0,0,-w/2);let[Re,Be]=Fs(ee);for(let Xe of[Re,Be]){let qe=Xe.attributes.uv;for(let Fn=0;Fn<qe.count;Fn++)qe.setXY(Fn,qe.getX(Fn)/2.2,qe.getY(Fn)/2.2)}pt(Re,I),pt(Be,F);let $e=new Qn;$e.moveTo(vt-.3,j.h-ie),$e.absarc(j.at,j.h-ie,ie+.3,Math.PI,0,!0),$e.lineTo(Bt,j.h-ie),$e.absarc(j.at,j.h-ie,ie,0,Math.PI,!1),$e.closePath();let on=new ki($e,{depth:w+.04,bevelEnabled:!1,curveSegments:12});on.translate(0,0,-w/2-.02);let be=on.attributes.uv;for(let Xe=0;Xe<be.count;Xe++)be.setXY(Xe,be.getX(Xe)/1.2,be.getY(Xe)/1.2);bt(on,I===R.lime?R.ash:R.stone,Z.clone())}else{let Zt=new Ie(j.w+.02,b-j.h,w);Zt.translate(j.at,j.h+(b-j.h)/2,0),bt(Zt,I,Z.clone());let ee=new Ie(j.w+.5,.2,w+.06);ee.translate(j.at,j.h+.1,0),bt(ee,R.oak,Z.clone())}if(j.leaf!==!1){let Zt=j.w-.04,ee=j.arch?j.h-ie*.25:j.h,Re=-1,Be=Re*-1.3,$e=Z.clone().multiply(Gt(vt+.03,0,Re*(w/2-.06),Be)),on=new Ie(Zt,ee,.07);on.translate(Zt/2,ee/2,0),bt(on,R.oak,$e.clone());for(let be of[.45,ee-.5]){let Xe=new Ie(Zt*.8,.06,.09);Xe.translate(Zt*.4,be,0),bt(Xe,R.iron,$e.clone())}}}for(let j of It.concat(Wt)){for(let vt of[-1,1]){let Bt=new Ie(j.w/2,j.h-j.w/2,.05);Bt.translate(-vt*j.w/4,0,0),bt(Bt,R.oak,Z.clone().multiply(Gt(j.at+vt*j.w/2,j.y+(j.h-j.w/2)/2,-w/2-.04,-vt*1.35)))}ln.push({x:h+(y-h)*j.at/B,z:d+(x-d)*j.at/B,y:j.y+j.h/2,w:j.w,h:j.h,nx:-(x-d)/B,nz:(y-h)/B})}for(let j of Et)ln.push({x:h+(y-h)*j.at/B,z:d+(x-d)*j.at/B,y:j.h/2,w:j.w,h:j.h,nx:-(x-d)/B,nz:(y-h)/B,door:!0});if(C){let[j,vt]=C,[Bt,ie]=Vi([[0,b],[B,b],[B/2+vt,j],[B/2-vt,j]],Wt,w);pt(Bt,I),pt(ie,F)}return{L:B,ry:W}}let ln=[];function fi(h,d,y,x,b,w,I,U=!1,C=null){let B=x/2+.55,W=y/2+(U?.55:.35),Z=.42,pt=b-.55*(w-b)/(x/2),Et=w-pt,qt=Math.hypot(B,Et),It=U?Math.max(.4,W-B*.95):W,Wt=I?Gt(h,0,d,Math.PI/2):Gt(h,0,d),$t=(vt,Bt,ie,Zt,ee,Re)=>{let Be=new je,$e=[vt,Bt,ie],on=ee;new z().subVectors(new z(...Bt),new z(...vt)).cross(new z().subVectors(new z(...ie),new z(...vt))).dot(Re)<0&&($e=[vt,ie,Bt],on=[ee[0],ee[2],ee[1]]),Be.setAttribute("position",new me($e.flat(),3)),Be.setAttribute("uv",new me(on.flat(),2)),Be.computeVertexNormals(),bt(Be,Zt,Wt.clone())};for(let vt of[1,-1]){let Bt=new _n(2,1,10,6),ie=Bt.attributes.position,Zt=Bt.attributes.uv;for(let be=0;be<ie.count;be++){let Xe=ie.getX(be),qe=ie.getY(be)+.5,Fn=W+(It-W)*qe,Nh=Xe*Fn,ld=Math.sin(qe*Math.PI)*.09*(1-Math.abs(Xe)*.5)+(o()-.5)*.035;ie.setXYZ(be,Nh,pt+Et*qe-ld+Z/2,vt*B*(1-qe)),Zt.setXY(be,Nh/1.6,qe*qt/1.6)}vt<0&&Bt.index.array.reverse(),Bt.computeVertexNormals(),bt(Bt,R.thatch,Wt.clone());let ee=new _n(2,1,1,4),Re=ee.attributes.position,Be=ee.attributes.uv;for(let be=0;be<Re.count;be++){let Xe=Re.getX(be),qe=Re.getY(be)+.5,Fn=Xe*(W-.1+(It-W)*qe);Re.setXYZ(be,Fn,pt+Et*qe-Z/2,vt*(B-.05)*(1-qe)),Be.setXY(be,Fn,qe*qt)}vt>0&&ee.index.array.reverse(),ee.computeVertexNormals(),bt(ee,R.soot,Wt.clone());let $e=new Ie(2*W,Z*1.15,.32,6,1,1);$e.translate(0,pt,vt*(B-.12));let on=$e.attributes.uv;for(let be=0;be<on.count;be++)on.setXY(be,on.getX(be)*W,on.getY(be)*.3);bt($e,R.thatch,Wt.clone());for(let be=-W+.5;be<W-.3;be+=.6){let Xe=Math.max(0,(Math.abs(be)-It)/(W-It||1));if(U&&Xe>.98)continue;let qe=new Ie(.11,.14,qt*(1-Xe)-.2);qe.rotateX(vt*Math.atan2(Et,B)),qe.translate(be,pt+Et*(1-Xe)/2-Z/2-.09,vt*B*(1-(1-Xe)/2)),bt(qe,R.oak,Wt.clone())}for(let be of[.33,.66]){let Xe=new Ie(2*(W+(It-W)*be)-.4,.2,.2);Xe.translate(0,pt+Et*be-Z/2-.26,vt*B*(1-be)),bt(Xe,R.oak,Wt.clone())}}if(U)for(let vt of[-1,1]){let Bt=[vt*W,pt+Z/2,-B],ie=[vt*W,pt+Z/2,B],Zt=[vt*It,w+Z/2,0],ee=new z(vt,1,0);$t(Bt,ie,Zt,R.thatch,[[-B/1.6,0],[B/1.6,0],[0,qt/1.6]],ee),$t([Bt[0]-vt*.1,pt-Z/2,Bt[2]+.05],[ie[0]-vt*.1,pt-Z/2,ie[2]-.05],[Zt[0],w-Z/2,0],R.soot,[[0,0],[B,0],[B/2,qt]],new z(-vt,-1,0));let Re=new Ie(.32,Z*1.15,2*B);Re.translate(vt*(W-.12),pt,0),bt(Re,R.thatch,Wt.clone())}let ct=new nn(.3,.3,2*It+.3,10,1);ct.rotateZ(Math.PI/2),ct.translate(0,w+Z/2-.12,0);let j=ct.attributes.uv;for(let vt=0;vt<j.count;vt++)j.setXY(vt,j.getX(vt)*1.3,j.getY(vt)*It/.8);if(bt(ct,R.thatch,Wt.clone()),!U)for(let vt of[-1,1]){let Bt=new Qn;Bt.moveTo(-B,pt-Z*.6),Bt.lineTo(0,w-Z*.6+.2),Bt.lineTo(B,pt-Z*.6),Bt.lineTo(B,pt+Z*.6),Bt.lineTo(0,w+Z*.6+.2),Bt.lineTo(-B,pt+Z*.6),Bt.closePath();let ie=new ki(Bt,{depth:.3,bevelEnabled:!1});ie.rotateY(Math.PI/2),ie.translate(vt*W-(vt>0?.3:0),0,0);let Zt=ie.attributes.uv;for(let ee=0;ee<Zt.count;ee++)Zt.setXY(ee,Zt.getX(ee)/1.6,Zt.getY(ee)/1.6);bt(ie,R.thatch,Wt.clone())}if(C!=null){let vt=C,Bt=I?[h,d+vt]:[h+vt,d];kt(1.3,1,1.3,R.oak,Bt[0],w+.45,Bt[1],0,1);for(let Zt=-1;Zt<=1;Zt+=2)kt(1.34,.08,.04,R.soot,Bt[0],w+.3+Zt*.2,Bt[1]+.66,0,1);let ie=new vr(1.2,.85,4,1);ie.rotateY(Math.PI/4),ie.translate(Bt[0],w+1.35,Bt[1]),bt(ie,R.thatch)}return{ey:pt,hw:B,hl:W}}function ei(h){let{cx:d,cz:y,w:x,d:b,h:w,ridge:I,t:U=.9,mat:C=R.lime}=h,F=d-x/2,B=d+x/2,W=y-b/2,Z=y+b/2,pt=(j,vt)=>(h.open||[]).filter(Bt=>Bt.side===j).map(Bt=>Object.assign({arch:!0,y:0},Bt,{at:vt/2+(j==="n"||j==="e"?-Bt.at:Bt.at)}));h.noRoom||_e.push([F,W,B,Z,w,I]);let Et=C===R.lime?R.ash:C,qt=I-.5,It=.25;bi(F+U/2,Z-U/2,B-U/2,Z-U/2,w,U,C,pt("s",x-U),null,Et),bi(B-U/2,W+U/2,F+U/2,W+U/2,w,U,C,pt("n",x-U),null,Et),bi(F+U/2,W+U/2,F+U/2,Z-U/2,w,U,C,pt("w",b-U),h.hips?null:[qt,It],Et),bi(B-U/2,Z-U/2,B-U/2,W+U/2,w,U,C,pt("e",b-U),h.hips?null:[qt,It],Et);let Wt=new _n(x-U*2+.1,b-U*2+.1);Wt.rotateX(-Math.PI/2),Wt.translate(d,.025,y);let $t=Wt.attributes.uv;for(let j=0;j<$t.count;j++)$t.setXY(j,$t.getX(j)*(x-2*U)/3,$t.getY(j)*(b-2*U)/3);bt(Wt,h.floor||R.floor);let ct=fi(d,y,x,b,w,I,!1,h.hips,h.louvre);return{x0:F,x1:B,z0:W,z1:Z,t:U,h:w,ridge:I,ix0:F+U,ix1:B-U,iz0:W+U,iz1:Z-U,ey:ct.ey}}let Sn=[[-44,-31],[41,-33],[43,32],[-42,34]];for(let h=0;h<4;h++){let[d,y]=[Sn[h],Sn[(h+1)%4]],x=Math.hypot(y[0]-d[0],y[1]-d[1]),b=h===1?[{at:Math.hypot(42.03-41,.45+33),w:3.6,h:2.2,y:0,arch:!1,leaf:!1}]:[];bi(d[0],d[1],y[0],y[1],2.2,1.3,R.stone,b);let w=new Ie(x,.14,1.45);w.translate(x/2,2.27,0);let I=w.attributes.uv;for(let U=0;U<I.count;U++)I.setXY(U,I.getX(U)*x/2.2,I.getY(U)*.66);b.length||bt(w,R.stone,Gt(d[0],0,d[1],-Math.atan2(y[1]-d[1],y[0]-d[0]))),kt(1.8,2.5,1.8,R.stone,d[0],1.25,d[1],-Math.atan2(y[1]-d[1],y[0]-d[0]),2.2)}let Wi=42.03,Os=.45;kt(1.6,3.8,1.6,R.stone,Wi,1.9,Os-2.7),kt(1.6,3.8,1.6,R.stone,Wi,1.9,Os+2.7),fi(Wi,Os,7.2,3.6,3.8,5.6,!0);for(let h of[-1,1]){let d=new Ie(.08,2.9,1.75);d.translate(0,1.45,h*.88),bt(d,R.oak,Gt(Wi-.6,0,Os+h*1.75,h*-1.2))}let We=ei({cx:-20,cz:-12,w:17,d:11,h:3.6,ridge:9.4,louvre:.5,open:[{side:"s",at:5.5,w:1.7,h:3},{side:"n",at:5.5,w:1.7,h:3},{side:"s",at:-4.5,w:.62,h:1.3,y:1.55},{side:"s",at:.5,w:.62,h:1.3,y:1.55},{side:"n",at:-2,w:.62,h:1.3,y:1.55},{side:"w",at:0,w:.7,h:1.6,y:4.3},{side:"e",at:0,w:.62,h:1.4,y:4}]}),Ei=ei({cx:-1,cz:-20,w:13,d:7.5,h:3.3,ridge:7.8,open:[{side:"s",at:-3.4,w:1.3,h:2.5},{side:"s",at:1.8,w:.6,h:1.2,y:1.4},{side:"s",at:4.6,w:.6,h:1.2,y:1.4},{side:"w",at:0,w:.55,h:1.2,y:1.5}]}),wr=ei({cx:-24,cz:14,w:10,d:6.5,h:2.9,ridge:6.6,mat:R.stone,louvre:-1.5,open:[{side:"e",at:-.4,w:1.4,h:2.3},{side:"s",at:1.5,w:.55,h:.9,y:1.4}]}),Dn=ei({cx:8,cz:24,w:22,d:6.5,h:2.6,ridge:6.2,mat:R.daub,hips:!0,open:[{side:"n",at:-6,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:2,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:7.5,w:.55,h:.8,y:1.3,arch:!1}]}),Ha=ei({cx:24,cz:-20,w:16,d:8,h:3,ridge:7.6,mat:R.daub,hips:!0,open:[{side:"s",at:0,w:3.2,h:2.9,arch:!1,leaf:!1},{side:"n",at:0,w:3.2,h:2.9,arch:!1,leaf:!1}]});ei({cx:33,cz:16,w:5.5,d:4,h:2,ridge:4.2,mat:R.daub,hips:!0,open:[{side:"w",at:0,w:1,h:1.5,arch:!1,leaf:!1}]}),ei({cx:-37.5,cz:-25.5,w:3,d:2.6,h:2.1,ridge:3.8,mat:R.daub,hips:!0,open:[{side:"s",at:0,w:.9,h:1.8,arch:!1}]});for(let h of[Dn,Ha]){for(let d=h.x0+.3;d<=h.x1-.2;d+=2.2)for(let y of[h.z0-.02,h.z1+.02])kt(.22,h.h,.08,R.oak,d,h.h/2,y,0,1);for(let d of[h.z0-.02,h.z1+.02])kt(h.x1-h.x0,.22,.08,R.oak,(h.x0+h.x1)/2,h.h-.15,d,0,1)}let Me=-12,Wn=-19.6,di=[Me-2.7,Me+2.7],Nn=[-26,-22.4,-18.8,-15.2],wi=5;for(let h of Nn)for(let d of di)oe(.19,.21,wi,R.chev,h,wi/2,d,8,0,0,0,.62),en.push([h,d,.3]);for(let h of di)kt(Nn[3]-Nn[0]+1.2,.3,.3,R.oak,(Nn[0]+Nn[3])/2,wi+.15,h,0,2);function Wl(h,d,y,x,b,w=.22,I=.26){let U=Math.hypot(y-h,x-d),C=U/2,F=new Qn;F.moveTo(-C,b-C-.2),F.lineTo(-C,b-C),F.absarc(0,b-C,C,Math.PI,0,!0),F.lineTo(C,b-C-.2),F.lineTo(C-I,b-C-.2),F.lineTo(C-I,b-C),F.absarc(0,b-C,C-I,0,Math.PI,!1),F.lineTo(-C+I,b-C-.2),F.closePath();let B=new ki(F,{depth:w,bevelEnabled:!1,curveSegments:18});B.translate(0,0,-w/2);let W=B.attributes.uv;for(let Z=0;Z<W.count;Z++)W.setXY(Z,W.getX(Z)/1.4,W.getY(Z)/1.4);bt(B,R.ash,Gt((h+y)/2,0,(d+x)/2,-Math.atan2(x-d,y-h)))}for(let h=0;h<3;h++)for(let d of di)Wl(Nn[h],d,Nn[h+1],d,wi);for(let h of Nn){Wl(h,di[0],h,di[1],wi+1.35,.26,.3),kt(.28,.3,We.iz1-We.iz0,R.oak,h,wi+1.5,Me,0,2);for(let d of[-1,1]){let y=new Ie(.2,.2,1.9);y.rotateX(d*.55),y.translate(h,wi-.75,Me+d*3.7),bt(y,R.oak)}kt(.18,We.ridge-wi-2,.18,R.oak,h,(We.ridge+wi+1.4)/2-.5,Me,0,1)}let Kx=[Wn,Me];for(let h=0;h<22;h++){let d=h/22*Math.PI*2,y=new oo(.2+o()*.07,0);y.scale(1.3,.7,1);let x=y.attributes.uv;for(let b=0;b<x.count;b++)x.setXY(b,x.getX(b)*.4,x.getY(b)*.4);bt(y,R.stone,Gt(Wn+Math.cos(d)*1.15*1.25,.09,Me+Math.sin(d)*1.15,d+o(),o()*.3,o()*.3))}en.push([Wn,Me,1.25]);let Xn=We.ix0,go=3.4;kt(go,.32,We.iz1-We.iz0,R.oak,Xn+go/2,.16,Me,0,1.6),kt(.08,.32,We.iz1-We.iz0,R.oak,Xn+go,.16,Me,0,1);let fs=Xn+.9;kt(.75,.5,.7,R.oak,fs,.57,Me,0,1),kt(.12,1.9,.82,R.oak,fs-.38,1.27,Me,0,1);for(let h of[-1,1])kt(.7,.1,.1,R.oak,fs+.02,1.1,Me+h*.38,0,1),oe(.06,.06,.9,R.oak,fs+.35,.77,Me+h*.38,6);kt(.6,.14,.62,R.red,fs+.04,.88,Me),kt(.06,.9,.6,R.red,fs-.3,1.45,Me);for(let h of[-1,1]){let d=new Rn(.09,10,8);bt(d,R.gold,Gt(fs-.38,2.27,Me+h*.34))}{let h=new _n(We.iz1-We.iz0-.2,2.6);h.rotateY(Math.PI/2);let d=h.attributes.uv;for(let y=0;y<d.count;y++)d.setXY(y,d.getX(y)*3.6,d.getY(y));bt(h,R.hangR,Gt(Xn+.04,1.65,Me))}{let h=new _n(1.7,2.1,6,6),d=h.attributes.position;for(let y=0;y<d.count;y++)d.setZ(y,Math.sin(d.getX(y)*3.4)*.04);h.computeVertexNormals(),h.rotateY(Math.PI/2),bt(h,R.arms,Gt(Xn+.1,3.95,Me),!0)}oe(.03,.03,1.9,R.oak,Xn+.14,5,Me,6,Math.PI/2);for(let h of[We.iz0+.03,We.iz1-.03])for(let[d,y]of[[-25.4,R.hangG],[-21.6,R.hangR]]){let x=new _n(2.6,1.9),b=x.attributes.uv;for(let w=0;w<b.count;w++)b.setXY(w,b.getX(w)*2.6,b.getY(w)*1.9);bt(x,y,Gt(d,2.35,h,h<Me?0:Math.PI))}let Xl=(()=>{let h=new Qn;return h.moveTo(-.3,.32),h.lineTo(.3,.32),h.quadraticCurveTo(.32,-.1,0,-.42),h.quadraticCurveTo(-.32,-.1,-.3,.32),new ki(h,{depth:.04,bevelEnabled:!0,bevelSize:.015,bevelThickness:.015,bevelSegments:1})})(),ql=[R.arms,R.red,R.green,R.arms,R.red,R.green,R.arms,R.red],Vf=0;for(let h of Nn)for(let d of di){let y=d<Me?1:-1,x=Xl.clone(),b=x.attributes.uv;for(let w=0;w<b.count;w++)b.setXY(w,b.getX(w)*1.4+.5,b.getY(w)*1.4+.5);bt(x,ql[Vf++%ql.length],Gt(h,3.1,d+y*.23,y>0?0:Math.PI,-.12))}function Yl(h,d,y,x,b){let[w,I]=x?[y,.85]:[.85,y];if(kt(w,.07,I,R.oak,h,.78,d,0,1.4),b){kt(w+.02,.01,I+.2,R.linen,h,.82,d,0,1.2);for(let U of[-1,1])kt(x?w+.02:.01,.32,x?.01:I+.02,R.linen,x?h:h+U*.52,.66,x?d+U*.52:d,0,1.2)}for(let U of[-.38,.38])kt(x?.08:.7,.74,x?.7:.08,R.oak,x?h+U*y:h,.37,x?d:d+U*y,0,1);ui(h,d,w,I)}Yl(Xn+2.35,Me,6.6,!1,!0);for(let h of[-1,1])kt(.36,.44,2,R.oak,Xn+1.55,.54,Me+h*2.15,0,1);for(let h of[-1,1]){let d=Me+h*4.1;Yl(-19.9,d,6.4,!0,h<0),kt(6.4,.42,.32,R.oak,-19.9,.21,d-h*.75,0,1.4),ui(-19.9,d-h*.75,6.4,.32)}let Zl=new nn(.045,.035,.12,10),Ga=new Rn(.12,12,6,0,Math.PI*2,Math.PI/2,Math.PI/2),$l=new Rs([[0,0],[.08,0],[.11,.08],[.1,.2],[.06,.28],[.065,.33],[0,.33]].map(([h,d])=>new St(h,d)),12),_o=new Rn(.1,10,6);_o.scale(1.3,.55,1),Ga.rotateX(Math.PI);let Va=(h,d,y,x)=>{for(let b=0;b<y;b++){let w=(b+.5)/y-.5,I=x?h+w*5.8:h+(o()-.5)*.3,U=x?d+(o()-.5)*.3:d+w*6.2,C=o();C<.4?bt(Zl.clone(),o()<.5?R.horn:R.clay,Gt(I,.88,U)):C<.65?bt(Ga.clone(),R.oak,Gt(I,.94,U)):C<.85?bt(_o.clone(),R.bread,Gt(I,.86,U,o()*3)):bt($l.clone(),R.glaze,Gt(I,.82,U))}};Va(Xn+2.35,Me,10,!1),Va(-19.9,Me-4.1,9,!0),Va(-19.9,Me+4.1,7,!0);for(let h=0;h<5;h++)bt(Zl.clone(),R.gold,Gt(Xn+2.2,.88,Me-1.6+h*.8));{let h=Gt(-17.3,0,-13.6,-.6),d=new nn(.2,.22,.45,8);d.translate(0,.225,0),bt(d,R.oak,h.clone());let y=(x,b,w,I,U)=>{let C=Math.hypot(b[0]-x[0],b[1]-x[1]),F=new Ie(C,w,I);F.rotateZ(Math.atan2(b[1]-x[1],b[0]-x[0])),F.translate((x[0]+b[0])/2,(x[1]+b[1])/2,0),bt(F,U,h.clone())};y([0,.47],[.16,1.4],.13,.12,R.oak),y([.16,1.4],[.36,1.36],.07,.05,R.oak),y([.36,1.36],[.6,1.2],.07,.05,R.oak),y([.6,1.2],[.1,.5],.05,.05,R.oak);for(let x=0;x<10;x++){let b=(x+1)/11,w=.02+b*.14,I=.55+b*.82,U=.16+b*.44,C=1.39-b*.19,F=new nn(.003,.003,1,3),B=Math.hypot(U-w,C-I);F.scale(1,B,1),F.rotateZ(-Math.atan2(U-w,C-I)),F.translate((w+U)/2,(I+C)/2,0),bt(F,R.gold,h.clone(),!0)}kt(.5,.04,.5,R.oak,-13.4,.55,-12.4,.3,.5),kt(.3,.55,.3,R.oak,-13.4,.27,-12.4,.3,.5),en.push([-13.4,-12.4,.4]);for(let x=0;x<7;x++)for(let b=0;b<7;b++)(x+b)%2&&kt(.06,.006,.06,R.soot,-13.4+(x-3)*.062,.573,-12.4+(b-3)*.062,0,.5);for(let x=0;x<9;x++)oe(.014,.014,.05,x?R.oak:R.gold,-13.4+(o()-.5)*.38,.6,-12.4+(o()-.5)*.38,6)}let Jl=[[Nn[0],di[0]+.25],[Nn[0],di[1]-.25],[Nn[2],di[0]+.25],[Nn[2],di[1]-.25]];for(let[h,d]of Jl)oe(.025,.02,.5,R.iron,h,2.75,d,5),oe(.04,.03,.45,R.oak,h,3.05,d,6);{kt(2.2,.5,1.7,R.oak,3,.3,-21.4,0,1),kt(2.15,.22,1.65,R.red,3,.62,-21.4,0,1),kt(.5,.14,1.5,R.linen,3+.8,.78,-21.4,0,1);for(let[b,w]of[[-1.1,-.85],[1.1,-.85],[-1.1,.85],[1.1,.85]])oe(.05,.05,2.4,R.oak,3+b,1.2,-21.4+w,6);kt(2.3,.06,1.8,R.oak,3,2.4,-21.4,0,1);for(let[b,w,I,U]of[[2.3,.02,0,-.88],[.02,1.8,1.12,0]])kt(b,1.6,w,R.green,3+I,1.6,-21.4+U,0,1);for(let b of[-1,1]){let w=new _n(.6,1.9,4,1),I=w.attributes.position;for(let U=0;U<I.count;U++)I.setZ(U,Math.sin(I.getX(U)*18)*.04);w.computeVertexNormals(),bt(w,R.green,Gt(3-1.12+.3,1.42,-21.4+b*.87))}ui(3,-21.4,2.3,1.8),kt(1.1,.6,.6,R.oak,-1.8,.3,Ei.iz0+.4,0,.8),kt(1.12,.06,.62,R.iron,-1.8,.58,Ei.iz0+.4,0,.8),ui(-1.8,Ei.iz0+.4,1.1,.6),kt(.9,.5,.5,R.oak,-6,.25,Ei.iz1-.35,0,.8),ui(-6,Ei.iz1-.35,.9,.5),kt(.55,.45,.5,R.oak,0,.45,-19.5,0,.8),kt(.08,1.1,.5,R.oak,-.24,.9,-19.5,0,.8),kt(.5,.1,.5,R.red,.02,.73,-19.5);let y=new _n(3,1.8);bt(y,R.hangG,Gt(-1.2,1.9,Ei.iz0+.03));let x=new nn(.35,.2,.3,10,1,!0);bt(x,R.iron,Gt(-2.4,.55,-19.4)),oe(.03,.03,.45,R.iron,-2.4,.2,-19.4,4)}let pi=-26.8,mi=14;for(let h=0;h<12;h++){let d=h/12*Math.PI*2,y=new oo(.17,0);bt(y,R.stone,Gt(pi+Math.cos(d)*.7,.08,mi+Math.sin(d)*.7,o()*3))}en.push([pi,mi,.9]);{let h=new Rn(.38,14,8,0,Math.PI*2,Math.PI*.35,Math.PI*.65);bt(h,R.iron,Gt(pi,.95,mi)),oe(.012,.012,1.6,R.iron,pi,2.1,mi,3);for(let d of[0,2.1,4.2]){let y=new nn(.04,.05,3.2,5);y.rotateZ(.32),y.translate(.5,1.5,0),bt(y,R.oak,Gt(pi,0,mi,d))}}kt(2.4,.08,.9,R.oak,-23.4,.82,12.1,0,1.2);for(let h of[-1,1])kt(.08,.78,.7,R.oak,-23.4+h*1,.39,12.1,0,1);ui(-23.4,12.1,2.4,.9),bt(_o.clone(),R.bread,Gt(-23,.9,12.1)),bt(_o.clone(),R.bread,Gt(-23.4,.9,12.2,1)),bt(Ga.clone(),R.oak,Gt(-24,.97,12));let Wf=new Rs([[0,0],[.27,0],[.32,.2],[.34,.4],[.32,.6],[.27,.8],[0,.8]].map(([h,d])=>new St(h,d)),14);for(let h=0;h<3;h++)bt(Wf.clone(),R.oak,Gt(-20.4+h*.1,0,15.9-h*.75-0,o())),en.push([-20.4+h*.1,15.9-h*.75,.35]);for(let h=0;h<4;h++){let d=new Rn(.3,10,8);d.scale(1,1.25,.9),bt(d,R.straw,Gt(-27.5+h*.55,.35,15.9,o()*3))}kt(.9,.5,.7,R.stone,-20.6,.25,19.4,0,1);{let h=new Rn(1.3,18,10,0,Math.PI*2,0,Math.PI/2),d=h.attributes.uv;for(let y=0;y<d.count;y++)d.setXY(y,d.getX(y)*4,d.getY(y)*1.2);bt(h,R.daub,Gt(-17,0,19.5)),en.push([-17,19.5,1.4])}for(let h=Dn.ix0+2.2;h<Dn.ix1-1;h+=2.2)kt(.1,1.3,2.4,R.oak,h,.65,Dn.iz1-1.2,0,1);kt(Dn.ix1-Dn.ix0-.4,.5,.4,R.oak,(Dn.ix0+Dn.ix1)/2,1.5,Dn.iz1-.3,0,1.2),kt(Dn.ix1-Dn.ix0-.4,.2,.3,R.straw,(Dn.ix0+Dn.ix1)/2,1.85,Dn.iz1-.3,0,1);for(let h=0;h<26;h++){let d=new nn(.16,.2,.9,7);bt(d,R.straw,Gt(Ha.ix0+.6+h%13*.5,.45+Math.floor(h/13)*0,Ha.iz0+.4+Math.floor(h/13)*.45,0,.1*(o()-.5)))}{let h=new nn(.95,1,.8,16,1,!0),d=h.attributes.uv;for(let x=0;x<d.count;x++)d.setXY(x,d.getX(x)*3,d.getY(x)*.4);bt(h,R.stone,Gt(8,.4,2.5)),bt(new xr(.95,16).rotateX(-Math.PI/2),R.iron,Gt(8,.5,2.5),!0);for(let x of[-1,1])kt(.14,1.7,.14,R.oak,8+x*1.05,.85,2.5,0,1);oe(.08,.08,2.3,R.oak,8,1.55,2.5,8,0,0,Math.PI/2),en.push([8,2.5,1.2]);let y=new nn(.16,.13,.3,10);bt(y,R.oak,Gt(8.6,.65,3.3))}for(let h=0;h<30;h++){let d=new nn(.09+o()*.05,.1+o()*.05,1.1,7);bt(d,R.oak,Gt(-9+h%8*.24,.12+Math.floor(h/8)*.2,5+(o()-.5)*.1,0,Math.PI/2))}ui(-8.2,5,2.2,1.2);{let h=new nn(.2,2.1,1.8,14),d=h.attributes.uv;for(let b=0;b<d.count;b++)d.setXY(b,d.getX(b)*5,d.getY(b));bt(h,R.straw,Gt(33,3.2,-6));let y=new nn(2.1,2.2,2.3,14),x=y.attributes.uv;for(let b=0;b<x.count;b++)x.setXY(b,x.getX(b)*5,x.getY(b)*1.2);bt(y,R.straw,Gt(33,1.15,-6)),en.push([33,-6,2.3])}{let h=Gt(20,0,6,.5),d=new Ie(2.6,.1,1.4);d.translate(0,.78,0),bt(d,R.oak,h.clone());for(let b of[-1,1]){let w=new Ie(2.6,.4,.06);w.translate(0,1,b*.7),bt(w,R.oak,h.clone());let I=new yr(.55,.06,6,18);I.translate(-.3,.58,b*.82),bt(I,R.oak,h.clone())}let y=new Ie(2.2,.08,.08);y.translate(2.3,.55,.35),bt(y,R.oak,h.clone());let x=y.clone();x.translate(0,0,-.7),bt(x,R.oak,h.clone()),en.push([20,6,1.5])}kt(1,.7,1,R.stone,37.5,.35,4.5,.1,1);function Kl(h,d=1.1){for(let y=0;y<h.length-1;y++){let[x,b]=[h[y],h[y+1]],w=Math.hypot(b[0]-x[0],b[1]-x[1]),I=new Ie(w,d,.08);I.translate(w/2,d/2,0);let U=I.attributes.uv;for(let C=0;C<U.count;C++)U.setXY(C,U.getX(C)*w*2,U.getY(C)*d);bt(I,R.wattle,Gt(x[0],0,x[1],-Math.atan2(b[1]-x[1],b[0]-x[0]))),Ue.push([x[0],x[1],b[0],b[1],.06]);for(let C=0;C<=w;C+=.6)oe(.035,.035,d+.15,R.oak,x[0]+(b[0]-x[0])*C/w,(d+.15)/2,x[1]+(b[1]-x[1])*C/w,5)}}Kl([[30.2,18],[30.2,22.5],[36,22.5],[36,18.2]]),Kl([[-36,18],[-36,26],[-30,26]],.95);let jl=[[-120,-60,.3],[-150,-20,1.1],[-128,82,-.4],[-160,60,.7],[110,-95,.2],[-60,-120,1.4]];for(let[h,d,y]of jl){let x=Q(h,d),b=Gt(h,x,d,y),w=new Ie(7,2,4.2);w.translate(0,1,0);let I=w.attributes.uv;for(let F=0;F<I.count;F++)I.setXY(F,I.getX(F)*3,I.getY(F));bt(w,R.daub,b.clone(),!0);let U=new vr(4.4,3,4,1);U.rotateY(Math.PI/4),U.scale(1.25,1,.78),U.translate(0,3.4,0);let C=U.attributes.uv;for(let F=0;F<C.count;F++)C.setXY(F,C.getX(F)*6,C.getY(F)*3);bt(U,R.thatch,b.clone(),!0),Ue.push([h-4,d,h+4,d,2.4])}let Oe=h=>new pe(h),Se=(h,d,y,x,b=7)=>{let w=new z(...h),I=new z(...d),U=w.distanceTo(I),C=new nn(x,y,U,b);return C.applyQuaternion(new On().setFromUnitVectors(new z(0,1,0),I.clone().sub(w).normalize())),C.translate((h[0]+d[0])/2,(h[1]+d[1])/2,(h[2]+d[2])/2),C},ke=(h,d,y,x,b=1,w=1,I=1,U=10)=>{let C=new Rn(h,U,Math.max(6,U*.7|0));return C.scale(b,w,I),C.translate(d,y,x),C},Tr=(h,d,y,x,b,w)=>{let I=new Ie(h,d,y);return I.translate(x,b,w),I},xo=(h,d=12)=>new Rs(h.map(([y,x])=>new St(y,x)),d),de={madder:10108716,woad:4875920,weld:10261584,fawn:10916719,grey:8814711,brown:6967352,green:5072448,black:3486254,linen:14867661,rust:9065778,plum:6175306},Ql=[2826006,4008475,5913634,7232064,9075304,2300436,8014374],Bs=Oe(4008734),th=[14198924,13145978,12159596,14726298,12750964];function eh(h,d,y,x,b){h(Se([d,y+.93,0],[d*1.02,y+.5,.018],.086,.058,12),R.cloth,x),h(ke(.058,d*1.02,y+.5,.018,1,1,1,12),R.cloth,x),h(Se([d*1.02,y+.5,.018],[d,y+.12,-.008],.057,.04,12),R.cloth,x),h(ke(.058,d*1.01,y+.34,-.018,.95,1.9,1,10),R.cloth,x),h(Se([d,y+.2,-.006],[d,y+.05,0],.046,.054,12),R.coat,b),h(ke(.056,d,y+.048,.055,.92,.72,2.05,12),R.coat,b)}function qn(h,d,y,x={}){let b=x.y!=null?x.y:Q(h,d),w=Gt(h,b,d,y,0,0,x.h||1),I=(ct,j,vt)=>bt(ct,j,w.clone(),!1,vt),U=Oe(x.tunic||de.fawn),C=Oe(x.hose||de.brown),F=Oe(x.hair||Ql[o()*Ql.length|0]),B=Oe(th[o()*th.length|0]),W=Oe(1840402),Z=Oe(15130320),pt=Oe(9062974),Et=x.sit||0,qt=Et?Et+.08-.92:0;if(x.woman&&!Et){I(xo([[0,.02],[.27,.02],[.25,.2],[.215,.55],[.185,.85],[.155,1],[.165,1.1],[.19,1.22],[.205,1.32],[.19,1.4],[.14,1.46],[.065,1.5],[0,1.5]],18),R.cloth,U);{let ct=new yr(.158,.012,5,20);ct.rotateX(Math.PI/2),ct.scale(1,1,.74),ct.translate(0,1,0),I(ct,R.coat,Oe(x.girdle||6965802))}}else if(Et)for(let ct of[-.095,.095])I(Se([ct,Et+.08,-.02],[ct*1.05,Et+.08,.42],.09,.065,12),R.cloth,x.woman?U:C),I(ke(.064,ct*1.05,Et+.07,.42,1,1,1,12),R.cloth,x.woman?U:C),I(Se([ct*1.05,Et+.06,.43],[ct*1.05,.1,.46],.058,.042,12),R.cloth,x.woman?U:C),I(Se([ct*1.05,.18,.46],[ct*1.05,.05,.46],.046,.054,12),R.coat,Bs),I(ke(.056,ct*1.05,.048,.52,.92,.72,2.05,12),R.coat,Bs),I(Se([ct*.95,Et+.1,-.02],[ct*1.15,Et+.02,.5],.1,.12,12),R.cloth,U);else if(!x.noLegs)for(let ct of[-.095,.095])eh(I,ct,0,C,Bs);if(!(x.woman&&!Et)){let j=xo((Et?[[0,.9],[.21,.9],[.2,.95],[.17,1.02],[.19,1.12],[.215,1.25],[.22,1.36],[.2,1.42],[.15,1.47],[.065,1.5],[0,1.5]]:[[0,.5],[.25,.5],[.24,.58],[.215,.78],[.195,.93],[.172,1.02],[.19,1.12],[.215,1.25],[.22,1.36],[.2,1.42],[.15,1.47],[.065,1.5],[0,1.5]]).map(([vt,Bt])=>[vt,Bt+(Et?qt:0)]),18);if(j.scale(1,1,.72),I(j,R.cloth,U),!x.woman){let vt=new yr(.175,.02,6,20);vt.rotateX(Math.PI/2),vt.scale(1,1,.74),vt.translate(0,1.02+qt,0),I(vt,R.coat,Bs),I(Tr(.05,.045,.02,0,1.02+qt,.13),R.gold||R.iron)}}if(x.woman&&Et){let ct=xo([[0,.9],[.2,.9],[.165,1],[.17,1.1],[.19,1.22],[.205,1.32],[.19,1.4],[.14,1.46],[.065,1.5],[0,1.5]].map(([j,vt])=>[j,vt+qt]),18);ct.scale(1,1,.72),I(ct,R.cloth,U)}let It=(ct,j,vt)=>{let Bt=[ct*.205,1.385+qt,0];I(ke(.072,Bt[0]*1.02,Bt[1]+.005,Bt[2],1,.92,.95,12),R.cloth,U),I(Se(Bt,j,.062,.05,12),R.cloth,U),I(ke(.05,...j,1,1,1,10),R.cloth,U);let ie=[vt[0]-j[0],vt[1]-j[1],vt[2]-j[2]],Zt=Math.hypot(...ie),ee=ie.map($e=>$e/Zt),Re=j.map(($e,on)=>$e+ee[on]*(Zt-.055));I(Se(j,Re,.047,.038,12),R.cloth,U);let Be=new Rn(.036,10,8);Be.scale(.78,1.45,.55),Be.applyQuaternion(new On().setFromUnitVectors(new z(0,-1,0),new z(...ee))),Be.translate(Re[0]+ee[0]*.045,Re[1]+ee[1]*.045,Re[2]+ee[2]*.045),I(Be,R.skin,B),I(ke(.016,Re[0]+ee[0]*.03-ct*.012,Re[1]+ee[1]*.03,Re[2]+ee[2]*.03+.022,1,1.6,1,6),R.skin,B)},Wt=x.arms||(Et?"table":"down");for(let ct of[-1,1])Wt==="table"?It(ct,[ct*.25,.86,.18],[ct*.14,.87,.44]):Wt==="work"?It(ct,[ct*.25,1.12+qt,.16],[ct*.1,1+qt,.4]):Wt==="spear"?It(ct,ct>0?[.27,1.1,.1]:[-.27,1.1,.08],ct>0?[.3,1.2,.24]:[-.24,1.02,.26]):Wt==="hold"&&ct>0?It(ct,[.26,1.1+qt,.14],[.24,1.18+qt,.36]):It(ct,[ct*.245,1.1+qt,-.01],[ct*.25,.84+qt,.03]);let $t=1.675+qt;I(Se([0,1.45+qt,-.005],[0,1.6+qt,.005],.056,.05,12),R.skin,B),I(ke(.104,0,$t+.012,-.004,.9,1.04,1,18),R.skin,B),I(ke(.079,0,$t-.058,.022,.98,.82,1.02,16),R.skin,B);{let ct=new vr(.02,.05,8);ct.rotateX(Math.PI/2+.35),ct.scale(1,1,.9),ct.translate(0,$t-.012,.1),I(ct,R.skin,B)}for(let ct of[-1,1]){I(ke(.024,ct*.093,$t-.005,-.004,.45,1,.8,8),R.skin,B),I(ke(.0155,ct*.034,$t+.012,.082,1,.72,.55,10),R.coat,Z),I(ke(.0085,ct*.034,$t+.012,.089,1,1,.6,8),R.coat,W);{let j=new Ie(.04,.009,.012);j.rotateZ(-ct*.12),j.translate(ct*.035,$t+.036,.091),I(j,R.coat,x.woman||x.hood?W:F)}}if(I(Tr(.034,.007,.01,0,$t-.052,.093),R.coat,pt),x.woman){let ct=new Rn(.12,16,10,Math.PI/2+1.05,Math.PI*2-2.1,0,2.3);ct.scale(.95,1.1,1),ct.translate(0,$t+.015,-.008),I(ct,R.cloth,Oe(x.veil||de.linen)),I(Se([0,$t-.05,-.055],[0,1.4+qt,-.1],.1,.17,14),R.cloth,Oe(x.veil||de.linen))}else if(x.hood){let ct=new Rn(.127,16,10,Math.PI/2+.95,Math.PI*2-1.9,0,2.2);ct.scale(.95,1.1,1),ct.translate(0,$t+.015,-.012),I(ct,R.cloth,Oe(x.hood)),I(xo([[.25,1.33],[.21,1.42],[.12,1.52],[0,1.55]].map(([j,vt])=>[j,vt+qt]),16),R.cloth,Oe(x.hood))}else{I(new Rn(.108,16,7,0,Math.PI*2,0,1.05).scale(.93,1.06,1.02).translate(0,$t+.014,-.004),R.coat,F);let ct=new Rn(.11,16,9,Math.PI/2+.95,Math.PI*2-1.9,0,2.05);ct.scale(.94,1.08,1),ct.translate(0,$t+.01,-.006),I(ct,R.coat,F),x.beard&&(I(ke(.074,0,$t-.07,.045,1.05,1.05,.82,14),R.coat,F),I(Tr(.06,.012,.014,0,$t-.038,.094),R.coat,F))}if(x.cloak){let ct=Et?.72:1.02,j=new nn(.215,Et?.28:.34,ct,20,1,!0,Math.PI*.36,Math.PI*1.28);j.scale(1,1,.82),j.translate(0,1.45+qt-ct/2,-.02),I(j,R.cloth,Oe(x.cloak)),I(ke(.026,.165,1.43+qt,.1),R.gold)}if(Wt==="spear"){I(Se([.3,.02,.27],[.3,2.35,.27],.02,.018),R.oak),I(Se([.3,2.35,.27],[.3,2.58,.27],.03,.002,5),R.iron);let ct=Xl.clone();ct.scale(1.15,1.15,1),ct.translate(-.29,1,.2),I(ct,x.shield||R.red)}Wt==="hold"&&x.jug&&I($l.clone().translate(.24,1.02+qt,.38),R.glaze),x.free||en.push([h,d,Et?.26:.3])}let nh=[];function ih(h,d={},y=1.1){let x=new Ni,b=(C,F)=>C.forEach((B,W)=>{let Z=cs(B);if(!Z)return;let pt=new De(Z,W);pt.castShadow=!0,F.add(pt)});sn=new Map,qn(0,0,0,Object.assign({},d,{y:0,free:!0,noLegs:!0})),b(sn,x);let w=[];if(!d.woman)for(let C of[-.095,.095]){sn=new Map,eh((B,W,Z)=>bt(B,W,null,!0,Z),0,-.92,Oe(d.hose||de.brown),Bs);let F=new Ni;F.position.set(C,.92,0),b(sn,F),x.add(F),w.push(F)}sn=null;let I=[],U=0;for(let C=0;C<h.length-1;C++){let F=Math.hypot(h[C+1][0]-h[C][0],h[C+1][1]-h[C][1]);I.push(F),U+=F}it.add(x),nh.push({grp:x,legs:w,path:h,segL:I,L:U,speed:y,s:o()*U,dir:1,wait:0,ph:o()*6,ry:0})}function Xf(h){for(let d of nh){if(d.wait>0){d.wait-=h,d.legs.forEach(pt=>{pt.rotation.x*=.85});continue}d.s+=d.dir*d.speed*h,(d.s>d.L||d.s<0)&&(d.s=Math.max(0,Math.min(d.L,d.s)),d.dir=-d.dir,d.wait=1.5+o()*4);let y=d.s,x=0;for(;x<d.segL.length-1&&y>d.segL[x];)y-=d.segL[x],x++;let[b,w]=d.path[x],[I,U]=d.path[x+1],C=d.segL[x]?y/d.segL[x]:0,F=b+(I-b)*C,B=w+(U-w)*C,Z=Math.atan2((I-b)*d.dir,(U-w)*d.dir)-d.ry;for(;Z>Math.PI;)Z-=2*Math.PI;for(;Z<-Math.PI;)Z+=2*Math.PI;d.ry+=Z*Math.min(1,h*6),d.ph+=h*d.speed*5.2,d.grp.position.set(F,Q(F,B)+Math.abs(Math.sin(d.ph))*.035,B),d.grp.rotation.y=d.ry,d.legs.forEach((pt,Et)=>{pt.rotation.x=Math.sin(d.ph+Et*Math.PI)*.42})}}function vo(h,d,y,x,b){let w=Gt(h,Q(h,d),d,y),I=Oe(x),U=Oe(1972501),C=(B,W,Z)=>bt(B,W,w.clone(),!1,Z),F=new Cs(.3,.85,4,12);F.rotateX(Math.PI/2),F.scale(1,1.12,1),F.translate(0,1.04,0),C(F,R.coat,I),C(ke(.3,0,1.08,.45,.95,1.05,1),R.coat,I),C(ke(.31,0,1.07,-.45,1,1.02,1),R.coat,I),C(Se([0,1.15,.55],[0,1.58,.88],.21,.13,9),R.coat,I),C(Se([0,1.66,.86],[0,1.36,1.13],.1,.07,9),R.coat,I),C(ke(.075,0,1.36,1.13,1,.9,1.1),R.coat,Oe(2761244));for(let B of[-1,1])C(Se([B*.05,1.7,.84],[B*.06,1.82,.82],.03,.005,5),R.coat,I);C(Se([0,1.28,.5],[0,1.74,.83],.045,.035,5),R.coat,U);for(let[B,W]of[[-.15,.48],[.15,.48],[-.15,-.5],[.15,-.5]])C(Se([B,.98,W],[B,.5,W+(W<0?-.04:0)],.085,.055),R.coat,I),C(Se([B,.5,W+(W<0?-.04:0)],[B,.06,W],.045,.042),R.coat,W>0&&x===7028002?Oe(1840658):I),C(ke(.055,B,.04,W+.01,1,.7,1.1),R.coat,U);C(Se([0,1.25,-.78],[0,.58,-.9],.07,.03),R.coat,U),b&&(C(Tr(.66,.04,.7,0,1.36,-.02),R.cloth,Oe(de.madder)),C(Tr(.5,.12,.56,0,1.42,-.02),R.coat,Bs)),en.push([h+Math.sin(y)*.2,d+Math.cos(y)*.2,.65])}function Ar(h,d,y,x,b,w){let I=Gt(h,w??Q(h,d),d,y),U=Oe(x),C=(B,W)=>bt(B,W,I.clone(),!1,U);if(b){let B=new Cs(.14,.42,4,10);B.rotateX(Math.PI/2),B.scale(1.15,.85,1),B.translate(0,.14,0),C(B,R.coat),C(Se([-.08,.07,.2],[-.06,.05,.5],.035,.03),R.coat),C(Se([.08,.07,.2],[.06,.05,.5],.035,.03),R.coat),C(ke(.17,.03,.17,-.24,1.1,.9,1.1),R.coat),C(ke(.16,0,.19,.2,1,1,1),R.coat),C(Se([0,.22,.3],[0,.2,.46],.08,.07),R.coat),C(ke(.085,0,.17,.5,1,.9,1.1),R.coat),C(Se([0,.15,.54],[0,.1,.7],.055,.025),R.coat);for(let W of[-1,1])C(Se([W*.05,.22,.48],[W*.1,.16,.42],.035,.01,4),R.coat);C(Se([.05,.12,-.34],[.2,.05,-.6],.03,.015),R.coat);return}let F=new Cs(.13,.42,4,10);F.rotateX(Math.PI/2),F.translate(0,.55,0),C(F,R.coat),C(ke(.16,0,.53,.2,.85,1.15,1),R.coat),C(Se([0,.6,.3],[0,.8,.42],.075,.06),R.coat),C(Se([0,.82,.4],[0,.74,.62],.07,.028),R.coat);for(let B of[-1,1])C(Se([B*.04,.86,.41],[B*.07,.84,.34],.03,.01,4),R.coat);for(let[B,W]of[[-.07,.22],[.07,.22],[-.07,-.25],[.07,-.25]])C(Se([B,.52,W],[B,.02,W+(W<0?-.05:.02)],.04,.022),R.coat);C(Se([0,.58,-.36],[0,.3,-.58],.025,.012),R.coat),en.push([h,d,.35])}function qf(h,d,y,x){let b=Gt(h,Q(h,d),d,y,0,0,.9+o()*.2),w=Oe(x<.12?4864556:x<.2?10853e3:15920351),I=Oe(x<.12?2760986:11838860),U=(F,B,W)=>bt(F,B,b.clone(),!0,W);U(ke(.4,0,.55,0,.82,.78,1.15,12),R.wool,w);let C=o()<.6;U(Se([0,.62,.3],C?[0,.42,.5]:[0,.72,.5],.16,.12),R.wool,w),U(Se(C?[0,.42,.5]:[0,.72,.5],C?[0,.2,.64]:[0,.74,.66],.085,.055),R.coat,I),U(ke(.075,0,C?.2:.74,C?.64:.66,.85,.9,1.1),R.coat,I);for(let F of[-1,1])U(Se([F*.05,C?.4:.78,C?.52:.55],[F*.13,C?.38:.76,C?.5:.52],.022,.01,4),R.coat,I);for(let[F,B]of[[-.13,.22],[.13,.22],[-.13,-.24],[.13,-.24]])U(Se([F,.35,B],[F,.01,B],.04,.03,5),R.coat,Oe(2761760))}function Yf(h,d,y){let x=Gt(h,Q(h,d),d,y),b=Oe(2038810),w=(C,F,B)=>bt(C,F,x.clone(),!0,B||b),I=new Cs(.4,1,4,12);I.rotateX(Math.PI/2),I.scale(1,1.08,1),I.translate(0,.98,0),w(I,R.coat);let U=o()<.5;w(Se([0,1.05,.7],U?[0,.45,1.05]:[0,1,1.05],.24,.17,9),R.coat),w(ke(.15,0,U?.35:.92,U?1.12:1.18,.9,1,1.25),R.coat);for(let C of[-1,1])w(Se([C*.1,U?.52:1.08,U?1.04:1.08],[C*.3,U?.6:1.2,U?1:1.04],.03,.01,5),R.coat,Oe(14076848));for(let[C,F]of[[-.2,.5],[.2,.5],[-.2,-.52],[.2,-.52]])w(Se([C,.8,F],[C,.02,F],.085,.055),R.coat);w(Se([0,1.2,-.85],[0,.45,-.95],.04,.03,5),R.coat)}function Zf(h,d,y){let x=Gt(h,Q(h,d),d,y,0,0,.9+o()*.2),b=(I,U,C)=>bt(I,U,x.clone(),!0,C),w=Oe(o()<.7?15921126:10130570);b(ke(.2,0,.3,0,.78,.72,1.25),R.coat,w),b(Se([0,.36,.18],[0,.62,.25],.05,.04),R.coat,w),b(ke(.055,0,.65,.27),R.coat,w),b(Se([0,.64,.3],[0,.62,.38],.022,.006,5),R.coat,Oe(14715434));for(let I of[-1,1])b(Se([I*.06,.16,0],[I*.06,0,.02],.015,.012,4),R.coat,Oe(14715434))}let Wa=Me;qn(44.4,-1.75,Math.PI/2,{arms:"spear",tunic:de.madder,hose:de.black,cloak:de.woad,beard:!0,h:1.03}),qn(44.4,2.65,Math.PI/2,{arms:"spear",tunic:de.woad,hose:de.brown,cloak:de.green,shield:R.red,h:1}),vo(36.2,6.6,-2.2,5912608,!0);let Xa=(h,d,y,x,b)=>qn(h,d,y,{sit:b?.76:.42,y:0,tunic:[de.madder,de.woad,de.green,de.weld,de.rust,de.plum][x%6],hose:de.black,cloak:b&&x%2?[de.woad,de.madder][x%2]:x%3===0?de.fawn:0,beard:x%3===1,woman:!b&&x%4===2,veil:x%8===2?de.linen:14274488});[-21.7,-20.7,-19.7,-17.9,-17].forEach((h,d)=>Xa(h,Wa-4.1+.75,Math.PI,d)),[-21.4,-20.4,-17.6].forEach((h,d)=>Xa(h,Wa+4.1-.75,0,d+5)),[-2.55,-1.75,1.75,2.55].forEach((h,d)=>Xa(Xn+1.55,Wa+h,Math.PI/2,d,!0)),qn(-16.8,-9.6,-Math.PI/2-.3,{arms:"hold",jug:!0,tunic:de.fawn,hose:de.grey}),qn(-14.6,-13.9,-Math.PI/2+.5,{tunic:de.green,cloak:de.madder,beard:!0,hair:9075304}),Ar(-17.4,-11,-2.3,9401428,!0,0),Ar(-21.3,-12.6,1.2,4865846,!0,0),qn(-25.95,13.35,Math.atan2(-.85,.65),{arms:"work",tunic:de.brown,hose:de.grey,hood:de.fawn}),qn(-23.4,12.85,Math.PI,{arms:"work",woman:!0,tunic:de.weld,veil:14274488}),vo(4.6,18.6,Math.PI/2,7028002),vo(12.4,18.9,-Math.PI/2+.2,9407104),vo(15.2,18.7,-Math.PI/2-.15,2827296),qn(10.6,18.3,Math.PI/2+.3,{tunic:de.fawn,hose:de.brown,hood:de.green}),qn(9.25,3.55,-2.5,{woman:!0,tunic:de.woad,veil:14274488}),bt(new nn(.14,.11,.26,10),R.oak,Gt(9.55,.13,3.95)),qn(-8.2,6.35,Math.PI,{arms:"work",tunic:de.rust,hose:de.brown}),Ar(32,20,.6,14208440),Ar(34.2,19.4,-1.9,5917244),Ar(33.4,21.5,2.6,11569760,!0);for(let h=0;h<7;h++)Zf(-34.6+o()*3.6,19.6+o()*5,o()*6.3);for(let h=0;h<46;h++){let d=o()*6.3,y=Math.sqrt(o())*26;qf(-82+Math.cos(d)*y*1.3,58+Math.sin(d)*y,o()*6.3,o())}qn(-70,46,-.9,{tunic:de.grey,hose:de.brown,cloak:de.fawn,hood:de.brown,free:!0}),ih([[42,.4],[24,1.5],[12,1]],{tunic:de.brown,hose:de.grey,hood:de.fawn},.9),ih([[-58,40],[-90,58],[-122,70]],{woman:!0,tunic:de.weld,veil:14274488},.85);for(let h=0;h<9;h++)Yf(98+o()*26,-62+o()*16,o()*6.3);{let h=new Set;for(let d of L)for(let y=0;y<4;y++){let x=d[y],b=d[(y+1)%4],w=[x,b].map(Z=>Z.map(pt=>pt.toFixed(1)).join(",")).sort().join("|");if(h.has(w))continue;h.add(w);let I=(x[0]+b[0])/2,U=(x[1]+b[1])/2;if(Math.hypot(I,U)>480||Math.hypot(I,U)<100)continue;let C=(Math.atan2(I,-U)*180/Math.PI+360)%360;if(o()<.45||C>95&&C<135||C>200&&C<250)continue;let F=Math.hypot(b[0]-x[0],b[1]-x[1]),B=-Math.atan2(b[1]-x[1],b[0]-x[0]),W=Math.ceil(F/8);for(let Z=0;Z<W;Z++){let pt=Z/W,Et=(Z+1)/W,qt=x[0]+(b[0]-x[0])*pt,It=x[1]+(b[1]-x[1])*pt,Wt=x[0]+(b[0]-x[0])*Et,$t=x[1]+(b[1]-x[1])*Et,ct=(Q(qt,It)+Q(Wt,$t))/2,j=F/W+.05,vt=new Ie(j,1,1.3),Bt=vt.attributes.uv;for(let Zt=0;Zt<Bt.count;Zt++)Bt.setXY(Zt,Bt.getX(Zt)*j/2.2,Bt.getY(Zt)*.45);bt(vt,R.stone,Gt((qt+Wt)/2,ct+.32,(It+$t)/2,B),!0);let ie=new Ie(j,.3,1.2);bt(ie,R.turf,Gt((qt+Wt)/2,ct+.92,(It+$t)/2,B),!0)}Ue.push([x[0],x[1],b[0],b[1],.65])}}for(let[h,d]of ae){let y=cs(d,!1);if(!y)continue;let x=new De(y,h);x.castShadow=x.receiveShadow=!0,x.matrixAutoUpdate=!1,it.add(x)}ae.clear();{let h=[],d=s?96:160,y=0,x=.9;for(;y<900;)h.push(y),y+=x,x*=y<60?1:1.045;h.push(900);let b=[],w=[],I=[];for(let W=0;W<h.length;W++)for(let Z=0;Z<(W?d:1);Z++){let pt=Z/d*Math.PI*2,Et=Math.cos(pt)*h[W],qt=Math.sin(pt)*h[W];b.push(Et,Q(Et,qt),qt),w.push(Et/3,qt/3)}let U=(W,Z)=>W===0?0:1+(W-1)*d+Z%d;for(let W=0;W<h.length-1;W++)for(let Z=0;Z<d;Z++)W===0?I.push(0,U(1,Z+1),U(1,Z)):I.push(U(W,Z),U(W,Z+1),U(W+1,Z),U(W,Z+1),U(W+1,Z+1),U(W+1,Z));let C=new je;C.setAttribute("position",new me(b,3)),C.setAttribute("uv",new me(w,2)),C.setIndex(I),C.computeVertexNormals();let F=new ti({map:Qt,roughness:1});F.onBeforeCompile=W=>{W.uniforms.splat={value:te},W.uniforms.earth={value:Le},W.uniforms.landC={value:O},W.uniforms.fields={value:Y},W.vertexShader=W.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <worldpos_vertex>",`#include <worldpos_vertex>
vW = (modelMatrix * vec4(transformed, 1.)).xyz;`),W.fragmentShader=W.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW; uniform sampler2D splat, earth, landC, fields;`).replace("#include <map_fragment>",`
          vec2 suv = vW.xz / ${At.toFixed(1)} + .5;
          float wornA = texture2D(splat, suv).r * step(0., suv.x) * step(suv.x, 1.) * step(0., suv.y) * step(suv.y, 1.);
          vec3 g1 = texture2D(map, vMapUv).rgb, g2 = texture2D(map, vMapUv * .21 + .37).rgb, e = texture2D(earth, vMapUv * .8).rgb;
          vec3 gr = mix(g1, g2, .45) * (0.86 + .28 * texture2D(map, vMapUv * .031).g);
          gr = mix(vec3(dot(gr, vec3(.3, .55, .15))), gr, .8);
          float d = length(vW.xz);
          vec3 far = texture2D(landC, vec2(vW.x, -vW.z) / ${(2*Gi).toFixed(1)} + .5).rgb * 1.08;
          vec3 fc = texture2D(fields, vW.xz / ${Si.toFixed(1)} + .5).rgb;
          float lum = dot(mix(g1, g2, .45), vec3(.3, .55, .15)) / .36;
          vec3 fld = fc * mix(1., lum, .55) * 1.1;
          vec3 c = mix(gr, fld, smoothstep(70., 130., d));
          c = mix(c, e, smoothstep(.15, .7, wornA));
          c = mix(c, far, smoothstep(620., 880., d));
          diffuseColor.rgb *= c;`)};let B=new De(C,F);B.receiveShadow=!0,it.add(B)}{let h=s?192:384,d=new _n(2*Gi,2*Gi,h-1,h-1);d.rotateX(-Math.PI/2);let y=d.attributes.position;for(let w=0;w<y.count;w++){let I=y.getX(w),U=y.getZ(w),C=Math.hypot(I,U),F=X(I,U)-Ba-K(C);F-=4*(1-Ds(820,1100,C)),y.setY(w,Math.max(F,-Ba-K(C)-25))}d.computeVertexNormals();let x=new ti({map:O,normalMap:V,normalMapType:Fl,roughness:1}),b=new De(d,x);it.add(b)}let gi=new z().setFromSphericalCoords(1,Hi.degToRad(90-ls[1]),Math.PI-Hi.degToRad(ls[0]));gi.set(Math.sin(Hi.degToRad(ls[0]))*Math.cos(Hi.degToRad(ls[1])),Math.sin(Hi.degToRad(ls[1])),-Math.cos(Hi.degToRad(ls[0]))*Math.cos(Hi.degToRad(ls[1])));let sh={time:{value:0},sunDir:{value:gi},deep:{value:new pe(1520711)},skyC:{value:new pe(7310246)},fogC:{value:dt},fogD:{value:it.fog.density}};{let h=new _n(2*Gi*2.5,2*Gi*2.5,200,200);h.rotateX(-Math.PI/2);{let x=h.attributes.position;for(let b=0;b<x.count;b++)x.setY(b,-K(Math.hypot(x.getX(b),x.getZ(b))))}let d=new Mn({uniforms:sh,transparent:!0,depthWrite:!0,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time,fogD;uniform vec3 sunDir,deep,skyC,fogC;varying vec3 vW;
        float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
        float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
        vec2 g(vec2 p){float e=.1;return vec2(n(p+vec2(e,0))-n(p-vec2(e,0)),n(p+vec2(0,e))-n(p-vec2(0,e)))/(2.*e);}
        void main(){
#include <logdepthbuf_fragment>
vec3 V=cameraPosition-vW;float d=length(V);V/=d;
          vec2 p=vW.xz*.035;vec2 s=g(p+vec2(time*.06,time*.04))*.5+g(p*2.7-vec2(time*.09,0.))*.3+g(p*7.3+vec2(0.,time*.15))*.2;
          float k=clamp(1.-d/9000.,0.,1.);vec3 N=normalize(vec3(-s.x*.35*k,1.,-s.y*.35*k));
          float fr=.03+.6*pow(1.-max(dot(N,V),0.),5.);
          vec3 R=reflect(-V,N);float sp=pow(max(dot(R,sunDir),0.),220.)*5.+pow(max(dot(R,sunDir),0.),18.)*.25;
          vec3 c=mix(deep,skyC,fr)+vec3(1.,.86,.62)*sp;
          float f=1.-exp(-pow(fogD*d,2.));c=mix(c,fogC,f);
          gl_FragColor=vec4(c,1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }`}),y=new De(h,d);y.position.y=-Ba+.3,y.renderOrder=-1,it.add(y)}let Rr=new br;Rr.scale.setScalar(7e4);let Cr=Rr.material.uniforms;Cr.turbidity.value=2.6,Cr.rayleigh.value=1.7,Cr.mieCoefficient.value=.0028,Cr.mieDirectionalG.value=.8,Cr.sunPosition.value.copy(gi),Rr.renderOrder=-2,Rr.material.depthTest=!1,it.add(Rr);{let h=new _r(u),d=new eo,y=new br;y.scale.setScalar(60),y.material.uniforms.sunPosition.value.copy(gi),y.material.uniforms.turbidity.value=2.6,y.material.uniforms.rayleigh.value=1.7,y.material.uniforms.mieCoefficient.value=.0028,d.add(y);let x=new De(new xr(50,24).rotateX(-Math.PI/2),new Ts({color:3951148}));x.position.y=-1,d.add(x),it.environment=h.fromScene(d,.04).texture,h.dispose()}let rh={time:{value:0},sunDir:{value:gi}};{let h=new _n(12e4,12e4);h.rotateX(Math.PI/2);let d=new Mn({uniforms:rh,transparent:!0,depthWrite:!1,side:un,fog:!1,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time;uniform vec3 sunDir;varying vec3 vW;
        float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
        float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
        float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+17.;a*=.5;}return v;}
        void main(){
#include <logdepthbuf_fragment>
vec2 p=vW.xz/2600.+vec2(time*.004,time*.002);
          float c=fbm(p),c2=fbm(p+sunDir.xz*.06);
          float cov=smoothstep(.54,.78,c);
          float lit=clamp(.55+(c-c2)*5.,0.,1.2);
          vec3 col=mix(vec3(.55,.58,.64),vec3(1.,.95,.86),lit);
          float d=length(vW.xz-cameraPosition.xz);
          float fade=1.-smoothstep(16000.,52000.,d);
          gl_FragColor=vec4(col*1.6,cov*.92*fade);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }`}),y=new De(h,d);y.position.y=1500,y.renderOrder=1,it.add(y)}let oh=h=>{h.fragmentShader=h.fragmentShader.replace("#include <normal_fragment_begin>",ye.normal_fragment_begin.replace("normal *= faceDirection;",""))},ah={time:{value:0}};{let[h,d]=lt(128),[y,x]=lt(128);d.fillStyle="#76844f",d.fillRect(0,0,128,128),x.fillStyle="#000",x.fillRect(0,0,128,128);for(let It=0;It<70;It++){let Wt=6+o()*116,$t=(o()-.5)*34,ct=50+o()*74,j=130+o()*90;d.strokeStyle=`rgb(${j*.68|0},${j*.82|0},${j*.46|0})`,d.lineWidth=x.lineWidth=1.2+o()*2,x.strokeStyle="#fff";for(let vt of[d,x])vt.beginPath(),vt.moveTo(Wt,128),vt.quadraticCurveTo(Wt+$t*.3,128-ct*.6,Wt+$t,128-ct),vt.stroke()}for(let It=0;It<6;It++){d.fillStyle=`rgb(${170+o()*50},${150+o()*40},90)`;let Wt=10+o()*108,$t=10+o()*40;x.fillStyle="#fff";for(let ct of[d,x])ct.beginPath(),ct.ellipse(Wt,$t,2.5,7,o()-.5,0,7),ct.fill()}let b=ht(h),w=ht(y,null,!1);b.wrapS=b.wrapT=w.wrapS=w.wrapT=Un;let I=new _n(.6,.42);I.translate(0,.2,0);let U=I.clone().rotateY(Math.PI/2),C=I.clone().rotateY(Math.PI/4),F=cs([I,U,C]);F.setAttribute("normal",new me(new Float32Array(F.attributes.position.count*3).map((It,Wt)=>Wt%3===1?1:0),3));let B=new ti({map:b,alphaMap:w,alphaTest:.5,side:un,roughness:1});B.onBeforeCompile=It=>{It.uniforms.time=ah.time,oh(It),It.vertexShader=It.vertexShader.replace("#include <common>",`#include <common>
uniform float time;`).replace("#include <begin_vertex>",`#include <begin_vertex>
        vec4 ip = instanceMatrix * vec4(0.,0.,0.,1.);
        float sw = sin(time * 1.7 + ip.x * .23 + ip.z * .17) * .5 + sin(time * 3.1 + ip.x * .7) * .25;
        transformed.x += sw * .12 * position.y; transformed.z += sw * .06 * position.y;`)};let W=new no(F,B,v.grass),Z=new Ne,pt=new pe,Et=0,qt=0;for(;Et<v.grass&&qt++<v.grass*6;){let It=5+Math.pow(o(),1.6)*70,Wt=o()*Math.PI*2,$t=Math.cos(Wt)*It,ct=Math.sin(Wt)*It;if(le($t,ct)>.25||ue($t,ct,1.2)||Ue.some(([vt,Bt,ie,Zt,ee])=>{let Re=ie-vt,Be=Zt-Bt,$e=Re*Re+Be*Be||1,on=Bn((($t-vt)*Re+(ct-Bt)*Be)/$e,0,1);return Math.hypot($t-vt-Re*on,ct-Bt-Be*on)<ee+.5}))continue;let j=.6+o()*.9;Z.compose(new z($t,Q($t,ct)-.02,ct),new On().setFromEuler(new os(0,o()*6.3,0)),new z(j,j*(.7+o()*.6),j)),W.setMatrixAt(Et,Z),W.setColorAt(Et,pt.setHSL(.19+o()*.05,.25+o()*.15,.42+o()*.16)),Et++}W.count=Et,W.receiveShadow=!0,it.add(W)}{let[h,d]=lt(128),[y,x]=lt(128);d.fillStyle="#4d6a2c",d.fillRect(0,0,128,128),x.fillStyle="#000",x.fillRect(0,0,128,128);for(let It=0;It<1500;It++){let Wt=80+o()*100,$t=o()*6.28,ct=Math.sqrt(o())*60,j=64+Math.cos($t)*ct,vt=64+Math.sin($t)*ct,Bt=3+o()*3,ie=1.5+o()*2,Zt=o()*3;d.fillStyle=`rgb(${Wt*.58|0},${Wt*.9|0},${Wt*.34|0})`,x.fillStyle="#fff";for(let ee of[d,x])ee.beginPath(),ee.ellipse(j,vt,Bt,ie,Zt,0,7),ee.fill()}let b=ht(h),w=ht(y,null,!1),I=new ti({map:b,alphaMap:w,alphaTest:.5,side:un,roughness:.9});I.onBeforeCompile=oh;let U=new Ta(1,2),C=[],F=[],B=[[62,-60],[70,-20],[-75,-55],[-85,20],[-104,72],[40,75],[95,40],[-110,-15],[20,-85],[-30,90],[120,-40],[-140,-70],[150,62],[-60,-95],[85,85],[-96,44],[58,98],[130,70],[-120,100],[10,120]],W=[Math.cos(Hi.degToRad(ls[0]))*0+.5,.35];for(let[It,Wt]of B){let $t=Q(It,Wt),ct=2.2+o()*2.2,j=It+W[0]*ct*.45,vt=Wt-W[1]*ct*.45,Bt=$t+ct*1,ie=new nn(.12*ct/2.4,.3*ct/2.4,ct*1.05,6);ie.translate(0,ct*.52,0),ie.rotateZ(-.28),ie.rotateY(.6),ie.translate(It,$t,Wt),F.push(ie);for(let Zt=0;Zt<12;Zt++){let ee=U.clone(),Re=ct*(.38+o()*.3),Be=(o()-.35)*ct*1,$e=(o()-.35)*ct*.75,on=(o()-.5)*ct*1;ee.scale(Re*1.1,Re*.95,Re*1.1),ee.translate(j+Be,Bt+$e,vt+on);let be=ee.attributes.position,Xe=new Float32Array(be.count*3);for(let qe=0;qe<be.count;qe++){let Fn=new z(be.getX(qe)-j,(be.getY(qe)-Bt)*1.4,be.getZ(qe)-vt).normalize();Xe.set([Fn.x,Fn.y,Fn.z],qe*3)}ee.setAttribute("normal",new yn(Xe,3)),C.push(ee)}}let Z=cs(C.map(It=>It.index?It.toNonIndexed():It)),pt=Z.attributes.uv;for(let It=0;It<pt.count;It++)pt.setXY(It,pt.getX(It)*3,pt.getY(It)*3);let Et=new De(Z,I);Et.castShadow=Et.receiveShadow=!0,it.add(Et);let qt=new De(cs(F),new ti({map:_t,color:9076848,roughness:.9}));qt.castShadow=!0,it.add(qt);for(let[It,Wt]of B)en.push([It,Wt,.5])}let ch=s?7:12,Pr=[],lh=[];{let h=new ti({color:15790057,roughness:.7,side:un}),d=new Qn;d.moveTo(0,.13),d.lineTo(.3,.11),d.lineTo(.74,-.03),d.lineTo(.6,-.08),d.lineTo(.3,-.1),d.lineTo(0,-.1);let y=new Ra(d);y.rotateX(Math.PI/2);let x=y.clone();x.scale(-1,1,1);let b=new pe(3815996),w=new pe(1,1,1);for(let C of[y,x]){let F=C.attributes.position,B=new Float32Array(F.count*3);for(let W=0;W<F.count;W++){let Z=Math.abs(F.getX(W))>.58?b:w;B.set([Z.r,Z.g,Z.b],W*3)}C.setAttribute("color",new me(B,3))}let I=h.clone();I.vertexColors=!0;let U=new Rn(.065,8,6);U.scale(1,.9,3.4);for(let[C,F]of[[U,h],[y,I],[x,I]]){let B=new no(C,F,ch);B.frustumCulled=!1,it.add(B),Pr.push(B)}for(let C=0;C<ch;C++)lh.push({c:[(o()-.5)*140,16+o()*34,(o()-.5)*140],r:25+o()*70,w:(o()<.5?-1:1)*(.09+o()*.08),a:o()*6.3,ph:o()*9})}let yo=new Ne,hh=new Ne,uh=new On,$f=new os,fh=new z,Jf=new z(1.4,1.4,1.4);function Kf(h){lh.forEach((d,y)=>{let x=d.a+h*d.w,b=Math.sign(d.w);fh.set(d.c[0]+Math.cos(x)*d.r,d.c[1]+Math.sin(h*.3+d.ph)*3,d.c[2]+Math.sin(x)*d.r),uh.setFromEuler($f.set(0,Math.atan2(-Math.sin(x)*b,Math.cos(x)*b),-b*.32,"YXZ")),yo.compose(fh,uh,Jf),Pr[0].setMatrixAt(y,yo);let w=Math.sin(h*7.5+d.ph)*.5*(Math.sin(h*.5+d.ph)>.25?1:.12)+.1;Pr[1].setMatrixAt(y,hh.makeRotationZ(w).premultiply(yo)),Pr[2].setMatrixAt(y,hh.makeRotationZ(-w).premultiply(yo))});for(let d of Pr)d.instanceMatrix.needsUpdate=!0}let Yn=new La(16769723,3.3);Yn.position.copy(gi).multiplyScalar(120),it.add(Yn,Yn.target),Yn.castShadow=!0,Yn.shadow.mapSize.set(v.shadow,v.shadow),Object.assign(Yn.shadow.camera,{left:-38,right:38,top:38,bottom:-38,near:1,far:300}),Yn.shadow.bias=-5e-4,Yn.shadow.normalBias=.04,Yn.shadow.radius=3;let dh=new Pa(12374783,4998195,.15);it.add(dh);let ni=new as(16747068,60,0,2);ni.position.set(Wn,1,Me),it.add(ni),v.fireShadow&&(ni.castShadow=!0,ni.shadow.mapSize.set(512,512),ni.shadow.bias=-.004,ni.shadow.camera.near=.3,ni.shadow.camera.far=22,ni.shadow.radius=4);let ph=new as(16754784,9,0,2);ph.position.set(Xn+2.4,2.4,Me),it.add(ph);let qa=new as(16751178,6,0,2);qa.position.set(Nn[2],3.4,Me),it.add(qa);let Ya=new as(16747068,22,0,2);Ya.position.set(pi,.9,mi),it.add(Ya);let Za=new as(16749638,9,0,2);Za.position.set(-2.4,1.1,-19.4),it.add(Za);let mh={time:{value:0}},jf=new Mn({uniforms:mh,transparent:!0,depthWrite:!1,blending:fr,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
attribute vec4 off;varying vec2 vU;varying float vS;void main(){vU=uv;vS=off.w;vec3 c=off.xyz;vec4 mv=modelViewMatrix*vec4(c,1.);mv.xy+=position.xy*off.w;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time;varying vec2 vU;varying float vS;
      float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
      float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
      void main(){
#include <logdepthbuf_fragment>
vec2 p=vU;float t=time*2.2+vS*31.;
        float q=n(vec2(p.x*4.+vS*9.,p.y*3.-t*1.6))*.6+n(vec2(p.x*9.,p.y*7.-t*2.6))*.4;
        float w=1.-abs(p.x-.5)*2.;float shape=w*(1.-p.y)*1.6-q*.75-p.y*.35;
        float a=smoothstep(.05,.45,shape);
        vec3 c=mix(vec3(1.,.28,.04),vec3(1.,.82,.45),smoothstep(.25,.9,shape));
        gl_FragColor=vec4(c*a*1.8,a);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`});function Qf(h,d){let y=new po,x=new _n(1,1);x.translate(0,.5,0),y.setIndex(x.index),y.setAttribute("position",x.attributes.position),y.setAttribute("uv",x.attributes.uv),y.setAttribute("off",new zi(new Float32Array(h.flat()),4)),y.instanceCount=h.length;let b=new De(y,d);return b.frustumCulled=!1,b.renderOrder=3,it.add(b),b}let Ir=[];for(let h=0;h<6;h++)Ir.push([Wn+(o()-.5)*.7,.02,Me+(o()-.5)*.5,.7+o()*.4]);for(let h=0;h<3;h++)Ir.push([pi+(o()-.5)*.4,.02,mi+(o()-.5)*.4,.45+o()*.2]);for(let[h,d]of Jl)Ir.push([h,3.25,d,.3]);Ir.push([-2.4,.66,-19.4,.32]),Qf(Ir,jf);let gh=new Ts({color:16734746});{let h=new De(new xr(.8,20).rotateX(-Math.PI/2),gh);h.scale.set(1.2,1,1),h.position.set(Wn,.04,Me),it.add(h);let d=h.clone();d.scale.set(.55,1,.55),d.position.set(pi,.04,mi),it.add(d);let y=[];for(let b=0;b<6;b++)y.push(new nn(.07,.09,1.2,6).rotateZ(Math.PI/2-.18).rotateY(b*1.05).translate(Wn,.14,Me));let x=new De(cs(y),new ti({color:2759184,emissive:4198916,roughness:1}));it.add(x)}let $a={time:{value:0},light:{value:1}},td=new Mn({uniforms:$a,transparent:!0,depthWrite:!1,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
uniform float time;attribute vec4 off;attribute vec3 rise;varying vec2 vU;varying float vA;
      void main(){vU=uv;float life=fract(time/rise.z+off.w);vec3 c=off.xyz;
        float ht=life*rise.x;c.y+=ht;c.x+=sin(life*6.+off.w*30.)*.5*life+life*rise.y;c.z+=cos(life*5.+off.w*20.)*.4*life;
        float sz=.6+life*2.4;vA=sin(life*3.14159)*.55;
        vec4 mv=modelViewMatrix*vec4(c,1.);mv.xy+=(position.xy)*sz;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float light;varying vec2 vU;varying float vA;
      void main(){
#include <logdepthbuf_fragment>
vec2 p=vU-.5;float d=length(p);float a=smoothstep(.5,.0,d)*vA;
        a*=.75+.25*sin(p.x*13.+p.y*9.);gl_FragColor=vec4(vec3(.72,.7,.68)*light,a*.42);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`});{let h=new _n(1,1),d=new po;d.setIndex(h.index),d.setAttribute("position",h.attributes.position),d.setAttribute("uv",h.attributes.uv);let y=[],x=[];for(let w=0;w<26;w++)y.push(Wn,1.2,Me,w/26),x.push(7.6,.4,9);for(let w=0;w<18;w++)y.push(Wn+.5,We.ridge+1.4,Me,w/18),x.push(14,6,14);for(let w=0;w<14;w++)y.push(pi+1.5,wr.ridge+1.3,mi,w/14),x.push(12,5,12);for(let[w,I]of jl.slice(0,4))for(let U=0;U<6;U++)y.push(w,Q(w,I)+4.6,I,U/6),x.push(10,4,10);d.setAttribute("off",new zi(new Float32Array(y),4)),d.setAttribute("rise",new zi(new Float32Array(x),3)),d.instanceCount=y.length/4;let b=new De(d,td);b.frustumCulled=!1,b.renderOrder=4,it.add(b)}let Ja={time:{value:0},k:{value:1}};{let h=new Mn({uniforms:Ja,transparent:!0,depthWrite:!1,blending:fr,side:un,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){vU=uv;vL=position.z;vN=normalMatrix*normal;vec4 mv=modelViewMatrix*vec4(position,1.);vV=mv.xyz;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time,k;varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){
#include <logdepthbuf_fragment>
float a=(1.-smoothstep(0.,1.,vL))*smoothstep(0.,.08,vL);float e=smoothstep(0.,.25,vU.x)*smoothstep(1.,.75,vU.x);a*=smoothstep(.12,.85,abs(dot(normalize(vN),normalize(-vV))))*smoothstep(.6,3.,length(vV));gl_FragColor=vec4(vec3(1.,.86,.62)*a*e*.05*k,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`}),d=[],y=gi.clone().negate(),x=(b,w,I,U,C,F,B)=>{if(gi.x*F+gi.z*B<=.05)return;let W=Math.min(9,(w+C*.5)/Math.max(.15,-y.y))*1.15,Z=new Ie(U,C,1,1,1,1);Z.translate(0,0,.5);let pt=Z.attributes.position;for(let It=0;It<pt.count;It++){let Wt=pt.getZ(It);pt.setXYZ(It,pt.getX(It),pt.getY(It),Wt)}let Et=new De(Z,h),qt=new Ne().lookAt(new z(0,0,0),y.clone().multiplyScalar(-1),new z(0,1,0));Et.quaternion.setFromRotationMatrix(qt),Et.scale.set(1,1,W),Et.position.set(b,w,I),Et.renderOrder=2,it.add(Et),d.push(Et)};for(let b of ln)b.x<6&&b.z<-4&&b.y<6&&x(b.x-b.nx*.3,b.y,b.z-b.nz*.3,b.w*.9,b.h*.85,b.nx,b.nz);x(We.x0+.45,4.9,Me,.7,1.2,-1,0),x(-4.4,1.9,Ei.z1-.45,.6,.9,0,1),x(-1.6,1.9,Ei.z1-.45,.6,.9,0,1),x(-4.4,1.9,Ei.z1-.45,.01,.01,0,1)}let _h=[];for(let h=0;h<160;h++)_h.push(Wn-7+o()*14,.3+o()*4.5,Me-4+o()*8);let Ka=new ya(new je().setAttribute("position",new me(_h,3)),new io({color:16767392,size:.022,transparent:!0,opacity:.55,depthWrite:!1,blending:fr}));it.add(Ka);let Zn=t.stops.filter(h=>Er[h.id]),ja=[],ed=new ti({color:15909198,emissive:13144090,emissiveIntensity:1.4,roughness:.3,metalness:.4});Zn.forEach((h,d)=>{let[[y,x],[b,w,I]]=Er[h.id],U=b-y,C=I-x,F=Math.hypot(U,C),B=new De(new Aa(.16),ed),W=y+U/F*1.8,Z=x+C/F*1.8;B.position.set(W,Q(W,Z)+2.05,Z),B.userData.i=d,B.userData.y=B.position.y,it.add(B),ja.push(B)});let Tt={x:70,z:6,yaw:Math.PI/2,pitch:0,vx:0,vz:0},vn={yaw:Tt.yaw,pitch:0},nd=(h,d)=>h>We.ix0-.1&&h<We.ix0+go&&d>We.iz0&&d<We.iz1,Qa=(h,d)=>1.62+(nd(h,d)?.32:0)+Q(h,d);function id(h,d){for(let b=0;b<2;b++){for(let[w,I,U,C,F]of Ue){let B=U-w,W=C-I,Z=B*B+W*W||1e-6,pt=Bn(((h-w)*B+(d-I)*W)/Z,0,1),Et=w+B*pt,qt=I+W*pt,It=h-Et,Wt=d-qt,$t=Math.hypot(It,Wt),ct=.32+F;$t<ct&&$t>1e-6&&(h=Et+It/$t*ct,d=qt+Wt/$t*ct)}for(let[w,I,U]of en){let C=h-w,F=d-I,B=Math.hypot(C,F),W=.32+U;B<W&&B>1e-6&&(h=w+C/B*W,d=I+F/B*W)}}let x=Math.hypot(h,d);return x>260&&(h*=260/x,d*=260/x),[h,d]}let sd=(h,d,y,x)=>Ue.some(([b,w,I,U,C])=>{let F=(y-h)*(U-w)-(x-d)*(I-b);if(Math.abs(F)<1e-9)return!1;let B=((b-h)*(U-w)-(w-d)*(I-b))/F,W=((b-h)*(x-d)-(w-d)*(y-h))/F;return B>0&&B<1&&W>=0&&W<=1&&C>.1}),ve=null,Ee=null,_i=!0;function Lr(){if(ve){_i&&ve.state==="suspended"&&ve.resume();return}if(!_i)return;try{ve=new(window.AudioContext||window.webkitAudioContext)}catch{return}let h=ve.sampleRate,d=ve.createBuffer(1,h*4,h),y=d.getChannelData(0),x=0,b=0,w=0;for(let Z=0;Z<y.length;Z++){let pt=Math.random()*2-1;x=.99765*x+pt*.099,b=.963*b+pt*.2965,w=.57*w+pt*1.0527,y[Z]=(x+b+w+pt*.1848)*.2}let I=ve.createGain();I.gain.value=.9,I.connect(ve.destination);let U=(Z,pt,Et="bandpass")=>{let qt=ve.createBufferSource();qt.buffer=d,qt.loop=!0,qt.playbackRate.value=.5+Math.random()*.1;let It=ve.createBiquadFilter();It.type=Et,It.frequency.value=Z,It.Q.value=pt;let Wt=ve.createGain();return Wt.gain.value=0,qt.connect(It),It.connect(Wt),Wt.connect(I),qt.start(),{g:Wt,f:It}},C=U(500,.6),F=U(260,.4,"lowpass"),B=U(180,.7,"lowpass"),W=[U(420,1.4),U(950,1.6)];Ee={wind:C,sea:F,rumble:B,master:I,talk:W,crackT:0,harpT:2,note:0,talkT:0,larkT:3,larkOn:0,gullT:4,bleatT:5,barkT:6}}function rd(h){let d=.02+Math.random()*.05,y=ve.createBuffer(1,Math.ceil(ve.sampleRate*d),ve.sampleRate),x=y.getChannelData(0);for(let U=0;U<x.length;U++)x[U]=(Math.random()*2-1)*Math.pow(1-U/x.length,3);let b=ve.createBufferSource();b.buffer=y;let w=ve.createBiquadFilter();w.type="highpass",w.frequency.value=900+Math.random()*2500;let I=ve.createGain();I.gain.value=h*(.2+Math.random()*.5),b.connect(w),w.connect(I),I.connect(Ee.master),b.start()}function Mo(h,d,y,x,b,w,I=2,U=0){let C=ve.currentTime,F=ve.createOscillator(),B=ve.createGain(),W=ve.createBiquadFilter();if(F.type=h,F.frequency.setValueAtTime(d,C),F.frequency.exponentialRampToValueAtTime(y,C+x*.7),U){let Z=ve.createOscillator(),pt=ve.createGain();Z.frequency.value=7+Math.random()*2,pt.gain.value=U,Z.connect(pt),pt.connect(F.frequency),Z.start(C),Z.stop(C+x+.05)}W.type="bandpass",W.frequency.value=w||d,W.Q.value=I,B.gain.setValueAtTime(0,C),B.gain.linearRampToValueAtTime(b,C+Math.min(.03,x*.2)),B.gain.exponentialRampToValueAtTime(5e-4,C+x),F.connect(W),W.connect(B),B.connect(Ee.master),F.start(C),F.stop(C+x+.05)}let xh=[146.83,164.81,174.61,196,220,246.94,261.63,293.66,329.63,349.23,392],vh=[7,5,4,5,7,7,8,7,5,4,2,4,5,4,2,0,2,4,5,7,5,4,2,4];function yh(h,d){let y=ve.sampleRate,x=Math.round(y/h),b=Math.ceil(y*2.6),w=ve.createBuffer(1,b,y),I=w.getChannelData(0),U=new Float32Array(x);for(let Z=0;Z<x;Z++)U[Z]=Math.random()*2-1;let C=0;for(let Z=0;Z<b;Z++){let pt=(C+1)%x,Et=(U[C]+U[pt])*.4985;I[Z]=U[C],U[C]=Et,C=pt}let F=ve.createBufferSource();F.buffer=w;let B=ve.createGain();B.gain.value=d;let W=ve.createBiquadFilter();W.type="lowpass",W.frequency.value=2600,F.connect(W),W.connect(B),B.connect(Ee.master),F.start()}function od(h){if(!ve||!Ee)return;let d=.07+Math.random()*.04,y=ve.createBuffer(1,Math.ceil(ve.sampleRate*d),ve.sampleRate),x=y.getChannelData(0);for(let U=0;U<x.length;U++)x[U]=(Math.random()*2-1)*Math.pow(1-U/x.length,h>.5?5:2.2);let b=ve.createBufferSource();b.buffer=y;let w=ve.createBiquadFilter();w.type=h>.5?"bandpass":"lowpass",w.frequency.value=h>.5?700+Math.random()*300:420+Math.random()*380,w.Q.value=h>.5?1.6:.7;let I=ve.createGain();I.gain.value=(h>.5?.2:.15)*(.75+Math.random()*.4),b.connect(w),w.connect(I),I.connect(Ee.master),b.start()}function ad(h){if(!ve||!Ee)return;let d=ve.currentTime,y=Xi,x=Math.hypot(Tt.x-Wn,Tt.z-Me),b=Math.hypot(Tt.x-pi,Tt.z-mi),w=Math.max(Ur?Bn(1.4-x/9,0,1):0,Bn(1-b/7,0,1)*(sc?1:.3));if(Ee.wind.g.gain.setTargetAtTime((1-y*.8)*(.32+.18*Math.sin(d*.23)+.1*Math.sin(d*.71)),d,.4),Ee.wind.f.frequency.setTargetAtTime(380+160*Math.sin(d*.17),d,.5),Ee.sea.g.gain.setTargetAtTime((1-y*.7)*(.25+.15*Math.sin(d*.45)),d,.5),Ee.rumble.g.gain.setTargetAtTime(w*.7,d,.3),Ee.crackT-=h,Ee.crackT<0&&w>.02&&(rd(w),Ee.crackT=Math.random()*.22),Ee.talkT-=h,Ee.talkT<0){Ee.talkT=.1+Math.random()*.16;let C=Ur?.3:0;Ee.talk[0].g.gain.setTargetAtTime(C*(.25+Math.random()*.75),d,.05),Ee.talk[1].g.gain.setTargetAtTime(C*.45*Math.random(),d,.04)}let I=1-y;if(I>.3){if(Ee.larkT-=h,Ee.larkT<0&&(Ee.larkOn<=0&&(Ee.larkOn=1.5+Math.random()*3),Ee.larkOn-=h,Mo("sine",2600+Math.random()*2600,2600+Math.random()*3200,.05+Math.random()*.06,.022*I,0,.7),Ee.larkT=Ee.larkOn>0?.05+Math.random()*.09:2.5+Math.random()*5),Ee.gullT-=h,Ee.gullT<0){let F=1+(Math.random()*3|0);for(let B=0;B<F;B++)setTimeout(()=>ve&&Mo("sawtooth",760,1250,.32,.028*I,1500,3),B*380);Ee.gullT=7+Math.random()*12}let C=Math.hypot(Tt.x+82,Tt.z-58);if(Ee.bleatT-=h,Ee.bleatT<0){let F=Bn(1.3-C/90,0,1)*I;F>.02&&Mo("sawtooth",290+Math.random()*60,250+Math.random()*40,.7,.05*F,1e3,2.5,18),Ee.bleatT=4+Math.random()*9}}let U=Math.hypot(Tt.x-33,Tt.z-20);if(Ee.barkT-=h,Ee.barkT<0){let C=Bn(1.2-U/60,0,1)*(1-y*.7);if(C>.03){let F=1+(Math.random()*3|0);for(let B=0;B<F;B++)setTimeout(()=>ve&&Mo("square",420,240,.16,.045*C,700,1.5),B*260)}Ee.barkT=8+Math.random()*16}if(Ur&&(Ee.harpT-=h,Ee.harpT<0)){let C=vh[Ee.note++%vh.length],F=Bn(1.2-Math.hypot(Tt.x+17.3,Tt.z+13.6)/12,.15,1)*.5;yh(xh[C],F),Ee.note%4===1&&yh(xh[Math.max(0,C-4)]/2,F*.55),Ee.harpT=(Ee.note%8===0?1.1:.52)*(1+(Math.random()-.5)*.08)}}let Ti=document.createElement("div");Ti.className="ll-ui";let ii=h=>String(h).replace(/[&<>"]/g,d=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[d]);Ti.innerHTML='<div class="ll-panel" hidden><p class="ll-n"></p><h2 tabindex="-1"></h2><div class="ll-txt"></div><p class="ll-src"></p><div class="ll-btns"><button type="button" class="btn" data-k="prev">\u2190 '+ii(n(t.ui.prev))+'</button><button type="button" class="btn solid" data-k="next">'+ii(n(t.ui.next))+' \u2192</button><button type="button" class="ll-x" data-k="close" aria-label="'+ii(n(t.ui.close))+'">\xD7</button></div></div><div class="ll-bar"><button type="button" class="btn solid" data-k="tour">'+ii(n(t.ui.tour))+' \u2192</button><button type="button" class="btn" data-k="snd" aria-pressed="'+_i+'"></button><button type="button" class="btn" data-k="fs">'+ii(n(t.ui.fs))+'</button><span class="ll-help">'+ii(n(r?t.ui.helpTouch:t.ui.help))+'</span></div><canvas class="ll-plan" width="200" height="160" aria-hidden="true"></canvas><div class="ll-stick" aria-hidden="true"><i></i></div><div class="ll-fade"></div>',i.appendChild(Ti);let xi=Ti.querySelector(".ll-panel"),ds=Ti.querySelector(".ll-stick"),Mh=ds.querySelector("i"),Sh=Ti.querySelector(".ll-fade"),bh=Ti.querySelector('[data-k="snd"]'),Eh=()=>{bh.textContent=(_i?"\u266A ":"")+n(_i?t.ui.soundOff:t.ui.soundOn),bh.setAttribute("aria-pressed",_i)};Eh();let si=-1,tc=-1,He=null;function wh(h){si=h;let d=Zn[h];xi.hidden=!1,xi.scrollTop=0,xi.querySelector(".ll-n").textContent=n(t.ui.stop).replace("{n}",h+1).replace("{of}",Zn.length),xi.querySelector("h2").textContent=n(d.t),xi.querySelector(".ll-txt").innerHTML=n(d.p).map(x=>"<p>"+ii(x)+"</p>").join("");let y=xi.querySelector(".ll-src");y.innerHTML=d.src&&d.src.length?ii(n(t.ui.sources))+": "+d.src.map(x=>x.url?`<a href="${ii(x.url)}" target="_blank" rel="noopener">${ii(n(x.t))}</a>`:ii(n(x.t))).join(" \xB7 "):"",xi.querySelector('[data-k="prev"]').disabled=h===0,xi.querySelector('[data-k="next"]').textContent=(h===Zn.length-1?n(t.ui.again):n(t.ui.next))+" \u2192"}let So=!1;function ps(h,d){Tt.fov=0,h=(h+Zn.length)%Zn.length;let[[y,x],[b,w,I]]=Er[Zn[h].id],U=Math.atan2(-(b-y),-(I-x)),C=Math.atan2(w-Qa(y,x),Math.hypot(b-y,I-x)),F=U-Tt.yaw;for(;F>Math.PI;)F-=2*Math.PI;for(;F<-Math.PI;)F+=2*Math.PI;let B=d||a||sd(Tt.x,Tt.z,y,x)||Math.hypot(y-Tt.x,x-Tt.z)>90;He={t:0,dur:B?.9:Math.min(3.4,1+Math.hypot(y-Tt.x,x-Tt.z)/12),jump:B,from:{...Tt},to:{x:y,z:x,yaw:Tt.yaw+F,pitch:C}},d&&(Object.assign(Tt,He.to),vn.yaw=Tt.yaw,vn.pitch=Tt.pitch,He=null,So=!0),wh(h),tc=-1}Ti.addEventListener("click",h=>{let d=h.target.closest("button");if(!d)return;let y=d.dataset.k;y==="tour"||y==="next"?ps(si+1):y==="prev"?ps(si-1):y==="close"?(xi.hidden=!0,tc=si,l.focus({preventScroll:!0})):y==="snd"?(_i=!_i,Eh(),_i?ve?ve.resume():Lr():ve&&ve.suspend()):y==="fs"&&(document.fullscreenElement?document.exitFullscreen():i.requestFullscreen&&i.requestFullscreen().catch(()=>{}))});let ec=Ti.querySelector(".ll-plan"),Ae=ec.getContext("2d"),Th=1.85,zs=(h,d)=>[100+h*Th,80+d*Th*1];function cd(){Ae.clearRect(0,0,200,160),Ae.fillStyle="rgba(8,10,16,.62)",Ae.fillRect(0,0,200,160),Ae.strokeStyle="rgba(230,220,200,.75)",Ae.lineWidth=2.2,Ae.beginPath(),Sn.forEach(([y,x],b)=>{let[w,I]=zs(y,x);b?Ae.lineTo(w,I):Ae.moveTo(w,I)}),Ae.closePath(),Ae.stroke(),Ae.fillStyle="rgba(230,220,200,.45)";for(let y of _e){if(y[2]-y[0]>40)continue;let[x,b]=zs(y[0],y[1]),[w,I]=zs(y[2],y[3]);Ae.fillRect(x,b,w-x,I-b)}Zn.forEach((y,x)=>{let[[b,w]]=Er[y.id];if(Math.abs(b)>50||Math.abs(w)>40)return;let[I,U]=zs(b,w);Ae.fillStyle=x===si?"#fff":"#f2c14e",Ae.beginPath(),Ae.arc(I,U,3.2,0,7),Ae.fill()});let[h,d]=zs(Bn(Tt.x,-52,52),Bn(Tt.z,-42,42));Ae.save(),Ae.translate(h,d),Ae.rotate(-Tt.yaw),Ae.fillStyle="#e8483f",Ae.beginPath(),Ae.moveTo(0,-7),Ae.lineTo(5,5),Ae.lineTo(0,2),Ae.lineTo(-5,5),Ae.closePath(),Ae.fill(),Ae.restore(),Ae.fillStyle="rgba(230,220,200,.85)",Ae.font="600 10px system-ui, sans-serif",Ae.fillText(e?"G":"N",188,14),Ae.beginPath(),Ae.moveTo(191,18),Ae.lineTo(191,30),Ae.strokeStyle="rgba(230,220,200,.85)",Ae.lineWidth=1.2,Ae.stroke()}ec.addEventListener("click",h=>{let d=ec.getBoundingClientRect(),y=(h.clientX-d.left)/d.width*200,x=(h.clientY-d.top)/d.height*160,b=-1,w=14;Zn.forEach((I,U)=>{let[[C,F]]=Er[I.id],[B,W]=zs(C,F),Z=Math.hypot(B-y,W-x);Z<w&&(w=Z,b=U)}),b>=0&&ps(b)});let Cn={};l.addEventListener("keydown",h=>{let d=h.key.toLowerCase();["w","a","s","d","arrowup","arrowdown","arrowleft","arrowright","q","e","shift"].includes(d)&&(Cn[d]=1,h.preventDefault(),He=null),d==="n"&&ps(si+1),Lr()}),l.addEventListener("keyup",h=>{Cn[h.key.toLowerCase()]=0}),l.addEventListener("blur",()=>{for(let h in Cn)Cn[h]=0});let ri=null,Ah=new Ua,Rh=new St;l.addEventListener("pointerdown",h=>{ri={id:h.pointerId,x:h.clientX,y:h.clientY,moved:0},l.setPointerCapture(h.pointerId),l.focus({preventScroll:!0}),Lr()}),l.addEventListener("pointermove",h=>{if(!ri||ri.id!==h.pointerId)return;let d=h.clientX-ri.x,y=h.clientY-ri.y;ri.x=h.clientX,ri.y=h.clientY,ri.moved+=Math.abs(d)+Math.abs(y);let x=h.pointerType==="touch"?.0062:.0045;He&&(vn.yaw=Tt.yaw,vn.pitch=Tt.pitch,He=null),vn.yaw+=d*x,vn.pitch=Bn(vn.pitch+y*x,-1.25,1.25)}),l.addEventListener("pointerup",h=>{if(ri&&ri.moved<6){let d=l.getBoundingClientRect();Rh.set((h.clientX-d.left)/d.width*2-1,-(h.clientY-d.top)/d.height*2+1),Ah.setFromCamera(Rh,st);let y=Ah.intersectObjects(ja)[0];y&&ps(y.object.userData.i)}ri=null});let ks={x:0,y:0},bo=null,Ch=h=>{let d=ds.getBoundingClientRect(),y=d.left+d.width/2,x=d.top+d.height/2,b=(h.clientX-y)/(d.width/2),w=(h.clientY-x)/(d.height/2),I=Math.hypot(b,w);I>1&&(b/=I,w/=I),ks.x=b,ks.y=w,Mh.style.transform=`translate(${b*34}px,${w*34}px)`};ds.addEventListener("pointerdown",h=>{bo=h.pointerId,ds.setPointerCapture(bo),Ch(h),He&&(vn.yaw=Tt.yaw,vn.pitch=Tt.pitch,He=null),h.preventDefault(),Lr()}),ds.addEventListener("pointermove",h=>{h.pointerId===bo&&Ch(h)});let Ph=()=>{bo=null,ks.x=ks.y=0,Mh.style.transform=""};ds.addEventListener("pointerup",Ph),ds.addEventListener("pointercancel",Ph);let Ih={value:0};{let h=`uniform float ctime;
float csH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float csN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(csH(i),csH(i+vec2(1.,0.)),f.x),mix(csH(i+vec2(0.,1.)),csH(i+vec2(1.,1.)),f.x),f.y);}
float cloudShade(vec3 v){vec3 w=(vec4(v-viewMatrix[3].xyz,0.)*viewMatrix).xyz;vec2 p=(w.xz+ctime*vec2(-6.5,4.5))/520.+vec2(3.7,1.3);
float n=csN(p)*.55+csN(p*2.07+3.1)*.3+csN(p*4.3+7.7)*.15;return smoothstep(.55,.7,n);}
`,d=ye.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );",`getDirectionalLightInfo( directionalLight, directLight );
		directLight.color *= csh;`),y=new Set;it.traverse(x=>{for(let b of[].concat(x.material||[])){if(!b.isMeshStandardMaterial||y.has(b))continue;y.add(b);let w=b.onBeforeCompile,I=w&&w!==yi.prototype.onBeforeCompile?w.toString():"";b.onBeforeCompile=(U,C)=>{I&&w.call(b,U,C),U.uniforms.ctime=Ih,U.fragmentShader=h+U.fragmentShader.replace("#include <lights_fragment_begin>",`float cmask = cloudShade(-vViewPosition), csh = 1. - .72 * cmask;
`+d).replace("#include <aomap_fragment>",`reflectedLight.indirectDiffuse *= 1. - .3 * cmask; reflectedLight.indirectSpecular *= 1. - .3 * cmask;
#include <aomap_fragment>`)},b.customProgramCacheKey=()=>I+"|cs",b.needsUpdate=!0}})}function Eo(){let h=i.clientWidth,d=i.clientHeight;u.setSize(h,d,!1),st.aspect=h/d,st.updateProjectionMatrix()}Eo(),new ResizeObserver(Eo).observe(i);let nc=!0;new IntersectionObserver(h=>{nc=h[0].isIntersecting,nc&&(ic=performance.now())}).observe(i);let ic=performance.now(),rn=0,Xi=0,Ur=!1,sc=!1,wo=0,To=0,rc=0,Lh=0,oc=new z,ac=new z;function Uh(h){if(requestAnimationFrame(Uh),!nc||document.hidden)return;let d=Math.min(.5,(h-ic)/1e3),y=Math.min(.05,d);ic=h,rn+=y,d>.034?(wo+=d,To=0):d<.019&&(To+=d,wo=0),wo>1.2&&p>.6&&(p=Math.max(.6,p-.15),u.setPixelRatio(p),Eo(),wo=0),To>4&&p<f&&(p=Math.min(f,p+.1),u.setPixelRatio(p),Eo(),To=0);let x=0;if(He){He.t+=d/He.dur;let B=He.t>=1?1:(1-Math.cos(Math.PI*He.t))/2;He.jump?(Sh.style.opacity=String(Math.sin(Math.min(1,He.t)*Math.PI)),He.t>=.5&&!He.done&&(Object.assign(Tt,He.to),He.done=!0,st.position.y=Qa(Tt.x,Tt.z))):["x","z","yaw","pitch"].forEach(W=>{Tt[W]=He.from[W]+(He.to[W]-He.from[W])*B}),He.t>=1&&(Object.assign(Tt,He.to),He=null,Sh.style.opacity="0"),vn.yaw=Tt.yaw,vn.pitch=Tt.pitch,Tt.vx=Tt.vz=0}else{let B=1-Math.exp(-y*16);Tt.yaw+=(vn.yaw-Tt.yaw)*B,Tt.pitch+=(vn.pitch-Tt.pitch)*B,(Cn.arrowleft||Cn.q)&&(vn.yaw+=1.8*y),(Cn.arrowright||Cn.e)&&(vn.yaw-=1.8*y);let W=Cn.shift?2.1:1,Z=(Cn.w||Cn.arrowup?1:0)-(Cn.s||Cn.arrowdown?1:0)-ks.y,pt=(Cn.d?1:0)-(Cn.a?1:0)+ks.x,Et=Math.max(1,Math.hypot(Z,pt));Z/=Et,pt/=Et;let qt=(-Math.sin(Tt.yaw)*Z+Math.cos(Tt.yaw)*pt)*3.3*W,It=(-Math.cos(Tt.yaw)*Z-Math.sin(Tt.yaw)*pt)*3.3*W,Wt=1-Math.exp(-y*9);Tt.vx+=(qt-Tt.vx)*Wt,Tt.vz+=(It-Tt.vz)*Wt;let $t=Math.hypot(Tt.vx,Tt.vz);$t>.02&&([Tt.x,Tt.z]=id(Tt.x+Tt.vx*y,Tt.z+Tt.vz*y),x=Math.min(1,$t/3.3)),Zn.forEach((ct,j)=>{let[[vt,Bt]]=Er[ct.id];j!==si&&j!==tc&&Math.hypot(Tt.x-vt,Tt.z-Bt)<1.8&&wh(j)})}rc+=y*9*x;let b=Tt.hy!=null?Tt.hy:Qa(Tt.x,Tt.z)+(a?0:Math.sin(rc)*.025*x);st.position.set(Tt.x,st.position.y?st.position.y+(b-st.position.y)*Math.min(1,y*10):b,Tt.z),st.rotation.set(Tt.pitch,Tt.yaw,0);let w=Tt.fov||(s?68:60)-(si>=0&&(Zn[si].id==="wall"||Zn[si].id==="sands")&&!He?s?38:42:0);So&&(st.fov=w,st.updateProjectionMatrix(),So=!1),Math.abs(st.fov-w)>.05&&(st.fov+=(w-st.fov)*Math.min(1,y*2.5),st.updateProjectionMatrix());let I=ue(Tt.x,Tt.z,-.3);Ur=sc=!1,I&&(Ur=Tt.x>We.x0&&Tt.x<We.x1&&Tt.z>We.z0&&Tt.z<We.z1,sc=Tt.x>wr.x0&&Tt.x<wr.x1&&Tt.z>wr.z0&&Tt.z<wr.z1),Xi+=((I?1:0)-Xi)*Math.min(1,y*2.2),u.toneMappingExposure=.62+Xi*.38;let U=1-Xi*.82;for(let B of re)B.envMapIntensity=U;dh.intensity=.15*U,$a.light.value=.35+(1-Xi)*.65,Ja.k.value=.25+Xi*.45,oc.set(Tt.x,0,Tt.z);let C=76/v.shadow;ac.set(Math.round(oc.x/C)*C,0,Math.round(oc.z/C)*C),Yn.target.position.copy(ac),Yn.position.copy(ac).addScaledVector(gi,120),Yn.target.updateMatrixWorld();let F=1+Math.sin(rn*11)*.07+Math.sin(rn*23.7)*.05+(Math.random()-.5)*.09;ni.intensity=60*F,Ya.intensity=22*F,qa.intensity=6*(1+Math.sin(rn*13)*.08),Za.intensity=9*(1+Math.sin(rn*9.3)*.07),ni.position.x=Wn+Math.sin(rn*7)*.05,ni.position.z=Me+Math.cos(rn*9)*.05,gh.color.setRGB(1,.3+Math.sin(rn*3)*.04,.08),mh.time.value=rn,$a.time.value=rn,sh.time.value=rn,rh.time.value=rn,ah.time.value=rn,Ja.time.value=rn,Ih.value=rn,Kf(rn),Xf(y);{let B=Math.floor(rc/Math.PI);B!==Lh&&(Lh=B,x>.25&&od(Xi))}Ka.rotation.y=Math.sin(rn*.05)*.02,Ka.position.y=Math.sin(rn*.3)*.05,ja.forEach((B,W)=>{B.rotation.y=rn*1.4+W,B.position.y=B.userData.y+Math.sin(rn*2+W)*.06,B.visible=W!==si||!!He}),ad(y),(rn*10|0)%2===0&&cd(),u.render(it,st)}i.classList.add("ready"),st.position.y=0,l.focus({preventScroll:!0}),_i&&Lr();let Dh={dem:X,ground:Q,goStop:(h,d)=>ps(h,d),renderer:u,me:Tt,view:(h,d,y,x,b,w,I)=>{xi.hidden=!0,Tt.fov=I||0,So=!0,He=null,Tt.x=h,Tt.z=y,Tt.hy=d,st.position.y=d,Tt.yaw=vn.yaw=Math.atan2(-(x-h),-(w-y)),Tt.pitch=vn.pitch=Math.atan2(b-d,Math.hypot(x-h,w-y))}};return requestAnimationFrame(Uh),setTimeout(()=>ps(0),300),window.LLYS3D=Dh,Dh}export{hv as start};
/*! Bundled license information:

three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2023 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
