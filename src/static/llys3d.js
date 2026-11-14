var Gd=Object.defineProperty;var Wd=(i,e,t)=>e in i?Gd(i,e,{enumerable:!0,configurable:!0,writable:!0,value:t}):i[e]=t;var qi=(i,e,t)=>Wd(i,typeof e!="symbol"?e+"":e,t);var Xd=0,Kh=1,qd=2;var Lf=1,qc=2,Di=3,ss=0,Rn=1,an=2;var es=0,hr=1,dr=2,Qh=3,jh=4,Yd=5,Ms=100,Zd=101,$d=102,eu=103,tu=104,Jd=200,Kd=201,Qd=202,jd=203,tc=204,nc=205,ep=206,tp=207,np=208,ip=209,sp=210,rp=211,op=212,ap=213,lp=214,cp=0,hp=1,up=2,ha=3,fp=4,dp=5,pp=6,mp=7,Yc=0,gp=1,xp=2,ts=0,vp=1,_p=2,yp=3,Zc=4,Mp=5,bp=6;var Uf=300,pr=301,mr=302,ic=303,sc=304,Va=306,Oi=1e3,On=1001,rc=1002,Fn=1003,nu=1004;var Ml=1005;var ti=1006,Sp=1007;var jr=1008;var ns=1009,Ep=1010,wp=1011,$c=1012,Df=1013,Qi=1014,ji=1015,eo=1016,Nf=1017,Ff=1018,Ss=1020,Tp=1021,pi=1023,Ap=1024,Rp=1025,Es=1026,gr=1027,Cp=1028,Of=1029,Pp=1030,Bf=1031,zf=1033,bl=33776,Sl=33777,El=33778,wl=33779,iu=35840,su=35841,ru=35842,ou=35843,Hf=36196,au=37492,lu=37496,cu=37808,hu=37809,uu=37810,fu=37811,du=37812,pu=37813,mu=37814,gu=37815,xu=37816,vu=37817,_u=37818,yu=37819,Mu=37820,bu=37821,Tl=36492,Su=36494,Eu=36495,Ip=36283,wu=36284,Tu=36285,Au=36286;var ua=2300,fa=2301,Al=2302,Ru=2400,Cu=2401,Pu=2402;var kf=3e3,ws=3001,Lp=3200,Up=3201,Jc=0,Kc=1,Hn="",on="srgb",Bi="srgb-linear",Qc="display-p3",Ga="display-p3-linear",da="linear",Zt="srgb",pa="rec709",ma="p3";var Vs=7680;var Iu=519,Dp=512,Np=513,Fp=514,Vf=515,Op=516,Bp=517,zp=518,Hp=519,Lu=35044;var Uu="300 es",oc=1035,Fi=2e3,ga=2001,rs=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){if(this._listeners===void 0)return!1;let n=this._listeners;return n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){if(this._listeners===void 0)return;let s=this._listeners[e];if(s!==void 0){let r=s.indexOf(t);r!==-1&&s.splice(r,1)}}dispatchEvent(e){if(this._listeners===void 0)return;let n=this._listeners[e.type];if(n!==void 0){e.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,e);e.target=null}}},wn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Du=1234567,Yr=Math.PI/180,to=180/Math.PI;function Ds(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(wn[i&255]+wn[i>>8&255]+wn[i>>16&255]+wn[i>>24&255]+"-"+wn[e&255]+wn[e>>8&255]+"-"+wn[e>>16&15|64]+wn[e>>24&255]+"-"+wn[t&63|128]+wn[t>>8&255]+"-"+wn[t>>16&255]+wn[t>>24&255]+wn[n&255]+wn[n>>8&255]+wn[n>>16&255]+wn[n>>24&255]).toLowerCase()}function gn(i,e,t){return Math.max(e,Math.min(t,i))}function jc(i,e){return(i%e+e)%e}function kp(i,e,t,n,s){return n+(i-e)*(s-n)/(t-e)}function Vp(i,e,t){return i!==e?(t-i)/(e-i):0}function Zr(i,e,t){return(1-t)*i+t*e}function Gp(i,e,t,n){return Zr(i,e,1-Math.exp(-t*n))}function Wp(i,e=1){return e-Math.abs(jc(i,e*2)-e)}function Xp(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*(3-2*i))}function qp(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*i*(i*(i*6-15)+10))}function Yp(i,e){return i+Math.floor(Math.random()*(e-i+1))}function Zp(i,e){return i+Math.random()*(e-i)}function $p(i){return i*(.5-Math.random())}function Jp(i){i!==void 0&&(Du=i);let e=Du+=1831565813;return e=Math.imul(e^e>>>15,e|1),e^=e+Math.imul(e^e>>>7,e|61),((e^e>>>14)>>>0)/4294967296}function Kp(i){return i*Yr}function Qp(i){return i*to}function ac(i){return(i&i-1)===0&&i!==0}function jp(i){return Math.pow(2,Math.ceil(Math.log(i)/Math.LN2))}function xa(i){return Math.pow(2,Math.floor(Math.log(i)/Math.LN2))}function em(i,e,t,n,s){let r=Math.cos,a=Math.sin,o=r(t/2),l=a(t/2),c=r((e+n)/2),h=a((e+n)/2),f=r((e-n)/2),d=a((e-n)/2),g=r((n-e)/2),v=a((n-e)/2);switch(s){case"XYX":i.set(o*h,l*f,l*d,o*c);break;case"YZY":i.set(l*d,o*h,l*f,o*c);break;case"ZXZ":i.set(l*f,l*d,o*h,o*c);break;case"XZX":i.set(o*h,l*v,l*g,o*c);break;case"YXY":i.set(l*g,o*h,l*v,o*c);break;case"ZYZ":i.set(l*v,l*g,o*h,o*c);break;default:console.warn("THREE.MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+s)}}function rr(i,e){switch(e.constructor){case Float32Array:return i;case Uint32Array:return i/4294967295;case Uint16Array:return i/65535;case Uint8Array:return i/255;case Int32Array:return Math.max(i/2147483647,-1);case Int16Array:return Math.max(i/32767,-1);case Int8Array:return Math.max(i/127,-1);default:throw new Error("Invalid component type.")}}function Dn(i,e){switch(e.constructor){case Float32Array:return i;case Uint32Array:return Math.round(i*4294967295);case Uint16Array:return Math.round(i*65535);case Uint8Array:return Math.round(i*255);case Int32Array:return Math.round(i*2147483647);case Int16Array:return Math.round(i*32767);case Int8Array:return Math.round(i*127);default:throw new Error("Invalid component type.")}}var ls={DEG2RAD:Yr,RAD2DEG:to,generateUUID:Ds,clamp:gn,euclideanModulo:jc,mapLinear:kp,inverseLerp:Vp,lerp:Zr,damp:Gp,pingpong:Wp,smoothstep:Xp,smootherstep:qp,randInt:Yp,randFloat:Zp,randFloatSpread:$p,seededRandom:Jp,degToRad:Kp,radToDeg:Qp,isPowerOfTwo:ac,ceilPowerOfTwo:jp,floorPowerOfTwo:xa,setQuaternionFromProperEuler:em,normalize:Dn,denormalize:rr},Me=class i{constructor(e=0,t=0){i.prototype.isVector2=!0,this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6],this.y=s[1]*t+s[4]*n+s[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=Math.max(e.x,Math.min(t.x,this.x)),this.y=Math.max(e.y,Math.min(t.y,this.y)),this}clampScalar(e,t){return this.x=Math.max(e,Math.min(t,this.x)),this.y=Math.max(e,Math.min(t,this.y)),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(e,Math.min(t,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(gn(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),s=Math.sin(t),r=this.x-e.x,a=this.y-e.y;return this.x=r*n-a*s+e.x,this.y=r*s+a*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Tt=class i{constructor(e,t,n,s,r,a,o,l,c){i.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c)}set(e,t,n,s,r,a,o,l,c){let h=this.elements;return h[0]=e,h[1]=s,h[2]=o,h[3]=t,h[4]=r,h[5]=l,h[6]=n,h[7]=a,h[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[3],l=n[6],c=n[1],h=n[4],f=n[7],d=n[2],g=n[5],v=n[8],M=s[0],x=s[3],m=s[6],w=s[1],b=s[4],D=s[7],G=s[2],O=s[5],H=s[8];return r[0]=a*M+o*w+l*G,r[3]=a*x+o*b+l*O,r[6]=a*m+o*D+l*H,r[1]=c*M+h*w+f*G,r[4]=c*x+h*b+f*O,r[7]=c*m+h*D+f*H,r[2]=d*M+g*w+v*G,r[5]=d*x+g*b+v*O,r[8]=d*m+g*D+v*H,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8];return t*a*h-t*o*c-n*r*h+n*o*l+s*r*c-s*a*l}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8],f=h*a-o*c,d=o*l-h*r,g=c*r-a*l,v=t*f+n*d+s*g;if(v===0)return this.set(0,0,0,0,0,0,0,0,0);let M=1/v;return e[0]=f*M,e[1]=(s*c-h*n)*M,e[2]=(o*n-s*a)*M,e[3]=d*M,e[4]=(h*t-s*l)*M,e[5]=(s*r-o*t)*M,e[6]=g*M,e[7]=(n*l-c*t)*M,e[8]=(a*t-n*r)*M,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,s,r,a,o){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*a+c*o)+a+e,-s*c,s*l,-s*(-c*a+l*o)+o+t,0,0,1),this}scale(e,t){return this.premultiply(Rl.makeScale(e,t)),this}rotate(e){return this.premultiply(Rl.makeRotation(-e)),this}translate(e,t){return this.premultiply(Rl.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<9;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Rl=new Tt;function Gf(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}function no(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function tm(){let i=no("canvas");return i.style.display="block",i}var Nu={};function $r(i){i in Nu||(Nu[i]=!0,console.warn(i))}var Fu=new Tt().set(.8224621,.177538,0,.0331941,.9668058,0,.0170827,.0723974,.9105199),Ou=new Tt().set(1.2249401,-.2249404,0,-.0420569,1.0420571,0,-.0196376,-.0786361,1.0982735),No={[Bi]:{transfer:da,primaries:pa,toReference:i=>i,fromReference:i=>i},[on]:{transfer:Zt,primaries:pa,toReference:i=>i.convertSRGBToLinear(),fromReference:i=>i.convertLinearToSRGB()},[Ga]:{transfer:da,primaries:ma,toReference:i=>i.applyMatrix3(Ou),fromReference:i=>i.applyMatrix3(Fu)},[Qc]:{transfer:Zt,primaries:ma,toReference:i=>i.convertSRGBToLinear().applyMatrix3(Ou),fromReference:i=>i.applyMatrix3(Fu).convertLinearToSRGB()}},nm=new Set([Bi,Ga]),Wt={enabled:!0,_workingColorSpace:Bi,get workingColorSpace(){return this._workingColorSpace},set workingColorSpace(i){if(!nm.has(i))throw new Error(`Unsupported working color space, "${i}".`);this._workingColorSpace=i},convert:function(i,e,t){if(this.enabled===!1||e===t||!e||!t)return i;let n=No[e].toReference,s=No[t].fromReference;return s(n(i))},fromWorkingColorSpace:function(i,e){return this.convert(i,this._workingColorSpace,e)},toWorkingColorSpace:function(i,e){return this.convert(i,e,this._workingColorSpace)},getPrimaries:function(i){return No[i].primaries},getTransfer:function(i){return i===Hn?da:No[i].transfer}};function ur(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function Cl(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Gs,va=class{static getDataURL(e){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let t;if(e instanceof HTMLCanvasElement)t=e;else{Gs===void 0&&(Gs=no("canvas")),Gs.width=e.width,Gs.height=e.height;let n=Gs.getContext("2d");e instanceof ImageData?n.putImageData(e,0,0):n.drawImage(e,0,0,e.width,e.height),t=Gs}return t.width>2048||t.height>2048?(console.warn("THREE.ImageUtils.getDataURL: Image converted to jpg for performance reasons",e),t.toDataURL("image/jpeg",.6)):t.toDataURL("image/png")}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=no("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let s=n.getImageData(0,0,e.width,e.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ur(r[a]/255)*255;return n.putImageData(s,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ur(t[n]/255)*255):t[n]=ur(t[n]);return{data:t,width:e.width,height:e.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},im=0,_a=class{constructor(e=null){this.isSource=!0,Object.defineProperty(this,"id",{value:im++}),this.uuid=Ds(),this.data=e,this.version=0}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(Pl(s[a].image)):r.push(Pl(s[a]))}else r=Pl(s);n.url=r}return t||(e.images[this.uuid]=n),n}};function Pl(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?va.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var sm=0,Zn=class i extends rs{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=On,s=On,r=ti,a=jr,o=pi,l=ns,c=i.DEFAULT_ANISOTROPY,h=Hn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:sm++}),this.uuid=Ds(),this.name="",this.source=new _a(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=c,this.format=o,this.internalFormat=null,this.type=l,this.offset=new Me(0,0),this.repeat=new Me(1,1),this.center=new Me(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Tt,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,typeof h=="string"?this.colorSpace=h:($r("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=h===ws?on:Hn),this.userData={},this.version=0,this.onUpdate=null,this.isRenderTargetTexture=!1,this.needsPMREMUpdate=!1}get image(){return this.source.data}set image(e=null){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.6,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==Uf)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Oi:e.x=e.x-Math.floor(e.x);break;case On:e.x=e.x<0?0:1;break;case rc:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Oi:e.y=e.y-Math.floor(e.y);break;case On:e.y=e.y<0?0:1;break;case rc:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}get encoding(){return $r("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace===on?ws:kf}set encoding(e){$r("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=e===ws?on:Hn}};Zn.DEFAULT_IMAGE=null;Zn.DEFAULT_MAPPING=Uf;Zn.DEFAULT_ANISOTROPY=1;var Kt=class i{constructor(e=0,t=0,n=0,s=1){i.prototype.isVector4=!0,this.x=e,this.y=t,this.z=n,this.w=s}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,s){return this.x=e,this.y=t,this.z=n,this.w=s,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=this.w,a=e.elements;return this.x=a[0]*t+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*t+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*t+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*t+a[7]*n+a[11]*s+a[15]*r,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){this.w=2*Math.acos(e.w);let t=Math.sqrt(1-e.w*e.w);return t<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/t,this.y=e.y/t,this.z=e.z/t),this}setAxisAngleFromRotationMatrix(e){let t,n,s,r,l=e.elements,c=l[0],h=l[4],f=l[8],d=l[1],g=l[5],v=l[9],M=l[2],x=l[6],m=l[10];if(Math.abs(h-d)<.01&&Math.abs(f-M)<.01&&Math.abs(v-x)<.01){if(Math.abs(h+d)<.1&&Math.abs(f+M)<.1&&Math.abs(v+x)<.1&&Math.abs(c+g+m-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let b=(c+1)/2,D=(g+1)/2,G=(m+1)/2,O=(h+d)/4,H=(f+M)/4,J=(v+x)/4;return b>D&&b>G?b<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(b),s=O/n,r=H/n):D>G?D<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(D),n=O/s,r=J/s):G<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(G),n=H/r,s=J/r),this.set(n,s,r,t),this}let w=Math.sqrt((x-v)*(x-v)+(f-M)*(f-M)+(d-h)*(d-h));return Math.abs(w)<.001&&(w=1),this.x=(x-v)/w,this.y=(f-M)/w,this.z=(d-h)/w,this.w=Math.acos((c+g+m-1)/2),this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=Math.max(e.x,Math.min(t.x,this.x)),this.y=Math.max(e.y,Math.min(t.y,this.y)),this.z=Math.max(e.z,Math.min(t.z,this.z)),this.w=Math.max(e.w,Math.min(t.w,this.w)),this}clampScalar(e,t){return this.x=Math.max(e,Math.min(t,this.x)),this.y=Math.max(e,Math.min(t,this.y)),this.z=Math.max(e,Math.min(t,this.z)),this.w=Math.max(e,Math.min(t,this.w)),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(e,Math.min(t,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},lc=class extends rs{constructor(e=1,t=1,n={}){super(),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=1,this.scissor=new Kt(0,0,e,t),this.scissorTest=!1,this.viewport=new Kt(0,0,e,t);let s={width:e,height:t,depth:1};n.encoding!==void 0&&($r("THREE.WebGLRenderTarget: option.encoding has been replaced by option.colorSpace."),n.colorSpace=n.encoding===ws?on:Hn),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:ti,depthBuffer:!0,stencilBuffer:!1,depthTexture:null,samples:0},n),this.texture=new Zn(s,n.mapping,n.wrapS,n.wrapT,n.magFilter,n.minFilter,n.format,n.type,n.anisotropy,n.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.flipY=!1,this.texture.generateMipmaps=n.generateMipmaps,this.texture.internalFormat=n.internalFormat,this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.depthTexture=n.depthTexture,this.samples=n.samples}setSize(e,t,n=1){(this.width!==e||this.height!==t||this.depth!==n)&&(this.width=e,this.height=t,this.depth=n,this.texture.image.width=e,this.texture.image.height=t,this.texture.image.depth=n,this.dispose()),this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.texture=e.texture.clone(),this.texture.isRenderTargetTexture=!0;let t=Object.assign({},e.texture.image);return this.texture.source=new _a(t),this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,e.depthTexture!==null&&(this.depthTexture=e.depthTexture.clone()),this.samples=e.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},zi=class extends lc{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},ya=class extends Zn{constructor(e=null,t=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=Fn,this.minFilter=Fn,this.wrapR=On,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var cc=class extends Zn{constructor(e=null,t=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=Fn,this.minFilter=Fn,this.wrapR=On,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Ft=class{constructor(e=0,t=0,n=0,s=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=s}static slerpFlat(e,t,n,s,r,a,o){let l=n[s+0],c=n[s+1],h=n[s+2],f=n[s+3],d=r[a+0],g=r[a+1],v=r[a+2],M=r[a+3];if(o===0){e[t+0]=l,e[t+1]=c,e[t+2]=h,e[t+3]=f;return}if(o===1){e[t+0]=d,e[t+1]=g,e[t+2]=v,e[t+3]=M;return}if(f!==M||l!==d||c!==g||h!==v){let x=1-o,m=l*d+c*g+h*v+f*M,w=m>=0?1:-1,b=1-m*m;if(b>Number.EPSILON){let G=Math.sqrt(b),O=Math.atan2(G,m*w);x=Math.sin(x*O)/G,o=Math.sin(o*O)/G}let D=o*w;if(l=l*x+d*D,c=c*x+g*D,h=h*x+v*D,f=f*x+M*D,x===1-o){let G=1/Math.sqrt(l*l+c*c+h*h+f*f);l*=G,c*=G,h*=G,f*=G}}e[t]=l,e[t+1]=c,e[t+2]=h,e[t+3]=f}static multiplyQuaternionsFlat(e,t,n,s,r,a){let o=n[s],l=n[s+1],c=n[s+2],h=n[s+3],f=r[a],d=r[a+1],g=r[a+2],v=r[a+3];return e[t]=o*v+h*f+l*g-c*d,e[t+1]=l*v+h*d+c*f-o*g,e[t+2]=c*v+h*g+o*d-l*f,e[t+3]=h*v-o*f-l*d-c*g,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,s){return this._x=e,this._y=t,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,s=e._y,r=e._z,a=e._order,o=Math.cos,l=Math.sin,c=o(n/2),h=o(s/2),f=o(r/2),d=l(n/2),g=l(s/2),v=l(r/2);switch(a){case"XYZ":this._x=d*h*f+c*g*v,this._y=c*g*f-d*h*v,this._z=c*h*v+d*g*f,this._w=c*h*f-d*g*v;break;case"YXZ":this._x=d*h*f+c*g*v,this._y=c*g*f-d*h*v,this._z=c*h*v-d*g*f,this._w=c*h*f+d*g*v;break;case"ZXY":this._x=d*h*f-c*g*v,this._y=c*g*f+d*h*v,this._z=c*h*v+d*g*f,this._w=c*h*f-d*g*v;break;case"ZYX":this._x=d*h*f-c*g*v,this._y=c*g*f+d*h*v,this._z=c*h*v-d*g*f,this._w=c*h*f+d*g*v;break;case"YZX":this._x=d*h*f+c*g*v,this._y=c*g*f+d*h*v,this._z=c*h*v-d*g*f,this._w=c*h*f-d*g*v;break;case"XZY":this._x=d*h*f-c*g*v,this._y=c*g*f-d*h*v,this._z=c*h*v+d*g*f,this._w=c*h*f+d*g*v;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+a)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,s=Math.sin(n);return this._x=e.x*s,this._y=e.y*s,this._z=e.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],s=t[4],r=t[8],a=t[1],o=t[5],l=t[9],c=t[2],h=t[6],f=t[10],d=n+o+f;if(d>0){let g=.5/Math.sqrt(d+1);this._w=.25/g,this._x=(h-l)*g,this._y=(r-c)*g,this._z=(a-s)*g}else if(n>o&&n>f){let g=2*Math.sqrt(1+n-o-f);this._w=(h-l)/g,this._x=.25*g,this._y=(s+a)/g,this._z=(r+c)/g}else if(o>f){let g=2*Math.sqrt(1+o-n-f);this._w=(r-c)/g,this._x=(s+a)/g,this._y=.25*g,this._z=(l+h)/g}else{let g=2*Math.sqrt(1+f-n-o);this._w=(a-s)/g,this._x=(r+c)/g,this._y=(l+h)/g,this._z=.25*g}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<Number.EPSILON?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(gn(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let s=Math.min(1,t/n);return this.slerp(e,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,s=e._y,r=e._z,a=e._w,o=t._x,l=t._y,c=t._z,h=t._w;return this._x=n*h+a*o+s*c-r*l,this._y=s*h+a*l+r*o-n*c,this._z=r*h+a*c+n*l-s*o,this._w=a*h-n*o-s*l-r*c,this._onChangeCallback(),this}slerp(e,t){if(t===0)return this;if(t===1)return this.copy(e);let n=this._x,s=this._y,r=this._z,a=this._w,o=a*e._w+n*e._x+s*e._y+r*e._z;if(o<0?(this._w=-e._w,this._x=-e._x,this._y=-e._y,this._z=-e._z,o=-o):this.copy(e),o>=1)return this._w=a,this._x=n,this._y=s,this._z=r,this;let l=1-o*o;if(l<=Number.EPSILON){let g=1-t;return this._w=g*a+t*this._w,this._x=g*n+t*this._x,this._y=g*s+t*this._y,this._z=g*r+t*this._z,this.normalize(),this}let c=Math.sqrt(l),h=Math.atan2(c,o),f=Math.sin((1-t)*h)/c,d=Math.sin(t*h)/c;return this._w=a*f+this._w*d,this._x=n*f+this._x*d,this._y=s*f+this._y*d,this._z=r*f+this._z*d,this._onChangeCallback(),this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=Math.random(),t=Math.sqrt(1-e),n=Math.sqrt(e),s=2*Math.PI*Math.random(),r=2*Math.PI*Math.random();return this.set(t*Math.cos(s),n*Math.sin(r),n*Math.cos(r),t*Math.sin(s))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},F=class i{constructor(e=0,t=0,n=0){i.prototype.isVector3=!0,this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Bu.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Bu.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*s,this.y=r[1]*t+r[4]*n+r[7]*s,this.z=r[2]*t+r[5]*n+r[8]*s,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=e.elements,a=1/(r[3]*t+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*t+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*t+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(e){let t=this.x,n=this.y,s=this.z,r=e.x,a=e.y,o=e.z,l=e.w,c=2*(a*s-o*n),h=2*(o*t-r*s),f=2*(r*n-a*t);return this.x=t+l*c+a*f-o*h,this.y=n+l*h+o*c-r*f,this.z=s+l*f+r*h-a*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*s,this.y=r[1]*t+r[5]*n+r[9]*s,this.z=r[2]*t+r[6]*n+r[10]*s,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=Math.max(e.x,Math.min(t.x,this.x)),this.y=Math.max(e.y,Math.min(t.y,this.y)),this.z=Math.max(e.z,Math.min(t.z,this.z)),this}clampScalar(e,t){return this.x=Math.max(e,Math.min(t,this.x)),this.y=Math.max(e,Math.min(t,this.y)),this.z=Math.max(e,Math.min(t,this.z)),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(e,Math.min(t,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,s=e.y,r=e.z,a=t.x,o=t.y,l=t.z;return this.x=s*l-r*o,this.y=r*a-n*l,this.z=n*o-s*a,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return Il.copy(this).projectOnVector(e),this.sub(Il)}reflect(e){return this.sub(Il.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(gn(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,s=this.z-e.z;return t*t+n*n+s*s}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let s=Math.sin(t)*e;return this.x=s*Math.sin(n),this.y=Math.cos(t)*e,this.z=s*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),s=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=s,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=(Math.random()-.5)*2,t=Math.random()*Math.PI*2,n=Math.sqrt(1-e**2);return this.x=n*Math.cos(t),this.y=n*Math.sin(t),this.z=e,this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Il=new F,Bu=new Ft,Hi=class{constructor(e=new F(1/0,1/0,1/0),t=new F(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(ui.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(ui.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=ui.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0)for(let a=0,o=r.count;a<o;a++)e.isMesh===!0?e.getVertexPosition(a,ui):ui.fromBufferAttribute(r,a),ui.applyMatrix4(e.matrixWorld),this.expandByPoint(ui);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Fo.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Fo.copy(n.boundingBox)),Fo.applyMatrix4(e.matrixWorld),this.union(Fo)}let s=e.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],t);return this}containsPoint(e){return!(e.x<this.min.x||e.x>this.max.x||e.y<this.min.y||e.y>this.max.y||e.z<this.min.z||e.z>this.max.z)}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return!(e.max.x<this.min.x||e.min.x>this.max.x||e.max.y<this.min.y||e.min.y>this.max.y||e.max.z<this.min.z||e.min.z>this.max.z)}intersectsSphere(e){return this.clampPoint(e.center,ui),ui.distanceToSquared(e.center)<=e.radius*e.radius}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty())return!1;this.getCenter(Hr),Oo.subVectors(this.max,Hr),Ws.subVectors(e.a,Hr),Xs.subVectors(e.b,Hr),qs.subVectors(e.c,Hr),Yi.subVectors(Xs,Ws),Zi.subVectors(qs,Xs),gs.subVectors(Ws,qs);let t=[0,-Yi.z,Yi.y,0,-Zi.z,Zi.y,0,-gs.z,gs.y,Yi.z,0,-Yi.x,Zi.z,0,-Zi.x,gs.z,0,-gs.x,-Yi.y,Yi.x,0,-Zi.y,Zi.x,0,-gs.y,gs.x,0];return!Ll(t,Ws,Xs,qs,Oo)||(t=[1,0,0,0,1,0,0,0,1],!Ll(t,Ws,Xs,qs,Oo))?!1:(Bo.crossVectors(Yi,Zi),t=[Bo.x,Bo.y,Bo.z],Ll(t,Ws,Xs,qs,Oo))}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,ui).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(ui).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(Ci[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),Ci[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),Ci[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),Ci[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),Ci[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),Ci[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),Ci[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),Ci[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(Ci),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}},Ci=[new F,new F,new F,new F,new F,new F,new F,new F],ui=new F,Fo=new Hi,Ws=new F,Xs=new F,qs=new F,Yi=new F,Zi=new F,gs=new F,Hr=new F,Oo=new F,Bo=new F,xs=new F;function Ll(i,e,t,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){xs.fromArray(i,r);let o=s.x*Math.abs(xs.x)+s.y*Math.abs(xs.y)+s.z*Math.abs(xs.z),l=e.dot(xs),c=t.dot(xs),h=n.dot(xs);if(Math.max(-Math.max(l,c,h),Math.min(l,c,h))>o)return!1}return!0}var rm=new Hi,kr=new F,Ul=new F,os=class{constructor(e=new F,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):rm.setFromPoints(e).getCenter(n);let s=0;for(let r=0,a=e.length;r<a;r++)s=Math.max(s,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(s),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;kr.subVectors(e,this.center);let t=kr.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),s=(n-this.radius)*.5;this.center.addScaledVector(kr,s/n),this.radius+=s}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Ul.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(kr.copy(e.center).add(Ul)),this.expandByPoint(kr.copy(e.center).sub(Ul))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}},Pi=new F,Dl=new F,zo=new F,$i=new F,Nl=new F,Ho=new F,Fl=new F,io=class{constructor(e=new F,t=new F(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,Pi)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=Pi.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(Pi.copy(this.origin).addScaledVector(this.direction,t),Pi.distanceToSquared(e))}distanceSqToSegment(e,t,n,s){Dl.copy(e).add(t).multiplyScalar(.5),zo.copy(t).sub(e).normalize(),$i.copy(this.origin).sub(Dl);let r=e.distanceTo(t)*.5,a=-this.direction.dot(zo),o=$i.dot(this.direction),l=-$i.dot(zo),c=$i.lengthSq(),h=Math.abs(1-a*a),f,d,g,v;if(h>0)if(f=a*l-o,d=a*o-l,v=r*h,f>=0)if(d>=-v)if(d<=v){let M=1/h;f*=M,d*=M,g=f*(f+a*d+2*o)+d*(a*f+d+2*l)+c}else d=r,f=Math.max(0,-(a*d+o)),g=-f*f+d*(d+2*l)+c;else d=-r,f=Math.max(0,-(a*d+o)),g=-f*f+d*(d+2*l)+c;else d<=-v?(f=Math.max(0,-(-a*r+o)),d=f>0?-r:Math.min(Math.max(-r,-l),r),g=-f*f+d*(d+2*l)+c):d<=v?(f=0,d=Math.min(Math.max(-r,-l),r),g=d*(d+2*l)+c):(f=Math.max(0,-(a*r+o)),d=f>0?r:Math.min(Math.max(-r,-l),r),g=-f*f+d*(d+2*l)+c);else d=a>0?-r:r,f=Math.max(0,-(a*d+o)),g=-f*f+d*(d+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,f),s&&s.copy(Dl).addScaledVector(zo,d),g}intersectSphere(e,t){Pi.subVectors(e.center,this.origin);let n=Pi.dot(this.direction),s=Pi.dot(Pi)-n*n,r=e.radius*e.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,l=n+a;return l<0?null:o<0?this.at(l,t):this.at(o,t)}intersectsSphere(e){return this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,s,r,a,o,l,c=1/this.direction.x,h=1/this.direction.y,f=1/this.direction.z,d=this.origin;return c>=0?(n=(e.min.x-d.x)*c,s=(e.max.x-d.x)*c):(n=(e.max.x-d.x)*c,s=(e.min.x-d.x)*c),h>=0?(r=(e.min.y-d.y)*h,a=(e.max.y-d.y)*h):(r=(e.max.y-d.y)*h,a=(e.min.y-d.y)*h),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),f>=0?(o=(e.min.z-d.z)*f,l=(e.max.z-d.z)*f):(o=(e.max.z-d.z)*f,l=(e.min.z-d.z)*f),n>l||o>s)||((o>n||n!==n)&&(n=o),(l<s||s!==s)&&(s=l),s<0)?null:this.at(n>=0?n:s,t)}intersectsBox(e){return this.intersectBox(e,Pi)!==null}intersectTriangle(e,t,n,s,r){Nl.subVectors(t,e),Ho.subVectors(n,e),Fl.crossVectors(Nl,Ho);let a=this.direction.dot(Fl),o;if(a>0){if(s)return null;o=1}else if(a<0)o=-1,a=-a;else return null;$i.subVectors(this.origin,e);let l=o*this.direction.dot(Ho.crossVectors($i,Ho));if(l<0)return null;let c=o*this.direction.dot(Nl.cross($i));if(c<0||l+c>a)return null;let h=-o*$i.dot(Fl);return h<0?null:this.at(h/a,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Nt=class i{constructor(e,t,n,s,r,a,o,l,c,h,f,d,g,v,M,x){i.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c,h,f,d,g,v,M,x)}set(e,t,n,s,r,a,o,l,c,h,f,d,g,v,M,x){let m=this.elements;return m[0]=e,m[4]=t,m[8]=n,m[12]=s,m[1]=r,m[5]=a,m[9]=o,m[13]=l,m[2]=c,m[6]=h,m[10]=f,m[14]=d,m[3]=g,m[7]=v,m[11]=M,m[15]=x,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){let t=this.elements,n=e.elements,s=1/Ys.setFromMatrixColumn(e,0).length(),r=1/Ys.setFromMatrixColumn(e,1).length(),a=1/Ys.setFromMatrixColumn(e,2).length();return t[0]=n[0]*s,t[1]=n[1]*s,t[2]=n[2]*s,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*a,t[9]=n[9]*a,t[10]=n[10]*a,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,s=e.y,r=e.z,a=Math.cos(n),o=Math.sin(n),l=Math.cos(s),c=Math.sin(s),h=Math.cos(r),f=Math.sin(r);if(e.order==="XYZ"){let d=a*h,g=a*f,v=o*h,M=o*f;t[0]=l*h,t[4]=-l*f,t[8]=c,t[1]=g+v*c,t[5]=d-M*c,t[9]=-o*l,t[2]=M-d*c,t[6]=v+g*c,t[10]=a*l}else if(e.order==="YXZ"){let d=l*h,g=l*f,v=c*h,M=c*f;t[0]=d+M*o,t[4]=v*o-g,t[8]=a*c,t[1]=a*f,t[5]=a*h,t[9]=-o,t[2]=g*o-v,t[6]=M+d*o,t[10]=a*l}else if(e.order==="ZXY"){let d=l*h,g=l*f,v=c*h,M=c*f;t[0]=d-M*o,t[4]=-a*f,t[8]=v+g*o,t[1]=g+v*o,t[5]=a*h,t[9]=M-d*o,t[2]=-a*c,t[6]=o,t[10]=a*l}else if(e.order==="ZYX"){let d=a*h,g=a*f,v=o*h,M=o*f;t[0]=l*h,t[4]=v*c-g,t[8]=d*c+M,t[1]=l*f,t[5]=M*c+d,t[9]=g*c-v,t[2]=-c,t[6]=o*l,t[10]=a*l}else if(e.order==="YZX"){let d=a*l,g=a*c,v=o*l,M=o*c;t[0]=l*h,t[4]=M-d*f,t[8]=v*f+g,t[1]=f,t[5]=a*h,t[9]=-o*h,t[2]=-c*h,t[6]=g*f+v,t[10]=d-M*f}else if(e.order==="XZY"){let d=a*l,g=a*c,v=o*l,M=o*c;t[0]=l*h,t[4]=-f,t[8]=c*h,t[1]=d*f+M,t[5]=a*h,t[9]=g*f-v,t[2]=v*f-g,t[6]=o*h,t[10]=M*f+d}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(om,e,am)}lookAt(e,t,n){let s=this.elements;return Xn.subVectors(e,t),Xn.lengthSq()===0&&(Xn.z=1),Xn.normalize(),Ji.crossVectors(n,Xn),Ji.lengthSq()===0&&(Math.abs(n.z)===1?Xn.x+=1e-4:Xn.z+=1e-4,Xn.normalize(),Ji.crossVectors(n,Xn)),Ji.normalize(),ko.crossVectors(Xn,Ji),s[0]=Ji.x,s[4]=ko.x,s[8]=Xn.x,s[1]=Ji.y,s[5]=ko.y,s[9]=Xn.y,s[2]=Ji.z,s[6]=ko.z,s[10]=Xn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[4],l=n[8],c=n[12],h=n[1],f=n[5],d=n[9],g=n[13],v=n[2],M=n[6],x=n[10],m=n[14],w=n[3],b=n[7],D=n[11],G=n[15],O=s[0],H=s[4],J=s[8],R=s[12],N=s[1],Y=s[5],le=s[9],be=s[13],X=s[2],K=s[6],se=s[10],de=s[14],re=s[3],j=s[7],ve=s[11],he=s[15];return r[0]=a*O+o*N+l*X+c*re,r[4]=a*H+o*Y+l*K+c*j,r[8]=a*J+o*le+l*se+c*ve,r[12]=a*R+o*be+l*de+c*he,r[1]=h*O+f*N+d*X+g*re,r[5]=h*H+f*Y+d*K+g*j,r[9]=h*J+f*le+d*se+g*ve,r[13]=h*R+f*be+d*de+g*he,r[2]=v*O+M*N+x*X+m*re,r[6]=v*H+M*Y+x*K+m*j,r[10]=v*J+M*le+x*se+m*ve,r[14]=v*R+M*be+x*de+m*he,r[3]=w*O+b*N+D*X+G*re,r[7]=w*H+b*Y+D*K+G*j,r[11]=w*J+b*le+D*se+G*ve,r[15]=w*R+b*be+D*de+G*he,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[12],a=e[1],o=e[5],l=e[9],c=e[13],h=e[2],f=e[6],d=e[10],g=e[14],v=e[3],M=e[7],x=e[11],m=e[15];return v*(+r*l*f-s*c*f-r*o*d+n*c*d+s*o*g-n*l*g)+M*(+t*l*g-t*c*d+r*a*d-s*a*g+s*c*h-r*l*h)+x*(+t*c*f-t*o*g-r*a*f+n*a*g+r*o*h-n*c*h)+m*(-s*o*h-t*l*f+t*o*d+s*a*f-n*a*d+n*l*h)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let s=this.elements;return e.isVector3?(s[12]=e.x,s[13]=e.y,s[14]=e.z):(s[12]=e,s[13]=t,s[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8],f=e[9],d=e[10],g=e[11],v=e[12],M=e[13],x=e[14],m=e[15],w=f*x*c-M*d*c+M*l*g-o*x*g-f*l*m+o*d*m,b=v*d*c-h*x*c-v*l*g+a*x*g+h*l*m-a*d*m,D=h*M*c-v*f*c+v*o*g-a*M*g-h*o*m+a*f*m,G=v*f*l-h*M*l-v*o*d+a*M*d+h*o*x-a*f*x,O=t*w+n*b+s*D+r*G;if(O===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let H=1/O;return e[0]=w*H,e[1]=(M*d*r-f*x*r-M*s*g+n*x*g+f*s*m-n*d*m)*H,e[2]=(o*x*r-M*l*r+M*s*c-n*x*c-o*s*m+n*l*m)*H,e[3]=(f*l*r-o*d*r-f*s*c+n*d*c+o*s*g-n*l*g)*H,e[4]=b*H,e[5]=(h*x*r-v*d*r+v*s*g-t*x*g-h*s*m+t*d*m)*H,e[6]=(v*l*r-a*x*r-v*s*c+t*x*c+a*s*m-t*l*m)*H,e[7]=(a*d*r-h*l*r+h*s*c-t*d*c-a*s*g+t*l*g)*H,e[8]=D*H,e[9]=(v*f*r-h*M*r-v*n*g+t*M*g+h*n*m-t*f*m)*H,e[10]=(a*M*r-v*o*r+v*n*c-t*M*c-a*n*m+t*o*m)*H,e[11]=(h*o*r-a*f*r-h*n*c+t*f*c+a*n*g-t*o*g)*H,e[12]=G*H,e[13]=(h*M*s-v*f*s+v*n*d-t*M*d-h*n*x+t*f*x)*H,e[14]=(v*o*s-a*M*s-v*n*l+t*M*l+a*n*x-t*o*x)*H,e[15]=(a*f*s-h*o*s+h*n*l-t*f*l-a*n*d+t*o*d)*H,this}scale(e){let t=this.elements,n=e.x,s=e.y,r=e.z;return t[0]*=n,t[4]*=s,t[8]*=r,t[1]*=n,t[5]*=s,t[9]*=r,t[2]*=n,t[6]*=s,t[10]*=r,t[3]*=n,t[7]*=s,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],s=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,s))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),s=Math.sin(t),r=1-n,a=e.x,o=e.y,l=e.z,c=r*a,h=r*o;return this.set(c*a+n,c*o-s*l,c*l+s*o,0,c*o+s*l,h*o+n,h*l-s*a,0,c*l-s*o,h*l+s*a,r*l*l+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,s,r,a){return this.set(1,n,r,0,e,1,a,0,t,s,1,0,0,0,0,1),this}compose(e,t,n){let s=this.elements,r=t._x,a=t._y,o=t._z,l=t._w,c=r+r,h=a+a,f=o+o,d=r*c,g=r*h,v=r*f,M=a*h,x=a*f,m=o*f,w=l*c,b=l*h,D=l*f,G=n.x,O=n.y,H=n.z;return s[0]=(1-(M+m))*G,s[1]=(g+D)*G,s[2]=(v-b)*G,s[3]=0,s[4]=(g-D)*O,s[5]=(1-(d+m))*O,s[6]=(x+w)*O,s[7]=0,s[8]=(v+b)*H,s[9]=(x-w)*H,s[10]=(1-(d+M))*H,s[11]=0,s[12]=e.x,s[13]=e.y,s[14]=e.z,s[15]=1,this}decompose(e,t,n){let s=this.elements,r=Ys.set(s[0],s[1],s[2]).length(),a=Ys.set(s[4],s[5],s[6]).length(),o=Ys.set(s[8],s[9],s[10]).length();this.determinant()<0&&(r=-r),e.x=s[12],e.y=s[13],e.z=s[14],fi.copy(this);let c=1/r,h=1/a,f=1/o;return fi.elements[0]*=c,fi.elements[1]*=c,fi.elements[2]*=c,fi.elements[4]*=h,fi.elements[5]*=h,fi.elements[6]*=h,fi.elements[8]*=f,fi.elements[9]*=f,fi.elements[10]*=f,t.setFromRotationMatrix(fi),n.x=r,n.y=a,n.z=o,this}makePerspective(e,t,n,s,r,a,o=Fi){let l=this.elements,c=2*r/(t-e),h=2*r/(n-s),f=(t+e)/(t-e),d=(n+s)/(n-s),g,v;if(o===Fi)g=-(a+r)/(a-r),v=-2*a*r/(a-r);else if(o===ga)g=-a/(a-r),v=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return l[0]=c,l[4]=0,l[8]=f,l[12]=0,l[1]=0,l[5]=h,l[9]=d,l[13]=0,l[2]=0,l[6]=0,l[10]=g,l[14]=v,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(e,t,n,s,r,a,o=Fi){let l=this.elements,c=1/(t-e),h=1/(n-s),f=1/(a-r),d=(t+e)*c,g=(n+s)*h,v,M;if(o===Fi)v=(a+r)*f,M=-2*f;else if(o===ga)v=r*f,M=-1*f;else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return l[0]=2*c,l[4]=0,l[8]=0,l[12]=-d,l[1]=0,l[5]=2*h,l[9]=0,l[13]=-g,l[2]=0,l[6]=0,l[10]=M,l[14]=-v,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<16;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},Ys=new F,fi=new Nt,om=new F(0,0,0),am=new F(1,1,1),Ji=new F,ko=new F,Xn=new F,zu=new Nt,Hu=new Ft,Sn=class i{constructor(e=0,t=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=s}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,s=this._order){return this._x=e,this._y=t,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let s=e.elements,r=s[0],a=s[4],o=s[8],l=s[1],c=s[5],h=s[9],f=s[2],d=s[6],g=s[10];switch(t){case"XYZ":this._y=Math.asin(gn(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,g),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-gn(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,g),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin(gn(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-f,g),this._z=Math.atan2(-a,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-gn(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(d,g),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-a,c));break;case"YZX":this._z=Math.asin(gn(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-h,c),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(o,g));break;case"XZY":this._z=Math.asin(-gn(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,g),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return zu.makeRotationFromQuaternion(e),this.setFromRotationMatrix(zu,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return Hu.setFromEuler(this),this.setFromQuaternion(Hu,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Sn.DEFAULT_ORDER="XYZ";var so=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},lm=0,ku=new F,Zs=new Ft,Ii=new Nt,Vo=new F,Vr=new F,cm=new F,hm=new Ft,Vu=new F(1,0,0),Gu=new F(0,1,0),Wu=new F(0,0,1),um={type:"added"},fm={type:"removed"},Cn=class i extends rs{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:lm++}),this.uuid=Ds(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new F,t=new Sn,n=new Ft,s=new F(1,1,1);function r(){n.setFromEuler(t,!1)}function a(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Nt},normalMatrix:{value:new Tt}}),this.matrix=new Nt,this.matrixWorld=new Nt,this.matrixAutoUpdate=i.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=i.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new so,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return Zs.setFromAxisAngle(e,t),this.quaternion.multiply(Zs),this}rotateOnWorldAxis(e,t){return Zs.setFromAxisAngle(e,t),this.quaternion.premultiply(Zs),this}rotateX(e){return this.rotateOnAxis(Vu,e)}rotateY(e){return this.rotateOnAxis(Gu,e)}rotateZ(e){return this.rotateOnAxis(Wu,e)}translateOnAxis(e,t){return ku.copy(e).applyQuaternion(this.quaternion),this.position.add(ku.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(Vu,e)}translateY(e){return this.translateOnAxis(Gu,e)}translateZ(e){return this.translateOnAxis(Wu,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Ii.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Vo.copy(e):Vo.set(e,t,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Vr.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Ii.lookAt(Vr,Vo,this.up):Ii.lookAt(Vo,Vr,this.up),this.quaternion.setFromRotationMatrix(Ii),s&&(Ii.extractRotation(s.matrixWorld),Zs.setFromRotationMatrix(Ii),this.quaternion.premultiply(Zs.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.parent!==null&&e.parent.remove(e),e.parent=this,this.children.push(e),e.dispatchEvent(um)):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(fm)),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Ii.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Ii.multiply(e.parent.matrixWorld)),e.applyMatrix4(Ii),this.add(e),e.updateWorldMatrix(!1,!0),this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(e,t);if(a!==void 0)return a}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Vr,e,cm),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Vr,hm,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}traverse(e){e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,s=t.length;n<s;n++){let r=t[n];(r.matrixWorldAutoUpdate===!0||e===!0)&&r.updateMatrixWorld(e)}}updateWorldMatrix(e,t){let n=this.parent;if(e===!0&&n!==null&&n.matrixWorldAutoUpdate===!0&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),t===!0){let s=this.children;for(let r=0,a=s.length;r<a;r++){let o=s[r];o.matrixWorldAutoUpdate===!0&&o.updateWorldMatrix(!1,!0)}}}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.6,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,this.name!==""&&(s.name=this.name),this.castShadow===!0&&(s.castShadow=!0),this.receiveShadow===!0&&(s.receiveShadow=!0),this.visible===!1&&(s.visible=!1),this.frustumCulled===!1&&(s.frustumCulled=!1),this.renderOrder!==0&&(s.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(s.matrixAutoUpdate=!1),this.isInstancedMesh&&(s.type="InstancedMesh",s.count=this.count,s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.visibility=this._visibility,s.active=this._active,s.bounds=this._bounds.map(o=>({boxInitialized:o.boxInitialized,boxMin:o.box.min.toArray(),boxMax:o.box.max.toArray(),sphereInitialized:o.sphereInitialized,sphereRadius:o.sphere.radius,sphereCenter:o.sphere.center.toArray()})),s.maxGeometryCount=this._maxGeometryCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.geometryCount=this._geometryCount,s.matricesTexture=this._matricesTexture.toJSON(e),this.boundingSphere!==null&&(s.boundingSphere={center:s.boundingSphere.center.toArray(),radius:s.boundingSphere.radius}),this.boundingBox!==null&&(s.boundingBox={min:s.boundingBox.min.toArray(),max:s.boundingBox.max.toArray()}));function r(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(e)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let c=0,h=l.length;c<h;c++){let f=l[c];r(e.shapes,f)}else r(e.shapes,l)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,c=this.material.length;l<c;l++)o.push(r(e.materials,this.material[l]));s.material=o}else s.material=r(e.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];s.animations.push(r(e.animations,l))}}if(t){let o=a(e.geometries),l=a(e.materials),c=a(e.textures),h=a(e.images),f=a(e.shapes),d=a(e.skeletons),g=a(e.animations),v=a(e.nodes);o.length>0&&(n.geometries=o),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),h.length>0&&(n.images=h),f.length>0&&(n.shapes=f),d.length>0&&(n.skeletons=d),g.length>0&&(n.animations=g),v.length>0&&(n.nodes=v)}return n.object=s,n;function a(o){let l=[];for(let c in o){let h=o[c];delete h.metadata,l.push(h)}return l}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let s=e.children[n];this.add(s.clone())}return this}};Cn.DEFAULT_UP=new F(0,1,0);Cn.DEFAULT_MATRIX_AUTO_UPDATE=!0;Cn.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var di=new F,Li=new F,Ol=new F,Ui=new F,$s=new F,Js=new F,Xu=new F,Bl=new F,zl=new F,Hl=new F,Go=!1,or=class i{constructor(e=new F,t=new F,n=new F){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,s){s.subVectors(n,t),di.subVectors(e,t),s.cross(di);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(e,t,n,s,r){di.subVectors(s,t),Li.subVectors(n,t),Ol.subVectors(e,t);let a=di.dot(di),o=di.dot(Li),l=di.dot(Ol),c=Li.dot(Li),h=Li.dot(Ol),f=a*c-o*o;if(f===0)return r.set(0,0,0),null;let d=1/f,g=(c*l-o*h)*d,v=(a*h-o*l)*d;return r.set(1-g-v,v,g)}static containsPoint(e,t,n,s){return this.getBarycoord(e,t,n,s,Ui)===null?!1:Ui.x>=0&&Ui.y>=0&&Ui.x+Ui.y<=1}static getUV(e,t,n,s,r,a,o,l){return Go===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),Go=!0),this.getInterpolation(e,t,n,s,r,a,o,l)}static getInterpolation(e,t,n,s,r,a,o,l){return this.getBarycoord(e,t,n,s,Ui)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,Ui.x),l.addScaledVector(a,Ui.y),l.addScaledVector(o,Ui.z),l)}static isFrontFacing(e,t,n,s){return di.subVectors(n,t),Li.subVectors(e,t),di.cross(Li).dot(s)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,s){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[s]),this}setFromAttributeAndIndices(e,t,n,s){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,s),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return di.subVectors(this.c,this.b),Li.subVectors(this.a,this.b),di.cross(Li).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getUV(e,t,n,s,r){return Go===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),Go=!0),i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}getInterpolation(e,t,n,s,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,s=this.b,r=this.c,a,o;$s.subVectors(s,n),Js.subVectors(r,n),Bl.subVectors(e,n);let l=$s.dot(Bl),c=Js.dot(Bl);if(l<=0&&c<=0)return t.copy(n);zl.subVectors(e,s);let h=$s.dot(zl),f=Js.dot(zl);if(h>=0&&f<=h)return t.copy(s);let d=l*f-h*c;if(d<=0&&l>=0&&h<=0)return a=l/(l-h),t.copy(n).addScaledVector($s,a);Hl.subVectors(e,r);let g=$s.dot(Hl),v=Js.dot(Hl);if(v>=0&&g<=v)return t.copy(r);let M=g*c-l*v;if(M<=0&&c>=0&&v<=0)return o=c/(c-v),t.copy(n).addScaledVector(Js,o);let x=h*v-g*f;if(x<=0&&f-h>=0&&g-v>=0)return Xu.subVectors(r,s),o=(f-h)/(f-h+(g-v)),t.copy(s).addScaledVector(Xu,o);let m=1/(x+M+d);return a=M*m,o=d*m,t.copy(n).addScaledVector($s,a).addScaledVector(Js,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},Wf={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ki={h:0,s:0,l:0},Wo={h:0,s:0,l:0};function kl(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var at=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let s=e;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=on){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,Wt.toWorkingColorSpace(this,t),this}setRGB(e,t,n,s=Wt.workingColorSpace){return this.r=e,this.g=t,this.b=n,Wt.toWorkingColorSpace(this,s),this}setHSL(e,t,n,s=Wt.workingColorSpace){if(e=jc(e,1),t=gn(t,0,1),n=gn(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,a=2*n-r;this.r=kl(a,r,e+1/3),this.g=kl(a,r,e),this.b=kl(a,r,e-1/3)}return Wt.toWorkingColorSpace(this,s),this}setStyle(e,t=on){function n(r){r!==void 0&&parseFloat(r)<1&&console.warn("THREE.Color: Alpha component of "+e+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseInt(r[1],10))/100,Math.min(100,parseInt(r[2],10))/100,Math.min(100,parseInt(r[3],10))/100,t);break;case"hsl":case"hsla":if(r=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:console.warn("THREE.Color: Unknown color model "+e)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(a===6)return this.setHex(parseInt(r,16),t);console.warn("THREE.Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=on){let n=Wf[e.toLowerCase()];return n!==void 0?this.setHex(n,t):console.warn("THREE.Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ur(e.r),this.g=ur(e.g),this.b=ur(e.b),this}copyLinearToSRGB(e){return this.r=Cl(e.r),this.g=Cl(e.g),this.b=Cl(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=on){return Wt.fromWorkingColorSpace(Tn.copy(this),e),Math.round(gn(Tn.r*255,0,255))*65536+Math.round(gn(Tn.g*255,0,255))*256+Math.round(gn(Tn.b*255,0,255))}getHexString(e=on){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=Wt.workingColorSpace){Wt.fromWorkingColorSpace(Tn.copy(this),t);let n=Tn.r,s=Tn.g,r=Tn.b,a=Math.max(n,s,r),o=Math.min(n,s,r),l,c,h=(o+a)/2;if(o===a)l=0,c=0;else{let f=a-o;switch(c=h<=.5?f/(a+o):f/(2-a-o),a){case n:l=(s-r)/f+(s<r?6:0);break;case s:l=(r-n)/f+2;break;case r:l=(n-s)/f+4;break}l/=6}return e.h=l,e.s=c,e.l=h,e}getRGB(e,t=Wt.workingColorSpace){return Wt.fromWorkingColorSpace(Tn.copy(this),t),e.r=Tn.r,e.g=Tn.g,e.b=Tn.b,e}getStyle(e=on){Wt.fromWorkingColorSpace(Tn.copy(this),e);let t=Tn.r,n=Tn.g,s=Tn.b;return e!==on?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(e,t,n){return this.getHSL(Ki),this.setHSL(Ki.h+e,Ki.s+t,Ki.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(Ki),e.getHSL(Wo);let n=Zr(Ki.h,Wo.h,t),s=Zr(Ki.s,Wo.s,t),r=Zr(Ki.l,Wo.l,t);return this.setHSL(n,s,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,s=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*s,this.g=r[1]*t+r[4]*n+r[7]*s,this.b=r[2]*t+r[5]*n+r[8]*s,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Tn=new at;at.NAMES=Wf;var dm=0,mi=class extends rs{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:dm++}),this.uuid=Ds(),this.name="",this.type="Material",this.blending=hr,this.side=ss,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=tc,this.blendDst=nc,this.blendEquation=Ms,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new at(0,0,0),this.blendAlpha=0,this.depthFunc=ha,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Iu,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Vs,this.stencilZFail=Vs,this.stencilZPass=Vs,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBuild(){}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){console.warn(`THREE.Material: parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){console.warn(`THREE.Material: '${t}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.6,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==hr&&(n.blending=this.blending),this.side!==ss&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==tc&&(n.blendSrc=this.blendSrc),this.blendDst!==nc&&(n.blendDst=this.blendDst),this.blendEquation!==Ms&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==ha&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==Iu&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==Vs&&(n.stencilFail=this.stencilFail),this.stencilZFail!==Vs&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==Vs&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let l=r[o];delete l.metadata,a.push(l)}return a}if(t){let r=s(e.textures),a=s(e.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let s=t.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}},Ts=class extends mi{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new at(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.combine=Yc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}};var hn=new F,Xo=new Me,tn=class{constructor(e,t,n=!1){if(Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Lu,this._updateRange={offset:0,count:-1},this.updateRanges=[],this.gpuType=ji,this.version=0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}get updateRange(){return console.warn("THREE.BufferAttribute: updateRange() is deprecated and will be removed in r169. Use addUpdateRange() instead."),this._updateRange}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[e+s]=t.array[n+s];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Xo.fromBufferAttribute(this,t),Xo.applyMatrix3(e),this.setXY(t,Xo.x,Xo.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)hn.fromBufferAttribute(this,t),hn.applyMatrix3(e),this.setXYZ(t,hn.x,hn.y,hn.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)hn.fromBufferAttribute(this,t),hn.applyMatrix4(e),this.setXYZ(t,hn.x,hn.y,hn.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)hn.fromBufferAttribute(this,t),hn.applyNormalMatrix(e),this.setXYZ(t,hn.x,hn.y,hn.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)hn.fromBufferAttribute(this,t),hn.transformDirection(e),this.setXYZ(t,hn.x,hn.y,hn.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=rr(n,this.array)),n}setComponent(e,t,n){return this.normalized&&(n=Dn(n,this.array)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=rr(t,this.array)),t}setX(e,t){return this.normalized&&(t=Dn(t,this.array)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=rr(t,this.array)),t}setY(e,t){return this.normalized&&(t=Dn(t,this.array)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=rr(t,this.array)),t}setZ(e,t){return this.normalized&&(t=Dn(t,this.array)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=rr(t,this.array)),t}setW(e,t){return this.normalized&&(t=Dn(t,this.array)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=Dn(t,this.array),n=Dn(n,this.array)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,s){return e*=this.itemSize,this.normalized&&(t=Dn(t,this.array),n=Dn(n,this.array),s=Dn(s,this.array)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e*=this.itemSize,this.normalized&&(t=Dn(t,this.array),n=Dn(n,this.array),s=Dn(s,this.array),r=Dn(r,this.array)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(e.name=this.name),this.usage!==Lu&&(e.usage=this.usage),e}};var Ma=class extends tn{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var ba=class extends tn{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var gt=class extends tn{constructor(e,t,n){super(new Float32Array(e),t,n)}};var pm=0,ei=new Nt,Vl=new Cn,Ks=new F,qn=new Hi,Gr=new Hi,mn=new F,Xt=class i extends rs{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:pm++}),this.uuid=Ds(),this.name="",this.type="BufferGeometry",this.index=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(Gf(e)?ba:Ma)(e,1):this.index=e,this}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Tt().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(e),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(e){return ei.makeRotationFromQuaternion(e),this.applyMatrix4(ei),this}rotateX(e){return ei.makeRotationX(e),this.applyMatrix4(ei),this}rotateY(e){return ei.makeRotationY(e),this.applyMatrix4(ei),this}rotateZ(e){return ei.makeRotationZ(e),this.applyMatrix4(ei),this}translate(e,t,n){return ei.makeTranslation(e,t,n),this.applyMatrix4(ei),this}scale(e,t,n){return ei.makeScale(e,t,n),this.applyMatrix4(ei),this}lookAt(e){return Vl.lookAt(e),Vl.updateMatrix(),this.applyMatrix4(Vl.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Ks).negate(),this.translate(Ks.x,Ks.y,Ks.z),this}setFromPoints(e){let t=[];for(let n=0,s=e.length;n<s;n++){let r=e[n];t.push(r.x,r.y,r.z||0)}return this.setAttribute("position",new gt(t,3)),this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Hi);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingBox.set(new F(-1/0,-1/0,-1/0),new F(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,s=t.length;n<s;n++){let r=t[n];qn.setFromBufferAttribute(r),this.morphTargetsRelative?(mn.addVectors(this.boundingBox.min,qn.min),this.boundingBox.expandByPoint(mn),mn.addVectors(this.boundingBox.max,qn.max),this.boundingBox.expandByPoint(mn)):(this.boundingBox.expandByPoint(qn.min),this.boundingBox.expandByPoint(qn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new os);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingSphere.set(new F,1/0);return}if(e){let n=this.boundingSphere.center;if(qn.setFromBufferAttribute(e),t)for(let r=0,a=t.length;r<a;r++){let o=t[r];Gr.setFromBufferAttribute(o),this.morphTargetsRelative?(mn.addVectors(qn.min,Gr.min),qn.expandByPoint(mn),mn.addVectors(qn.max,Gr.max),qn.expandByPoint(mn)):(qn.expandByPoint(Gr.min),qn.expandByPoint(Gr.max))}qn.getCenter(n);let s=0;for(let r=0,a=e.count;r<a;r++)mn.fromBufferAttribute(e,r),s=Math.max(s,n.distanceToSquared(mn));if(t)for(let r=0,a=t.length;r<a;r++){let o=t[r],l=this.morphTargetsRelative;for(let c=0,h=o.count;c<h;c++)mn.fromBufferAttribute(o,c),l&&(Ks.fromBufferAttribute(e,c),mn.add(Ks)),s=Math.max(s,n.distanceToSquared(mn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.array,s=t.position.array,r=t.normal.array,a=t.uv.array,o=s.length/3;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new tn(new Float32Array(4*o),4));let l=this.getAttribute("tangent").array,c=[],h=[];for(let N=0;N<o;N++)c[N]=new F,h[N]=new F;let f=new F,d=new F,g=new F,v=new Me,M=new Me,x=new Me,m=new F,w=new F;function b(N,Y,le){f.fromArray(s,N*3),d.fromArray(s,Y*3),g.fromArray(s,le*3),v.fromArray(a,N*2),M.fromArray(a,Y*2),x.fromArray(a,le*2),d.sub(f),g.sub(f),M.sub(v),x.sub(v);let be=1/(M.x*x.y-x.x*M.y);isFinite(be)&&(m.copy(d).multiplyScalar(x.y).addScaledVector(g,-M.y).multiplyScalar(be),w.copy(g).multiplyScalar(M.x).addScaledVector(d,-x.x).multiplyScalar(be),c[N].add(m),c[Y].add(m),c[le].add(m),h[N].add(w),h[Y].add(w),h[le].add(w))}let D=this.groups;D.length===0&&(D=[{start:0,count:n.length}]);for(let N=0,Y=D.length;N<Y;++N){let le=D[N],be=le.start,X=le.count;for(let K=be,se=be+X;K<se;K+=3)b(n[K+0],n[K+1],n[K+2])}let G=new F,O=new F,H=new F,J=new F;function R(N){H.fromArray(r,N*3),J.copy(H);let Y=c[N];G.copy(Y),G.sub(H.multiplyScalar(H.dot(Y))).normalize(),O.crossVectors(J,Y);let be=O.dot(h[N])<0?-1:1;l[N*4]=G.x,l[N*4+1]=G.y,l[N*4+2]=G.z,l[N*4+3]=be}for(let N=0,Y=D.length;N<Y;++N){let le=D[N],be=le.start,X=le.count;for(let K=be,se=be+X;K<se;K+=3)R(n[K+0]),R(n[K+1]),R(n[K+2])}}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new tn(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let d=0,g=n.count;d<g;d++)n.setXYZ(d,0,0,0);let s=new F,r=new F,a=new F,o=new F,l=new F,c=new F,h=new F,f=new F;if(e)for(let d=0,g=e.count;d<g;d+=3){let v=e.getX(d+0),M=e.getX(d+1),x=e.getX(d+2);s.fromBufferAttribute(t,v),r.fromBufferAttribute(t,M),a.fromBufferAttribute(t,x),h.subVectors(a,r),f.subVectors(s,r),h.cross(f),o.fromBufferAttribute(n,v),l.fromBufferAttribute(n,M),c.fromBufferAttribute(n,x),o.add(h),l.add(h),c.add(h),n.setXYZ(v,o.x,o.y,o.z),n.setXYZ(M,l.x,l.y,l.z),n.setXYZ(x,c.x,c.y,c.z)}else for(let d=0,g=t.count;d<g;d+=3)s.fromBufferAttribute(t,d+0),r.fromBufferAttribute(t,d+1),a.fromBufferAttribute(t,d+2),h.subVectors(a,r),f.subVectors(s,r),h.cross(f),n.setXYZ(d+0,h.x,h.y,h.z),n.setXYZ(d+1,h.x,h.y,h.z),n.setXYZ(d+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)mn.fromBufferAttribute(e,t),mn.normalize(),e.setXYZ(t,mn.x,mn.y,mn.z)}toNonIndexed(){function e(o,l){let c=o.array,h=o.itemSize,f=o.normalized,d=new c.constructor(l.length*h),g=0,v=0;for(let M=0,x=l.length;M<x;M++){o.isInterleavedBufferAttribute?g=l[M]*o.data.stride+o.offset:g=l[M]*h;for(let m=0;m<h;m++)d[v++]=c[g++]}return new tn(d,h,f)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,s=this.attributes;for(let o in s){let l=s[o],c=e(l,n);t.setAttribute(o,c)}let r=this.morphAttributes;for(let o in r){let l=[],c=r[o];for(let h=0,f=c.length;h<f;h++){let d=c[h],g=e(d,n);l.push(g)}t.morphAttributes[o]=l}t.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let c=a[o];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.6,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.type,this.name!==""&&(e.name=this.name),Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(e[c]=l[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let l in n){let c=n[l];e.data.attributes[l]=c.toJSON(e.data)}let s={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],h=[];for(let f=0,d=c.length;f<d;f++){let g=c[f];h.push(g.toJSON(e.data))}h.length>0&&(s[l]=h,r=!0)}r&&(e.data.morphAttributes=s,e.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(e.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere={center:o.center.toArray(),radius:o.radius}),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone(t));let s=e.attributes;for(let c in s){let h=s[c];this.setAttribute(c,h.clone(t))}let r=e.morphAttributes;for(let c in r){let h=[],f=r[c];for(let d=0,g=f.length;d<g;d++)h.push(f[d].clone(t));this.morphAttributes[c]=h}this.morphTargetsRelative=e.morphTargetsRelative;let a=e.groups;for(let c=0,h=a.length;c<h;c++){let f=a[c];this.addGroup(f.start,f.count,f.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=e.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},qu=new Nt,vs=new io,qo=new os,Yu=new F,Qs=new F,js=new F,er=new F,Gl=new F,Yo=new F,Zo=new Me,$o=new Me,Jo=new Me,Zu=new F,$u=new F,Ju=new F,Ko=new F,Qo=new F,Ct=class extends Cn{constructor(e=new Xt,t=new Ts){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=e.morphTargetInfluences.slice()),e.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary)),this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(e,t){let n=this.geometry,s=n.attributes.position,r=n.morphAttributes.position,a=n.morphTargetsRelative;t.fromBufferAttribute(s,e);let o=this.morphTargetInfluences;if(r&&o){Yo.set(0,0,0);for(let l=0,c=r.length;l<c;l++){let h=o[l],f=r[l];h!==0&&(Gl.fromBufferAttribute(f,e),a?Yo.addScaledVector(Gl,h):Yo.addScaledVector(Gl.sub(t),h))}t.add(Yo)}return t}raycast(e,t){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),qo.copy(n.boundingSphere),qo.applyMatrix4(r),vs.copy(e.ray).recast(e.near),!(qo.containsPoint(vs.origin)===!1&&(vs.intersectSphere(qo,Yu)===null||vs.origin.distanceToSquared(Yu)>(e.far-e.near)**2))&&(qu.copy(r).invert(),vs.copy(e.ray).applyMatrix4(qu),!(n.boundingBox!==null&&vs.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,vs)))}_computeIntersections(e,t,n){let s,r=this.geometry,a=this.material,o=r.index,l=r.attributes.position,c=r.attributes.uv,h=r.attributes.uv1,f=r.attributes.normal,d=r.groups,g=r.drawRange;if(o!==null)if(Array.isArray(a))for(let v=0,M=d.length;v<M;v++){let x=d[v],m=a[x.materialIndex],w=Math.max(x.start,g.start),b=Math.min(o.count,Math.min(x.start+x.count,g.start+g.count));for(let D=w,G=b;D<G;D+=3){let O=o.getX(D),H=o.getX(D+1),J=o.getX(D+2);s=jo(this,m,e,n,c,h,f,O,H,J),s&&(s.faceIndex=Math.floor(D/3),s.face.materialIndex=x.materialIndex,t.push(s))}}else{let v=Math.max(0,g.start),M=Math.min(o.count,g.start+g.count);for(let x=v,m=M;x<m;x+=3){let w=o.getX(x),b=o.getX(x+1),D=o.getX(x+2);s=jo(this,a,e,n,c,h,f,w,b,D),s&&(s.faceIndex=Math.floor(x/3),t.push(s))}}else if(l!==void 0)if(Array.isArray(a))for(let v=0,M=d.length;v<M;v++){let x=d[v],m=a[x.materialIndex],w=Math.max(x.start,g.start),b=Math.min(l.count,Math.min(x.start+x.count,g.start+g.count));for(let D=w,G=b;D<G;D+=3){let O=D,H=D+1,J=D+2;s=jo(this,m,e,n,c,h,f,O,H,J),s&&(s.faceIndex=Math.floor(D/3),s.face.materialIndex=x.materialIndex,t.push(s))}}else{let v=Math.max(0,g.start),M=Math.min(l.count,g.start+g.count);for(let x=v,m=M;x<m;x+=3){let w=x,b=x+1,D=x+2;s=jo(this,a,e,n,c,h,f,w,b,D),s&&(s.faceIndex=Math.floor(x/3),t.push(s))}}}};function mm(i,e,t,n,s,r,a,o){let l;if(e.side===Rn?l=n.intersectTriangle(a,r,s,!0,o):l=n.intersectTriangle(s,r,a,e.side===ss,o),l===null)return null;Qo.copy(o),Qo.applyMatrix4(i.matrixWorld);let c=t.ray.origin.distanceTo(Qo);return c<t.near||c>t.far?null:{distance:c,point:Qo.clone(),object:i}}function jo(i,e,t,n,s,r,a,o,l,c){i.getVertexPosition(o,Qs),i.getVertexPosition(l,js),i.getVertexPosition(c,er);let h=mm(i,e,t,n,Qs,js,er,Ko);if(h){s&&(Zo.fromBufferAttribute(s,o),$o.fromBufferAttribute(s,l),Jo.fromBufferAttribute(s,c),h.uv=or.getInterpolation(Ko,Qs,js,er,Zo,$o,Jo,new Me)),r&&(Zo.fromBufferAttribute(r,o),$o.fromBufferAttribute(r,l),Jo.fromBufferAttribute(r,c),h.uv1=or.getInterpolation(Ko,Qs,js,er,Zo,$o,Jo,new Me),h.uv2=h.uv1),a&&(Zu.fromBufferAttribute(a,o),$u.fromBufferAttribute(a,l),Ju.fromBufferAttribute(a,c),h.normal=or.getInterpolation(Ko,Qs,js,er,Zu,$u,Ju,new F),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let f={a:o,b:l,c,normal:new F,materialIndex:0};or.getNormal(Qs,js,er,f.normal),h.face=f}return h}var It=class i extends Xt{constructor(e=1,t=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let l=[],c=[],h=[],f=[],d=0,g=0;v("z","y","x",-1,-1,n,t,e,a,r,0),v("z","y","x",1,-1,n,t,-e,a,r,1),v("x","z","y",1,1,e,n,t,s,a,2),v("x","z","y",1,-1,e,n,-t,s,a,3),v("x","y","z",1,-1,e,t,n,s,r,4),v("x","y","z",-1,-1,e,t,-n,s,r,5),this.setIndex(l),this.setAttribute("position",new gt(c,3)),this.setAttribute("normal",new gt(h,3)),this.setAttribute("uv",new gt(f,2));function v(M,x,m,w,b,D,G,O,H,J,R){let N=D/H,Y=G/J,le=D/2,be=G/2,X=O/2,K=H+1,se=J+1,de=0,re=0,j=new F;for(let ve=0;ve<se;ve++){let he=ve*Y-be;for(let Ee=0;Ee<K;Ee++){let ee=Ee*N-le;j[M]=ee*w,j[x]=he*b,j[m]=X,c.push(j.x,j.y,j.z),j[M]=0,j[x]=0,j[m]=O>0?1:-1,h.push(j.x,j.y,j.z),f.push(Ee/H),f.push(1-ve/J),de+=1}}for(let ve=0;ve<J;ve++)for(let he=0;he<H;he++){let Ee=d+he+K*ve,ee=d+he+K*(ve+1),ge=d+(he+1)+K*(ve+1),Ne=d+(he+1)+K*ve;l.push(Ee,ee,Ne),l.push(ee,ge,Ne),re+=6}o.addGroup(g,re,R),g+=re,d+=de}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};function xr(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let s=i[t][n];s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)?s.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=s.clone():Array.isArray(s)?e[t][n]=s.slice():e[t][n]=s}}return e}function Nn(i){let e={};for(let t=0;t<i.length;t++){let n=xr(i[t]);for(let s in n)e[s]=n[s]}return e}function gm(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Xf(i){return i.getRenderTarget()===null?i.outputColorSpace:Wt.workingColorSpace}var eh={clone:xr,merge:Nn},xm=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,vm=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,En=class extends mi{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=xm,this.fragmentShader=vm,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={derivatives:!1,fragDepth:!1,drawBuffers:!1,shaderTextureLOD:!1,clipCullDistance:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=xr(e.uniforms),this.uniformsGroups=gm(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?t.uniforms[s]={type:"t",value:a.toJSON(e).uuid}:a&&a.isColor?t.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?t.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?t.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?t.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?t.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?t.uniforms[s]={type:"m4",value:a.toArray()}:t.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}},Sa=class extends Cn{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Nt,this.projectionMatrix=new Nt,this.projectionMatrixInverse=new Nt,this.coordinateSystem=Fi}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(e,t){super.updateWorldMatrix(e,t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},An=class extends Sa{constructor(e=50,t=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=to*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(Yr*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return to*2*Math.atan(Math.tan(Yr*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}setViewOffset(e,t,n,s,r,a){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(Yr*.5*this.fov)/this.zoom,n=2*t,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,c=a.fullHeight;r+=a.offsetX*s/l,t-=a.offsetY*n/c,s*=a.width/l,n*=a.height/c}let o=this.filmOffset;o!==0&&(r+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,t,t-n,e,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},tr=-90,nr=1,hc=class extends Cn{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new An(tr,nr,e,t);s.layers=this.layers,this.add(s);let r=new An(tr,nr,e,t);r.layers=this.layers,this.add(r);let a=new An(tr,nr,e,t);a.layers=this.layers,this.add(a);let o=new An(tr,nr,e,t);o.layers=this.layers,this.add(o);let l=new An(tr,nr,e,t);l.layers=this.layers,this.add(l);let c=new An(tr,nr,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,s,r,a,o,l]=t;for(let c of t)this.remove(c);if(e===Fi)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(e===ga)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,l,c,h]=this.children,f=e.getRenderTarget(),d=e.getActiveCubeFace(),g=e.getActiveMipmapLevel(),v=e.xr.enabled;e.xr.enabled=!1;let M=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,e.setRenderTarget(n,0,s),e.render(t,r),e.setRenderTarget(n,1,s),e.render(t,a),e.setRenderTarget(n,2,s),e.render(t,o),e.setRenderTarget(n,3,s),e.render(t,l),e.setRenderTarget(n,4,s),e.render(t,c),n.texture.generateMipmaps=M,e.setRenderTarget(n,5,s),e.render(t,h),e.setRenderTarget(f,d,g),e.xr.enabled=v,n.texture.needsPMREMUpdate=!0}},Ea=class extends Zn{constructor(e,t,n,s,r,a,o,l,c,h){e=e!==void 0?e:[],t=t!==void 0?t:pr,super(e,t,n,s,r,a,o,l,c,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},uc=class extends zi{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},s=[n,n,n,n,n,n];t.encoding!==void 0&&($r("THREE.WebGLCubeRenderTarget: option.encoding has been replaced by option.colorSpace."),t.colorSpace=t.encoding===ws?on:Hn),this.texture=new Ea(s,t.mapping,t.wrapS,t.wrapT,t.magFilter,t.minFilter,t.format,t.type,t.anisotropy,t.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.generateMipmaps=t.generateMipmaps!==void 0?t.generateMipmaps:!1,this.texture.minFilter=t.minFilter!==void 0?t.minFilter:ti}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},s=new It(5,5,5),r=new En({name:"CubemapFromEquirect",uniforms:xr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Rn,blending:es});r.uniforms.tEquirect.value=t;let a=new Ct(s,r),o=t.minFilter;return t.minFilter===jr&&(t.minFilter=ti),new hc(1,10,this).update(e,a),t.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(e,t,n,s){let r=e.getRenderTarget();for(let a=0;a<6;a++)e.setRenderTarget(this,a),e.clear(t,n,s);e.setRenderTarget(r)}},Wl=new F,_m=new F,ym=new Tt,Ni=class{constructor(e=new F(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,s){return this.normal.set(e,t,n),this.constant=s,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let s=Wl.subVectors(n,t).cross(_m.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(s,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t){let n=e.delta(Wl),s=this.normal.dot(n);if(s===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let r=-(e.start.dot(this.normal)+this.constant)/s;return r<0||r>1?null:t.copy(e.start).addScaledVector(n,r)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||ym.getNormalMatrix(e),s=this.coplanarPoint(Wl).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}},_s=new os,ea=new F,ro=class{constructor(e=new Ni,t=new Ni,n=new Ni,s=new Ni,r=new Ni,a=new Ni){this.planes=[e,t,n,s,r,a]}set(e,t,n,s,r,a){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=Fi){let n=this.planes,s=e.elements,r=s[0],a=s[1],o=s[2],l=s[3],c=s[4],h=s[5],f=s[6],d=s[7],g=s[8],v=s[9],M=s[10],x=s[11],m=s[12],w=s[13],b=s[14],D=s[15];if(n[0].setComponents(l-r,d-c,x-g,D-m).normalize(),n[1].setComponents(l+r,d+c,x+g,D+m).normalize(),n[2].setComponents(l+a,d+h,x+v,D+w).normalize(),n[3].setComponents(l-a,d-h,x-v,D-w).normalize(),n[4].setComponents(l-o,d-f,x-M,D-b).normalize(),t===Fi)n[5].setComponents(l+o,d+f,x+M,D+b).normalize();else if(t===ga)n[5].setComponents(o,f,M,b).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),_s.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),_s.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(_s)}intersectsSprite(e){return _s.center.set(0,0,0),_s.radius=.7071067811865476,_s.applyMatrix4(e.matrixWorld),this.intersectsSphere(_s)}intersectsSphere(e){let t=this.planes,n=e.center,s=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let s=t[n];if(ea.x=s.normal.x>0?e.max.x:e.min.x,ea.y=s.normal.y>0?e.max.y:e.min.y,ea.z=s.normal.z>0?e.max.z:e.min.z,s.distanceToPoint(ea)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};function qf(){let i=null,e=!1,t=null,n=null;function s(r,a){t(r,a),n=i.requestAnimationFrame(s)}return{start:function(){e!==!0&&t!==null&&(n=i.requestAnimationFrame(s),e=!0)},stop:function(){i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function Mm(i,e){let t=e.isWebGL2,n=new WeakMap;function s(c,h){let f=c.array,d=c.usage,g=f.byteLength,v=i.createBuffer();i.bindBuffer(h,v),i.bufferData(h,f,d),c.onUploadCallback();let M;if(f instanceof Float32Array)M=i.FLOAT;else if(f instanceof Uint16Array)if(c.isFloat16BufferAttribute)if(t)M=i.HALF_FLOAT;else throw new Error("THREE.WebGLAttributes: Usage of Float16BufferAttribute requires WebGL2.");else M=i.UNSIGNED_SHORT;else if(f instanceof Int16Array)M=i.SHORT;else if(f instanceof Uint32Array)M=i.UNSIGNED_INT;else if(f instanceof Int32Array)M=i.INT;else if(f instanceof Int8Array)M=i.BYTE;else if(f instanceof Uint8Array)M=i.UNSIGNED_BYTE;else if(f instanceof Uint8ClampedArray)M=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+f);return{buffer:v,type:M,bytesPerElement:f.BYTES_PER_ELEMENT,version:c.version,size:g}}function r(c,h,f){let d=h.array,g=h._updateRange,v=h.updateRanges;if(i.bindBuffer(f,c),g.count===-1&&v.length===0&&i.bufferSubData(f,0,d),v.length!==0){for(let M=0,x=v.length;M<x;M++){let m=v[M];t?i.bufferSubData(f,m.start*d.BYTES_PER_ELEMENT,d,m.start,m.count):i.bufferSubData(f,m.start*d.BYTES_PER_ELEMENT,d.subarray(m.start,m.start+m.count))}h.clearUpdateRanges()}g.count!==-1&&(t?i.bufferSubData(f,g.offset*d.BYTES_PER_ELEMENT,d,g.offset,g.count):i.bufferSubData(f,g.offset*d.BYTES_PER_ELEMENT,d.subarray(g.offset,g.offset+g.count)),g.count=-1),h.onUploadCallback()}function a(c){return c.isInterleavedBufferAttribute&&(c=c.data),n.get(c)}function o(c){c.isInterleavedBufferAttribute&&(c=c.data);let h=n.get(c);h&&(i.deleteBuffer(h.buffer),n.delete(c))}function l(c,h){if(c.isGLBufferAttribute){let d=n.get(c);(!d||d.version<c.version)&&n.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}c.isInterleavedBufferAttribute&&(c=c.data);let f=n.get(c);if(f===void 0)n.set(c,s(c,h));else if(f.version<c.version){if(f.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");r(f.buffer,c,h),f.version=c.version}}return{get:a,remove:o,update:l}}var xn=class i extends Xt{constructor(e=1,t=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:s};let r=e/2,a=t/2,o=Math.floor(n),l=Math.floor(s),c=o+1,h=l+1,f=e/o,d=t/l,g=[],v=[],M=[],x=[];for(let m=0;m<h;m++){let w=m*d-a;for(let b=0;b<c;b++){let D=b*f-r;v.push(D,-w,0),M.push(0,0,1),x.push(b/o),x.push(1-m/l)}}for(let m=0;m<l;m++)for(let w=0;w<o;w++){let b=w+c*m,D=w+c*(m+1),G=w+1+c*(m+1),O=w+1+c*m;g.push(b,D,O),g.push(D,G,O)}this.setIndex(g),this.setAttribute("position",new gt(v,3)),this.setAttribute("normal",new gt(M,3)),this.setAttribute("uv",new gt(x,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}},bm=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Sm=`#ifdef USE_ALPHAHASH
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
#endif`,Em=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,wm=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Tm=`#ifdef USE_ALPHATEST
	if ( diffuseColor.a < alphaTest ) discard;
#endif`,Am=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Rm=`#ifdef USE_AOMAP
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
#endif`,Cm=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Pm=`#ifdef USE_BATCHING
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
#endif`,Im=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( batchId );
#endif`,Lm=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Um=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Dm=`float G_BlinnPhong_Implicit( ) {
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
} // validated`,Nm=`#ifdef USE_IRIDESCENCE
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
#endif`,Fm=`#ifdef USE_BUMPMAP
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
#endif`,Om=`#if NUM_CLIPPING_PLANES > 0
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
#endif`,Bm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,zm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Hm=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,km=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,Vm=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,Gm=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	varying vec3 vColor;
#endif`,Wm=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif`,Xm=`#define PI 3.141592653589793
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
} // validated`,qm=`#ifdef ENVMAP_TYPE_CUBE_UV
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
#endif`,Ym=`vec3 transformedNormal = objectNormal;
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
#endif`,Zm=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,$m=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Jm=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Km=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,Qm="gl_FragColor = linearToOutputTexel( gl_FragColor );",jm=`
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
}`,e0=`#ifdef USE_ENVMAP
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
#endif`,t0=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,n0=`#ifdef USE_ENVMAP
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
#endif`,i0=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,s0=`#ifdef USE_ENVMAP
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
#endif`,r0=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,o0=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,a0=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,l0=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,c0=`#ifdef USE_GRADIENTMAP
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
}`,h0=`#ifdef USE_LIGHTMAP
	vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
	vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
	reflectedLight.indirectDiffuse += lightMapIrradiance;
#endif`,u0=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,f0=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,d0=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,p0=`uniform bool receiveShadow;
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
#endif`,m0=`#ifdef USE_ENVMAP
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
#endif`,g0=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,x0=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,v0=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,_0=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,y0=`PhysicalMaterial material;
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
#endif`,M0=`struct PhysicalMaterial {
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
}`,b0=`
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
#endif`,S0=`#if defined( RE_IndirectDiffuse )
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
#endif`,E0=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,w0=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	gl_FragDepthEXT = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,T0=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,A0=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		varying float vFragDepth;
		varying float vIsPerspective;
	#else
		uniform float logDepthBufFC;
	#endif
#endif`,R0=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		vFragDepth = 1.0 + gl_Position.w;
		vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
	#else
		if ( isPerspectiveMatrix( projectionMatrix ) ) {
			gl_Position.z = log2( max( EPSILON, gl_Position.w + 1.0 ) ) * logDepthBufFC - 1.0;
			gl_Position.z *= gl_Position.w;
		}
	#endif
#endif`,C0=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = vec4( mix( pow( sampledDiffuseColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), sampledDiffuseColor.rgb * 0.0773993808, vec3( lessThanEqual( sampledDiffuseColor.rgb, vec3( 0.04045 ) ) ) ), sampledDiffuseColor.w );
	
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,P0=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,I0=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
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
#endif`,L0=`#if defined( USE_POINTS_UV )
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
#endif`,U0=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,D0=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,N0=`#if defined( USE_MORPHCOLORS ) && defined( MORPHTARGETS_TEXTURE )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,F0=`#ifdef USE_MORPHNORMALS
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
#endif`,O0=`#ifdef USE_MORPHTARGETS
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
#endif`,B0=`#ifdef USE_MORPHTARGETS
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
#endif`,z0=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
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
vec3 nonPerturbedNormal = normal;`,H0=`#ifdef USE_NORMALMAP_OBJECTSPACE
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
#endif`,k0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,V0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,G0=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,W0=`#ifdef USE_NORMALMAP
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
#endif`,X0=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,q0=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Y0=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Z0=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,$0=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,J0=`vec3 packNormalToRGB( const in vec3 normal ) {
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
}`,K0=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Q0=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,j0=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,eg=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,tg=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,ng=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,ig=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,sg=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,rg=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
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
#endif`,og=`float getShadowMask() {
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
}`,ag=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,lg=`#ifdef USE_SKINNING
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
#endif`,cg=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,hg=`#ifdef USE_SKINNING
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
#endif`,ug=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,fg=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,dg=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,pg=`#ifndef saturate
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
vec3 CustomToneMapping( vec3 color ) { return color; }`,mg=`#ifdef USE_TRANSMISSION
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
#endif`,gg=`#ifdef USE_TRANSMISSION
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
#endif`,xg=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,vg=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,_g=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,yg=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Mg=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,bg=`uniform sampler2D t2D;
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
}`,Sg=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Eg=`#ifdef ENVMAP_TYPE_CUBE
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
}`,wg=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Tg=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Ag=`#include <common>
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
}`,Rg=`#if DEPTH_PACKING == 3200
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
}`,Cg=`#define DISTANCE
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
}`,Pg=`#define DISTANCE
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
}`,Ig=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Lg=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Ug=`uniform float scale;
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
}`,Dg=`uniform vec3 diffuse;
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
}`,Ng=`#include <common>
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
}`,Fg=`uniform vec3 diffuse;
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
}`,Og=`#define LAMBERT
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
}`,Bg=`#define LAMBERT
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
}`,zg=`#define MATCAP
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
}`,Hg=`#define MATCAP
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
}`,kg=`#define NORMAL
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
}`,Vg=`#define NORMAL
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
}`,Gg=`#define PHONG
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
}`,Wg=`#define PHONG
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
}`,Xg=`#define STANDARD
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
}`,qg=`#define STANDARD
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
}`,Yg=`#define TOON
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
}`,Zg=`#define TOON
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
}`,$g=`uniform float size;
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
}`,Jg=`uniform vec3 diffuse;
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
}`,Kg=`#include <common>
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
}`,Qg=`uniform vec3 color;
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
}`,jg=`uniform float rotation;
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
}`,ex=`uniform vec3 diffuse;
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
}`,_t={alphahash_fragment:bm,alphahash_pars_fragment:Sm,alphamap_fragment:Em,alphamap_pars_fragment:wm,alphatest_fragment:Tm,alphatest_pars_fragment:Am,aomap_fragment:Rm,aomap_pars_fragment:Cm,batching_pars_vertex:Pm,batching_vertex:Im,begin_vertex:Lm,beginnormal_vertex:Um,bsdfs:Dm,iridescence_fragment:Nm,bumpmap_pars_fragment:Fm,clipping_planes_fragment:Om,clipping_planes_pars_fragment:Bm,clipping_planes_pars_vertex:zm,clipping_planes_vertex:Hm,color_fragment:km,color_pars_fragment:Vm,color_pars_vertex:Gm,color_vertex:Wm,common:Xm,cube_uv_reflection_fragment:qm,defaultnormal_vertex:Ym,displacementmap_pars_vertex:Zm,displacementmap_vertex:$m,emissivemap_fragment:Jm,emissivemap_pars_fragment:Km,colorspace_fragment:Qm,colorspace_pars_fragment:jm,envmap_fragment:e0,envmap_common_pars_fragment:t0,envmap_pars_fragment:n0,envmap_pars_vertex:i0,envmap_physical_pars_fragment:m0,envmap_vertex:s0,fog_vertex:r0,fog_pars_vertex:o0,fog_fragment:a0,fog_pars_fragment:l0,gradientmap_pars_fragment:c0,lightmap_fragment:h0,lightmap_pars_fragment:u0,lights_lambert_fragment:f0,lights_lambert_pars_fragment:d0,lights_pars_begin:p0,lights_toon_fragment:g0,lights_toon_pars_fragment:x0,lights_phong_fragment:v0,lights_phong_pars_fragment:_0,lights_physical_fragment:y0,lights_physical_pars_fragment:M0,lights_fragment_begin:b0,lights_fragment_maps:S0,lights_fragment_end:E0,logdepthbuf_fragment:w0,logdepthbuf_pars_fragment:T0,logdepthbuf_pars_vertex:A0,logdepthbuf_vertex:R0,map_fragment:C0,map_pars_fragment:P0,map_particle_fragment:I0,map_particle_pars_fragment:L0,metalnessmap_fragment:U0,metalnessmap_pars_fragment:D0,morphcolor_vertex:N0,morphnormal_vertex:F0,morphtarget_pars_vertex:O0,morphtarget_vertex:B0,normal_fragment_begin:z0,normal_fragment_maps:H0,normal_pars_fragment:k0,normal_pars_vertex:V0,normal_vertex:G0,normalmap_pars_fragment:W0,clearcoat_normal_fragment_begin:X0,clearcoat_normal_fragment_maps:q0,clearcoat_pars_fragment:Y0,iridescence_pars_fragment:Z0,opaque_fragment:$0,packing:J0,premultiplied_alpha_fragment:K0,project_vertex:Q0,dithering_fragment:j0,dithering_pars_fragment:eg,roughnessmap_fragment:tg,roughnessmap_pars_fragment:ng,shadowmap_pars_fragment:ig,shadowmap_pars_vertex:sg,shadowmap_vertex:rg,shadowmask_pars_fragment:og,skinbase_vertex:ag,skinning_pars_vertex:lg,skinning_vertex:cg,skinnormal_vertex:hg,specularmap_fragment:ug,specularmap_pars_fragment:fg,tonemapping_fragment:dg,tonemapping_pars_fragment:pg,transmission_fragment:mg,transmission_pars_fragment:gg,uv_pars_fragment:xg,uv_pars_vertex:vg,uv_vertex:_g,worldpos_vertex:yg,background_vert:Mg,background_frag:bg,backgroundCube_vert:Sg,backgroundCube_frag:Eg,cube_vert:wg,cube_frag:Tg,depth_vert:Ag,depth_frag:Rg,distanceRGBA_vert:Cg,distanceRGBA_frag:Pg,equirect_vert:Ig,equirect_frag:Lg,linedashed_vert:Ug,linedashed_frag:Dg,meshbasic_vert:Ng,meshbasic_frag:Fg,meshlambert_vert:Og,meshlambert_frag:Bg,meshmatcap_vert:zg,meshmatcap_frag:Hg,meshnormal_vert:kg,meshnormal_frag:Vg,meshphong_vert:Gg,meshphong_frag:Wg,meshphysical_vert:Xg,meshphysical_frag:qg,meshtoon_vert:Yg,meshtoon_frag:Zg,points_vert:$g,points_frag:Jg,shadow_vert:Kg,shadow_frag:Qg,sprite_vert:jg,sprite_frag:ex},Le={common:{diffuse:{value:new at(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Tt},alphaMap:{value:null},alphaMapTransform:{value:new Tt},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Tt}},envmap:{envMap:{value:null},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Tt}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Tt}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Tt},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Tt},normalScale:{value:new Me(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Tt},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Tt}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Tt}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Tt}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new at(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new at(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Tt},alphaTest:{value:0},uvTransform:{value:new Tt}},sprite:{diffuse:{value:new at(16777215)},opacity:{value:1},center:{value:new Me(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Tt},alphaMap:{value:null},alphaMapTransform:{value:new Tt},alphaTest:{value:0}}},Ei={basic:{uniforms:Nn([Le.common,Le.specularmap,Le.envmap,Le.aomap,Le.lightmap,Le.fog]),vertexShader:_t.meshbasic_vert,fragmentShader:_t.meshbasic_frag},lambert:{uniforms:Nn([Le.common,Le.specularmap,Le.envmap,Le.aomap,Le.lightmap,Le.emissivemap,Le.bumpmap,Le.normalmap,Le.displacementmap,Le.fog,Le.lights,{emissive:{value:new at(0)}}]),vertexShader:_t.meshlambert_vert,fragmentShader:_t.meshlambert_frag},phong:{uniforms:Nn([Le.common,Le.specularmap,Le.envmap,Le.aomap,Le.lightmap,Le.emissivemap,Le.bumpmap,Le.normalmap,Le.displacementmap,Le.fog,Le.lights,{emissive:{value:new at(0)},specular:{value:new at(1118481)},shininess:{value:30}}]),vertexShader:_t.meshphong_vert,fragmentShader:_t.meshphong_frag},standard:{uniforms:Nn([Le.common,Le.envmap,Le.aomap,Le.lightmap,Le.emissivemap,Le.bumpmap,Le.normalmap,Le.displacementmap,Le.roughnessmap,Le.metalnessmap,Le.fog,Le.lights,{emissive:{value:new at(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:_t.meshphysical_vert,fragmentShader:_t.meshphysical_frag},toon:{uniforms:Nn([Le.common,Le.aomap,Le.lightmap,Le.emissivemap,Le.bumpmap,Le.normalmap,Le.displacementmap,Le.gradientmap,Le.fog,Le.lights,{emissive:{value:new at(0)}}]),vertexShader:_t.meshtoon_vert,fragmentShader:_t.meshtoon_frag},matcap:{uniforms:Nn([Le.common,Le.bumpmap,Le.normalmap,Le.displacementmap,Le.fog,{matcap:{value:null}}]),vertexShader:_t.meshmatcap_vert,fragmentShader:_t.meshmatcap_frag},points:{uniforms:Nn([Le.points,Le.fog]),vertexShader:_t.points_vert,fragmentShader:_t.points_frag},dashed:{uniforms:Nn([Le.common,Le.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:_t.linedashed_vert,fragmentShader:_t.linedashed_frag},depth:{uniforms:Nn([Le.common,Le.displacementmap]),vertexShader:_t.depth_vert,fragmentShader:_t.depth_frag},normal:{uniforms:Nn([Le.common,Le.bumpmap,Le.normalmap,Le.displacementmap,{opacity:{value:1}}]),vertexShader:_t.meshnormal_vert,fragmentShader:_t.meshnormal_frag},sprite:{uniforms:Nn([Le.sprite,Le.fog]),vertexShader:_t.sprite_vert,fragmentShader:_t.sprite_frag},background:{uniforms:{uvTransform:{value:new Tt},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:_t.background_vert,fragmentShader:_t.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1}},vertexShader:_t.backgroundCube_vert,fragmentShader:_t.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:_t.cube_vert,fragmentShader:_t.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:_t.equirect_vert,fragmentShader:_t.equirect_frag},distanceRGBA:{uniforms:Nn([Le.common,Le.displacementmap,{referencePosition:{value:new F},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:_t.distanceRGBA_vert,fragmentShader:_t.distanceRGBA_frag},shadow:{uniforms:Nn([Le.lights,Le.fog,{color:{value:new at(0)},opacity:{value:1}}]),vertexShader:_t.shadow_vert,fragmentShader:_t.shadow_frag}};Ei.physical={uniforms:Nn([Ei.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Tt},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Tt},clearcoatNormalScale:{value:new Me(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Tt},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Tt},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Tt},sheen:{value:0},sheenColor:{value:new at(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Tt},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Tt},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Tt},transmissionSamplerSize:{value:new Me},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Tt},attenuationDistance:{value:0},attenuationColor:{value:new at(0)},specularColor:{value:new at(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Tt},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Tt},anisotropyVector:{value:new Me},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Tt}}]),vertexShader:_t.meshphysical_vert,fragmentShader:_t.meshphysical_frag};var ta={r:0,b:0,g:0};function tx(i,e,t,n,s,r,a){let o=new at(0),l=r===!0?0:1,c,h,f=null,d=0,g=null;function v(x,m){let w=!1,b=m.isScene===!0?m.background:null;b&&b.isTexture&&(b=(m.backgroundBlurriness>0?t:e).get(b)),b===null?M(o,l):b&&b.isColor&&(M(b,1),w=!0);let D=i.xr.getEnvironmentBlendMode();D==="additive"?n.buffers.color.setClear(0,0,0,1,a):D==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,a),(i.autoClear||w)&&i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil),b&&(b.isCubeTexture||b.mapping===Va)?(h===void 0&&(h=new Ct(new It(1,1,1),new En({name:"BackgroundCubeMaterial",uniforms:xr(Ei.backgroundCube.uniforms),vertexShader:Ei.backgroundCube.vertexShader,fragmentShader:Ei.backgroundCube.fragmentShader,side:Rn,depthTest:!1,depthWrite:!1,fog:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(G,O,H){this.matrixWorld.copyPosition(H.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),s.update(h)),h.material.uniforms.envMap.value=b,h.material.uniforms.flipEnvMap.value=b.isCubeTexture&&b.isRenderTargetTexture===!1?-1:1,h.material.uniforms.backgroundBlurriness.value=m.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=m.backgroundIntensity,h.material.toneMapped=Wt.getTransfer(b.colorSpace)!==Zt,(f!==b||d!==b.version||g!==i.toneMapping)&&(h.material.needsUpdate=!0,f=b,d=b.version,g=i.toneMapping),h.layers.enableAll(),x.unshift(h,h.geometry,h.material,0,0,null)):b&&b.isTexture&&(c===void 0&&(c=new Ct(new xn(2,2),new En({name:"BackgroundMaterial",uniforms:xr(Ei.background.uniforms),vertexShader:Ei.background.vertexShader,fragmentShader:Ei.background.fragmentShader,side:ss,depthTest:!1,depthWrite:!1,fog:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),s.update(c)),c.material.uniforms.t2D.value=b,c.material.uniforms.backgroundIntensity.value=m.backgroundIntensity,c.material.toneMapped=Wt.getTransfer(b.colorSpace)!==Zt,b.matrixAutoUpdate===!0&&b.updateMatrix(),c.material.uniforms.uvTransform.value.copy(b.matrix),(f!==b||d!==b.version||g!==i.toneMapping)&&(c.material.needsUpdate=!0,f=b,d=b.version,g=i.toneMapping),c.layers.enableAll(),x.unshift(c,c.geometry,c.material,0,0,null))}function M(x,m){x.getRGB(ta,Xf(i)),n.buffers.color.setClear(ta.r,ta.g,ta.b,m,a)}return{getClearColor:function(){return o},setClearColor:function(x,m=1){o.set(x),l=m,M(o,l)},getClearAlpha:function(){return l},setClearAlpha:function(x){l=x,M(o,l)},render:v}}function nx(i,e,t,n){let s=i.getParameter(i.MAX_VERTEX_ATTRIBS),r=n.isWebGL2?null:e.get("OES_vertex_array_object"),a=n.isWebGL2||r!==null,o={},l=x(null),c=l,h=!1;function f(X,K,se,de,re){let j=!1;if(a){let ve=M(de,se,K);c!==ve&&(c=ve,g(c.object)),j=m(X,de,se,re),j&&w(X,de,se,re)}else{let ve=K.wireframe===!0;(c.geometry!==de.id||c.program!==se.id||c.wireframe!==ve)&&(c.geometry=de.id,c.program=se.id,c.wireframe=ve,j=!0)}re!==null&&t.update(re,i.ELEMENT_ARRAY_BUFFER),(j||h)&&(h=!1,J(X,K,se,de),re!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,t.get(re).buffer))}function d(){return n.isWebGL2?i.createVertexArray():r.createVertexArrayOES()}function g(X){return n.isWebGL2?i.bindVertexArray(X):r.bindVertexArrayOES(X)}function v(X){return n.isWebGL2?i.deleteVertexArray(X):r.deleteVertexArrayOES(X)}function M(X,K,se){let de=se.wireframe===!0,re=o[X.id];re===void 0&&(re={},o[X.id]=re);let j=re[K.id];j===void 0&&(j={},re[K.id]=j);let ve=j[de];return ve===void 0&&(ve=x(d()),j[de]=ve),ve}function x(X){let K=[],se=[],de=[];for(let re=0;re<s;re++)K[re]=0,se[re]=0,de[re]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:K,enabledAttributes:se,attributeDivisors:de,object:X,attributes:{},index:null}}function m(X,K,se,de){let re=c.attributes,j=K.attributes,ve=0,he=se.getAttributes();for(let Ee in he)if(he[Ee].location>=0){let ge=re[Ee],Ne=j[Ee];if(Ne===void 0&&(Ee==="instanceMatrix"&&X.instanceMatrix&&(Ne=X.instanceMatrix),Ee==="instanceColor"&&X.instanceColor&&(Ne=X.instanceColor)),ge===void 0||ge.attribute!==Ne||Ne&&ge.data!==Ne.data)return!0;ve++}return c.attributesNum!==ve||c.index!==de}function w(X,K,se,de){let re={},j=K.attributes,ve=0,he=se.getAttributes();for(let Ee in he)if(he[Ee].location>=0){let ge=j[Ee];ge===void 0&&(Ee==="instanceMatrix"&&X.instanceMatrix&&(ge=X.instanceMatrix),Ee==="instanceColor"&&X.instanceColor&&(ge=X.instanceColor));let Ne={};Ne.attribute=ge,ge&&ge.data&&(Ne.data=ge.data),re[Ee]=Ne,ve++}c.attributes=re,c.attributesNum=ve,c.index=de}function b(){let X=c.newAttributes;for(let K=0,se=X.length;K<se;K++)X[K]=0}function D(X){G(X,0)}function G(X,K){let se=c.newAttributes,de=c.enabledAttributes,re=c.attributeDivisors;se[X]=1,de[X]===0&&(i.enableVertexAttribArray(X),de[X]=1),re[X]!==K&&((n.isWebGL2?i:e.get("ANGLE_instanced_arrays"))[n.isWebGL2?"vertexAttribDivisor":"vertexAttribDivisorANGLE"](X,K),re[X]=K)}function O(){let X=c.newAttributes,K=c.enabledAttributes;for(let se=0,de=K.length;se<de;se++)K[se]!==X[se]&&(i.disableVertexAttribArray(se),K[se]=0)}function H(X,K,se,de,re,j,ve){ve===!0?i.vertexAttribIPointer(X,K,se,re,j):i.vertexAttribPointer(X,K,se,de,re,j)}function J(X,K,se,de){if(n.isWebGL2===!1&&(X.isInstancedMesh||de.isInstancedBufferGeometry)&&e.get("ANGLE_instanced_arrays")===null)return;b();let re=de.attributes,j=se.getAttributes(),ve=K.defaultAttributeValues;for(let he in j){let Ee=j[he];if(Ee.location>=0){let ee=re[he];if(ee===void 0&&(he==="instanceMatrix"&&X.instanceMatrix&&(ee=X.instanceMatrix),he==="instanceColor"&&X.instanceColor&&(ee=X.instanceColor)),ee!==void 0){let ge=ee.normalized,Ne=ee.itemSize,Be=t.get(ee);if(Be===void 0)continue;let ke=Be.buffer,$e=Be.type,ut=Be.bytesPerElement,Je=n.isWebGL2===!0&&($e===i.INT||$e===i.UNSIGNED_INT||ee.gpuType===Df);if(ee.isInterleavedBufferAttribute){let nt=ee.data,k=nt.stride,Ce=ee.offset;if(nt.isInstancedInterleavedBuffer){for(let oe=0;oe<Ee.locationSize;oe++)G(Ee.location+oe,nt.meshPerAttribute);X.isInstancedMesh!==!0&&de._maxInstanceCount===void 0&&(de._maxInstanceCount=nt.meshPerAttribute*nt.count)}else for(let oe=0;oe<Ee.locationSize;oe++)D(Ee.location+oe);i.bindBuffer(i.ARRAY_BUFFER,ke);for(let oe=0;oe<Ee.locationSize;oe++)H(Ee.location+oe,Ne/Ee.locationSize,$e,ge,k*ut,(Ce+Ne/Ee.locationSize*oe)*ut,Je)}else{if(ee.isInstancedBufferAttribute){for(let nt=0;nt<Ee.locationSize;nt++)G(Ee.location+nt,ee.meshPerAttribute);X.isInstancedMesh!==!0&&de._maxInstanceCount===void 0&&(de._maxInstanceCount=ee.meshPerAttribute*ee.count)}else for(let nt=0;nt<Ee.locationSize;nt++)D(Ee.location+nt);i.bindBuffer(i.ARRAY_BUFFER,ke);for(let nt=0;nt<Ee.locationSize;nt++)H(Ee.location+nt,Ne/Ee.locationSize,$e,ge,Ne*ut,Ne/Ee.locationSize*nt*ut,Je)}}else if(ve!==void 0){let ge=ve[he];if(ge!==void 0)switch(ge.length){case 2:i.vertexAttrib2fv(Ee.location,ge);break;case 3:i.vertexAttrib3fv(Ee.location,ge);break;case 4:i.vertexAttrib4fv(Ee.location,ge);break;default:i.vertexAttrib1fv(Ee.location,ge)}}}}O()}function R(){le();for(let X in o){let K=o[X];for(let se in K){let de=K[se];for(let re in de)v(de[re].object),delete de[re];delete K[se]}delete o[X]}}function N(X){if(o[X.id]===void 0)return;let K=o[X.id];for(let se in K){let de=K[se];for(let re in de)v(de[re].object),delete de[re];delete K[se]}delete o[X.id]}function Y(X){for(let K in o){let se=o[K];if(se[X.id]===void 0)continue;let de=se[X.id];for(let re in de)v(de[re].object),delete de[re];delete se[X.id]}}function le(){be(),h=!0,c!==l&&(c=l,g(c.object))}function be(){l.geometry=null,l.program=null,l.wireframe=!1}return{setup:f,reset:le,resetDefaultState:be,dispose:R,releaseStatesOfGeometry:N,releaseStatesOfProgram:Y,initAttributes:b,enableAttribute:D,disableUnusedAttributes:O}}function ix(i,e,t,n){let s=n.isWebGL2,r;function a(h){r=h}function o(h,f){i.drawArrays(r,h,f),t.update(f,r,1)}function l(h,f,d){if(d===0)return;let g,v;if(s)g=i,v="drawArraysInstanced";else if(g=e.get("ANGLE_instanced_arrays"),v="drawArraysInstancedANGLE",g===null){console.error("THREE.WebGLBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}g[v](r,h,f,d),t.update(f,r,d)}function c(h,f,d){if(d===0)return;let g=e.get("WEBGL_multi_draw");if(g===null)for(let v=0;v<d;v++)this.render(h[v],f[v]);else{g.multiDrawArraysWEBGL(r,h,0,f,0,d);let v=0;for(let M=0;M<d;M++)v+=f[M];t.update(v,r,1)}}this.setMode=a,this.render=o,this.renderInstances=l,this.renderMultiDraw=c}function sx(i,e,t){let n;function s(){if(n!==void 0)return n;if(e.has("EXT_texture_filter_anisotropic")===!0){let H=e.get("EXT_texture_filter_anisotropic");n=i.getParameter(H.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else n=0;return n}function r(H){if(H==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";H="mediump"}return H==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let a=typeof WebGL2RenderingContext<"u"&&i.constructor.name==="WebGL2RenderingContext",o=t.precision!==void 0?t.precision:"highp",l=r(o);l!==o&&(console.warn("THREE.WebGLRenderer:",o,"not supported, using",l,"instead."),o=l);let c=a||e.has("WEBGL_draw_buffers"),h=t.logarithmicDepthBuffer===!0,f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),d=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_TEXTURE_SIZE),v=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),M=i.getParameter(i.MAX_VERTEX_ATTRIBS),x=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),m=i.getParameter(i.MAX_VARYING_VECTORS),w=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),b=d>0,D=a||e.has("OES_texture_float"),G=b&&D,O=a?i.getParameter(i.MAX_SAMPLES):0;return{isWebGL2:a,drawBuffers:c,getMaxAnisotropy:s,getMaxPrecision:r,precision:o,logarithmicDepthBuffer:h,maxTextures:f,maxVertexTextures:d,maxTextureSize:g,maxCubemapSize:v,maxAttributes:M,maxVertexUniforms:x,maxVaryings:m,maxFragmentUniforms:w,vertexTextures:b,floatFragmentTextures:D,floatVertexTextures:G,maxSamples:O}}function rx(i){let e=this,t=null,n=0,s=!1,r=!1,a=new Ni,o=new Tt,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(f,d){let g=f.length!==0||d||n!==0||s;return s=d,n=f.length,g},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,d){t=h(f,d,0)},this.setState=function(f,d,g){let v=f.clippingPlanes,M=f.clipIntersection,x=f.clipShadows,m=i.get(f);if(!s||v===null||v.length===0||r&&!x)r?h(null):c();else{let w=r?0:n,b=w*4,D=m.clippingState||null;l.value=D,D=h(v,d,b,g);for(let G=0;G!==b;++G)D[G]=t[G];m.clippingState=D,this.numIntersection=M?this.numPlanes:0,this.numPlanes+=w}};function c(){l.value!==t&&(l.value=t,l.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function h(f,d,g,v){let M=f!==null?f.length:0,x=null;if(M!==0){if(x=l.value,v!==!0||x===null){let m=g+M*4,w=d.matrixWorldInverse;o.getNormalMatrix(w),(x===null||x.length<m)&&(x=new Float32Array(m));for(let b=0,D=g;b!==M;++b,D+=4)a.copy(f[b]).applyMatrix4(w,o),a.normal.toArray(x,D),x[D+3]=a.constant}l.value=x,l.needsUpdate=!0}return e.numPlanes=M,e.numIntersection=0,x}}function ox(i){let e=new WeakMap;function t(a,o){return o===ic?a.mapping=pr:o===sc&&(a.mapping=mr),a}function n(a){if(a&&a.isTexture){let o=a.mapping;if(o===ic||o===sc)if(e.has(a)){let l=e.get(a).texture;return t(l,a.mapping)}else{let l=a.image;if(l&&l.height>0){let c=new uc(l.height/2);return c.fromEquirectangularTexture(i,a),e.set(a,c),a.addEventListener("dispose",s),t(c.texture,a.mapping)}else return null}}return a}function s(a){let o=a.target;o.removeEventListener("dispose",s);let l=e.get(o);l!==void 0&&(e.delete(o),l.dispose())}function r(){e=new WeakMap}return{get:n,dispose:r}}var wa=class extends Sa{constructor(e=-1,t=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-e,a=n+e,o=s+t,l=s-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,a=r+c*this.view.width,o-=h*this.view.offsetY,l=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,l,this.near,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},ar=4,Ku=[.125,.215,.35,.446,.526,.582],bs=20,Xl=new wa,Qu=new at,ql=null,Yl=0,Zl=0,ys=(1+Math.sqrt(5))/2,ir=1/ys,ju=[new F(1,1,1),new F(-1,1,1),new F(1,1,-1),new F(-1,1,-1),new F(0,ys,ir),new F(0,ys,-ir),new F(ir,0,ys),new F(-ir,0,ys),new F(ys,ir,0),new F(-ys,ir,0)],vr=class{constructor(e){this._renderer=e,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(e,t=0,n=.1,s=100){ql=this._renderer.getRenderTarget(),Yl=this._renderer.getActiveCubeFace(),Zl=this._renderer.getActiveMipmapLevel(),this._setSize(256);let r=this._allocateTargets();return r.depthBuffer=!0,this._sceneToCubeUV(e,n,s,r),t>0&&this._blur(r,0,0,t),this._applyPMREM(r),this._cleanup(r),r}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=nf(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=tf(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(e){this._lodMax=Math.floor(Math.log2(e)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let e=0;e<this._lodPlanes.length;e++)this._lodPlanes[e].dispose()}_cleanup(e){this._renderer.setRenderTarget(ql,Yl,Zl),e.scissorTest=!1,na(e,0,0,e.width,e.height)}_fromTexture(e,t){e.mapping===pr||e.mapping===mr?this._setSize(e.image.length===0?16:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4),ql=this._renderer.getRenderTarget(),Yl=this._renderer.getActiveCubeFace(),Zl=this._renderer.getActiveMipmapLevel();let n=t||this._allocateTargets();return this._textureToCubeUV(e,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let e=3*Math.max(this._cubeSize,112),t=4*this._cubeSize,n={magFilter:ti,minFilter:ti,generateMipmaps:!1,type:eo,format:pi,colorSpace:Bi,depthBuffer:!1},s=ef(e,t,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==e||this._pingPongRenderTarget.height!==t){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=ef(e,t,n);let{_lodMax:r}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=ax(r)),this._blurMaterial=lx(r,e,t)}return s}_compileMaterial(e){let t=new Ct(this._lodPlanes[0],e);this._renderer.compile(t,Xl)}_sceneToCubeUV(e,t,n,s){let o=new An(90,1,t,n),l=[1,-1,1,1,1,1],c=[1,1,1,-1,-1,-1],h=this._renderer,f=h.autoClear,d=h.toneMapping;h.getClearColor(Qu),h.toneMapping=ts,h.autoClear=!1;let g=new Ts({name:"PMREM.Background",side:Rn,depthWrite:!1,depthTest:!1}),v=new Ct(new It,g),M=!1,x=e.background;x?x.isColor&&(g.color.copy(x),e.background=null,M=!0):(g.color.copy(Qu),M=!0);for(let m=0;m<6;m++){let w=m%3;w===0?(o.up.set(0,l[m],0),o.lookAt(c[m],0,0)):w===1?(o.up.set(0,0,l[m]),o.lookAt(0,c[m],0)):(o.up.set(0,l[m],0),o.lookAt(0,0,c[m]));let b=this._cubeSize;na(s,w*b,m>2?b:0,b,b),h.setRenderTarget(s),M&&h.render(v,o),h.render(e,o)}v.geometry.dispose(),v.material.dispose(),h.toneMapping=d,h.autoClear=f,e.background=x}_textureToCubeUV(e,t){let n=this._renderer,s=e.mapping===pr||e.mapping===mr;s?(this._cubemapMaterial===null&&(this._cubemapMaterial=nf()),this._cubemapMaterial.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=tf());let r=s?this._cubemapMaterial:this._equirectMaterial,a=new Ct(this._lodPlanes[0],r),o=r.uniforms;o.envMap.value=e;let l=this._cubeSize;na(t,0,0,3*l,2*l),n.setRenderTarget(t),n.render(a,Xl)}_applyPMREM(e){let t=this._renderer,n=t.autoClear;t.autoClear=!1;for(let s=1;s<this._lodPlanes.length;s++){let r=Math.sqrt(this._sigmas[s]*this._sigmas[s]-this._sigmas[s-1]*this._sigmas[s-1]),a=ju[(s-1)%ju.length];this._blur(e,s-1,s,r,a)}t.autoClear=n}_blur(e,t,n,s,r){let a=this._pingPongRenderTarget;this._halfBlur(e,a,t,n,s,"latitudinal",r),this._halfBlur(a,e,n,n,s,"longitudinal",r)}_halfBlur(e,t,n,s,r,a,o){let l=this._renderer,c=this._blurMaterial;a!=="latitudinal"&&a!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let h=3,f=new Ct(this._lodPlanes[s],c),d=c.uniforms,g=this._sizeLods[n]-1,v=isFinite(r)?Math.PI/(2*g):2*Math.PI/(2*bs-1),M=r/v,x=isFinite(r)?1+Math.floor(h*M):bs;x>bs&&console.warn(`sigmaRadians, ${r}, is too large and will clip, as it requested ${x} samples when the maximum is set to ${bs}`);let m=[],w=0;for(let H=0;H<bs;++H){let J=H/M,R=Math.exp(-J*J/2);m.push(R),H===0?w+=R:H<x&&(w+=2*R)}for(let H=0;H<m.length;H++)m[H]=m[H]/w;d.envMap.value=e.texture,d.samples.value=x,d.weights.value=m,d.latitudinal.value=a==="latitudinal",o&&(d.poleAxis.value=o);let{_lodMax:b}=this;d.dTheta.value=v,d.mipInt.value=b-n;let D=this._sizeLods[s],G=3*D*(s>b-ar?s-b+ar:0),O=4*(this._cubeSize-D);na(t,G,O,3*D,2*D),l.setRenderTarget(t),l.render(f,Xl)}};function ax(i){let e=[],t=[],n=[],s=i,r=i-ar+1+Ku.length;for(let a=0;a<r;a++){let o=Math.pow(2,s);t.push(o);let l=1/o;a>i-ar?l=Ku[a-i+ar-1]:a===0&&(l=0),n.push(l);let c=1/(o-2),h=-c,f=1+c,d=[h,h,f,h,f,f,h,h,f,f,h,f],g=6,v=6,M=3,x=2,m=1,w=new Float32Array(M*v*g),b=new Float32Array(x*v*g),D=new Float32Array(m*v*g);for(let O=0;O<g;O++){let H=O%3*2/3-1,J=O>2?0:-1,R=[H,J,0,H+2/3,J,0,H+2/3,J+1,0,H,J,0,H+2/3,J+1,0,H,J+1,0];w.set(R,M*v*O),b.set(d,x*v*O);let N=[O,O,O,O,O,O];D.set(N,m*v*O)}let G=new Xt;G.setAttribute("position",new tn(w,M)),G.setAttribute("uv",new tn(b,x)),G.setAttribute("faceIndex",new tn(D,m)),e.push(G),s>ar&&s--}return{lodPlanes:e,sizeLods:t,sigmas:n}}function ef(i,e,t){let n=new zi(i,e,t);return n.texture.mapping=Va,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function na(i,e,t,n,s){i.viewport.set(e,t,n,s),i.scissor.set(e,t,n,s)}function lx(i,e,t){let n=new Float32Array(bs),s=new F(0,1,0);return new En({name:"SphericalGaussianBlur",defines:{n:bs,CUBEUV_TEXEL_WIDTH:1/e,CUBEUV_TEXEL_HEIGHT:1/t,CUBEUV_MAX_MIP:`${i}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:s}},vertexShader:th(),fragmentShader:`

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
		`,blending:es,depthTest:!1,depthWrite:!1})}function tf(){return new En({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:th(),fragmentShader:`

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
		`,blending:es,depthTest:!1,depthWrite:!1})}function nf(){return new En({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:th(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:es,depthTest:!1,depthWrite:!1})}function th(){return`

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
	`}function cx(i){let e=new WeakMap,t=null;function n(o){if(o&&o.isTexture){let l=o.mapping,c=l===ic||l===sc,h=l===pr||l===mr;if(c||h)if(o.isRenderTargetTexture&&o.needsPMREMUpdate===!0){o.needsPMREMUpdate=!1;let f=e.get(o);return t===null&&(t=new vr(i)),f=c?t.fromEquirectangular(o,f):t.fromCubemap(o,f),e.set(o,f),f.texture}else{if(e.has(o))return e.get(o).texture;{let f=o.image;if(c&&f&&f.height>0||h&&f&&s(f)){t===null&&(t=new vr(i));let d=c?t.fromEquirectangular(o):t.fromCubemap(o);return e.set(o,d),o.addEventListener("dispose",r),d.texture}else return null}}}return o}function s(o){let l=0,c=6;for(let h=0;h<c;h++)o[h]!==void 0&&l++;return l===c}function r(o){let l=o.target;l.removeEventListener("dispose",r);let c=e.get(l);c!==void 0&&(e.delete(l),c.dispose())}function a(){e=new WeakMap,t!==null&&(t.dispose(),t=null)}return{get:n,dispose:a}}function hx(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let s;switch(n){case"WEBGL_depth_texture":s=i.getExtension("WEBGL_depth_texture")||i.getExtension("MOZ_WEBGL_depth_texture")||i.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":s=i.getExtension("EXT_texture_filter_anisotropic")||i.getExtension("MOZ_EXT_texture_filter_anisotropic")||i.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":s=i.getExtension("WEBGL_compressed_texture_s3tc")||i.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":s=i.getExtension("WEBGL_compressed_texture_pvrtc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:s=i.getExtension(n)}return e[n]=s,s}return{has:function(n){return t(n)!==null},init:function(n){n.isWebGL2?(t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance")):(t("WEBGL_depth_texture"),t("OES_texture_float"),t("OES_texture_half_float"),t("OES_texture_half_float_linear"),t("OES_standard_derivatives"),t("OES_element_index_uint"),t("OES_vertex_array_object"),t("ANGLE_instanced_arrays")),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture")},get:function(n){let s=t(n);return s===null&&console.warn("THREE.WebGLRenderer: "+n+" extension not supported."),s}}}function ux(i,e,t,n){let s={},r=new WeakMap;function a(f){let d=f.target;d.index!==null&&e.remove(d.index);for(let v in d.attributes)e.remove(d.attributes[v]);for(let v in d.morphAttributes){let M=d.morphAttributes[v];for(let x=0,m=M.length;x<m;x++)e.remove(M[x])}d.removeEventListener("dispose",a),delete s[d.id];let g=r.get(d);g&&(e.remove(g),r.delete(d)),n.releaseStatesOfGeometry(d),d.isInstancedBufferGeometry===!0&&delete d._maxInstanceCount,t.memory.geometries--}function o(f,d){return s[d.id]===!0||(d.addEventListener("dispose",a),s[d.id]=!0,t.memory.geometries++),d}function l(f){let d=f.attributes;for(let v in d)e.update(d[v],i.ARRAY_BUFFER);let g=f.morphAttributes;for(let v in g){let M=g[v];for(let x=0,m=M.length;x<m;x++)e.update(M[x],i.ARRAY_BUFFER)}}function c(f){let d=[],g=f.index,v=f.attributes.position,M=0;if(g!==null){let w=g.array;M=g.version;for(let b=0,D=w.length;b<D;b+=3){let G=w[b+0],O=w[b+1],H=w[b+2];d.push(G,O,O,H,H,G)}}else if(v!==void 0){let w=v.array;M=v.version;for(let b=0,D=w.length/3-1;b<D;b+=3){let G=b+0,O=b+1,H=b+2;d.push(G,O,O,H,H,G)}}else return;let x=new(Gf(d)?ba:Ma)(d,1);x.version=M;let m=r.get(f);m&&e.remove(m),r.set(f,x)}function h(f){let d=r.get(f);if(d){let g=f.index;g!==null&&d.version<g.version&&c(f)}else c(f);return r.get(f)}return{get:o,update:l,getWireframeAttribute:h}}function fx(i,e,t,n){let s=n.isWebGL2,r;function a(g){r=g}let o,l;function c(g){o=g.type,l=g.bytesPerElement}function h(g,v){i.drawElements(r,v,o,g*l),t.update(v,r,1)}function f(g,v,M){if(M===0)return;let x,m;if(s)x=i,m="drawElementsInstanced";else if(x=e.get("ANGLE_instanced_arrays"),m="drawElementsInstancedANGLE",x===null){console.error("THREE.WebGLIndexedBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}x[m](r,v,o,g*l,M),t.update(v,r,M)}function d(g,v,M){if(M===0)return;let x=e.get("WEBGL_multi_draw");if(x===null)for(let m=0;m<M;m++)this.render(g[m]/l,v[m]);else{x.multiDrawElementsWEBGL(r,v,0,o,g,0,M);let m=0;for(let w=0;w<M;w++)m+=v[w];t.update(m,r,1)}}this.setMode=a,this.setIndex=c,this.render=h,this.renderInstances=f,this.renderMultiDraw=d}function dx(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(t.calls++,a){case i.TRIANGLES:t.triangles+=o*(r/3);break;case i.LINES:t.lines+=o*(r/2);break;case i.LINE_STRIP:t.lines+=o*(r-1);break;case i.LINE_LOOP:t.lines+=o*r;break;case i.POINTS:t.points+=o*r;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",a);break}}function s(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:s,update:n}}function px(i,e){return i[0]-e[0]}function mx(i,e){return Math.abs(e[1])-Math.abs(i[1])}function gx(i,e,t){let n={},s=new Float32Array(8),r=new WeakMap,a=new Kt,o=[];for(let c=0;c<8;c++)o[c]=[c,0];function l(c,h,f){let d=c.morphTargetInfluences;if(e.isWebGL2===!0){let g=h.morphAttributes.position||h.morphAttributes.normal||h.morphAttributes.color,v=g!==void 0?g.length:0,M=r.get(h);if(M===void 0||M.count!==v){let X=function(){le.dispose(),r.delete(h),h.removeEventListener("dispose",X)};M!==void 0&&M.texture.dispose();let w=h.morphAttributes.position!==void 0,b=h.morphAttributes.normal!==void 0,D=h.morphAttributes.color!==void 0,G=h.morphAttributes.position||[],O=h.morphAttributes.normal||[],H=h.morphAttributes.color||[],J=0;w===!0&&(J=1),b===!0&&(J=2),D===!0&&(J=3);let R=h.attributes.position.count*J,N=1;R>e.maxTextureSize&&(N=Math.ceil(R/e.maxTextureSize),R=e.maxTextureSize);let Y=new Float32Array(R*N*4*v),le=new ya(Y,R,N,v);le.type=ji,le.needsUpdate=!0;let be=J*4;for(let K=0;K<v;K++){let se=G[K],de=O[K],re=H[K],j=R*N*4*K;for(let ve=0;ve<se.count;ve++){let he=ve*be;w===!0&&(a.fromBufferAttribute(se,ve),Y[j+he+0]=a.x,Y[j+he+1]=a.y,Y[j+he+2]=a.z,Y[j+he+3]=0),b===!0&&(a.fromBufferAttribute(de,ve),Y[j+he+4]=a.x,Y[j+he+5]=a.y,Y[j+he+6]=a.z,Y[j+he+7]=0),D===!0&&(a.fromBufferAttribute(re,ve),Y[j+he+8]=a.x,Y[j+he+9]=a.y,Y[j+he+10]=a.z,Y[j+he+11]=re.itemSize===4?a.w:1)}}M={count:v,texture:le,size:new Me(R,N)},r.set(h,M),h.addEventListener("dispose",X)}let x=0;for(let w=0;w<d.length;w++)x+=d[w];let m=h.morphTargetsRelative?1:1-x;f.getUniforms().setValue(i,"morphTargetBaseInfluence",m),f.getUniforms().setValue(i,"morphTargetInfluences",d),f.getUniforms().setValue(i,"morphTargetsTexture",M.texture,t),f.getUniforms().setValue(i,"morphTargetsTextureSize",M.size)}else{let g=d===void 0?0:d.length,v=n[h.id];if(v===void 0||v.length!==g){v=[];for(let b=0;b<g;b++)v[b]=[b,0];n[h.id]=v}for(let b=0;b<g;b++){let D=v[b];D[0]=b,D[1]=d[b]}v.sort(mx);for(let b=0;b<8;b++)b<g&&v[b][1]?(o[b][0]=v[b][0],o[b][1]=v[b][1]):(o[b][0]=Number.MAX_SAFE_INTEGER,o[b][1]=0);o.sort(px);let M=h.morphAttributes.position,x=h.morphAttributes.normal,m=0;for(let b=0;b<8;b++){let D=o[b],G=D[0],O=D[1];G!==Number.MAX_SAFE_INTEGER&&O?(M&&h.getAttribute("morphTarget"+b)!==M[G]&&h.setAttribute("morphTarget"+b,M[G]),x&&h.getAttribute("morphNormal"+b)!==x[G]&&h.setAttribute("morphNormal"+b,x[G]),s[b]=O,m+=O):(M&&h.hasAttribute("morphTarget"+b)===!0&&h.deleteAttribute("morphTarget"+b),x&&h.hasAttribute("morphNormal"+b)===!0&&h.deleteAttribute("morphNormal"+b),s[b]=0)}let w=h.morphTargetsRelative?1:1-m;f.getUniforms().setValue(i,"morphTargetBaseInfluence",w),f.getUniforms().setValue(i,"morphTargetInfluences",s)}}return{update:l}}function xx(i,e,t,n){let s=new WeakMap;function r(l){let c=n.render.frame,h=l.geometry,f=e.get(l,h);if(s.get(f)!==c&&(e.update(f),s.set(f,c)),l.isInstancedMesh&&(l.hasEventListener("dispose",o)===!1&&l.addEventListener("dispose",o),s.get(l)!==c&&(t.update(l.instanceMatrix,i.ARRAY_BUFFER),l.instanceColor!==null&&t.update(l.instanceColor,i.ARRAY_BUFFER),s.set(l,c))),l.isSkinnedMesh){let d=l.skeleton;s.get(d)!==c&&(d.update(),s.set(d,c))}return f}function a(){s=new WeakMap}function o(l){let c=l.target;c.removeEventListener("dispose",o),t.remove(c.instanceMatrix),c.instanceColor!==null&&t.remove(c.instanceColor)}return{update:r,dispose:a}}var Ta=class extends Zn{constructor(e,t,n,s,r,a,o,l,c,h){if(h=h!==void 0?h:Es,h!==Es&&h!==gr)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");n===void 0&&h===Es&&(n=Qi),n===void 0&&h===gr&&(n=Ss),super(null,s,r,a,o,l,h,n,c),this.isDepthTexture=!0,this.image={width:e,height:t},this.magFilter=o!==void 0?o:Fn,this.minFilter=l!==void 0?l:Fn,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return this.compareFunction!==null&&(t.compareFunction=this.compareFunction),t}},Yf=new Zn,Zf=new Ta(1,1);Zf.compareFunction=Vf;var $f=new ya,Jf=new cc,Kf=new Ea,sf=[],rf=[],of=new Float32Array(16),af=new Float32Array(9),lf=new Float32Array(4);function Sr(i,e,t){let n=i[0];if(n<=0||n>0)return i;let s=e*t,r=sf[s];if(r===void 0&&(r=new Float32Array(s),sf[s]=r),e!==0){n.toArray(r,0);for(let a=1,o=0;a!==e;++a)o+=t,i[a].toArray(r,o)}return r}function dn(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function pn(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function Wa(i,e){let t=rf[e];t===void 0&&(t=new Int32Array(e),rf[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function vx(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function _x(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(dn(t,e))return;i.uniform2fv(this.addr,e),pn(t,e)}}function yx(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(dn(t,e))return;i.uniform3fv(this.addr,e),pn(t,e)}}function Mx(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(dn(t,e))return;i.uniform4fv(this.addr,e),pn(t,e)}}function bx(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(dn(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),pn(t,e)}else{if(dn(t,n))return;lf.set(n),i.uniformMatrix2fv(this.addr,!1,lf),pn(t,n)}}function Sx(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(dn(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),pn(t,e)}else{if(dn(t,n))return;af.set(n),i.uniformMatrix3fv(this.addr,!1,af),pn(t,n)}}function Ex(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(dn(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),pn(t,e)}else{if(dn(t,n))return;of.set(n),i.uniformMatrix4fv(this.addr,!1,of),pn(t,n)}}function wx(i,e){let t=this.cache;t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function Tx(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(dn(t,e))return;i.uniform2iv(this.addr,e),pn(t,e)}}function Ax(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(dn(t,e))return;i.uniform3iv(this.addr,e),pn(t,e)}}function Rx(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(dn(t,e))return;i.uniform4iv(this.addr,e),pn(t,e)}}function Cx(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function Px(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(dn(t,e))return;i.uniform2uiv(this.addr,e),pn(t,e)}}function Ix(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(dn(t,e))return;i.uniform3uiv(this.addr,e),pn(t,e)}}function Lx(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(dn(t,e))return;i.uniform4uiv(this.addr,e),pn(t,e)}}function Ux(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r=this.type===i.SAMPLER_2D_SHADOW?Zf:Yf;t.setTexture2D(e||r,s)}function Dx(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture3D(e||Jf,s)}function Nx(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTextureCube(e||Kf,s)}function Fx(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture2DArray(e||$f,s)}function Ox(i){switch(i){case 5126:return vx;case 35664:return _x;case 35665:return yx;case 35666:return Mx;case 35674:return bx;case 35675:return Sx;case 35676:return Ex;case 5124:case 35670:return wx;case 35667:case 35671:return Tx;case 35668:case 35672:return Ax;case 35669:case 35673:return Rx;case 5125:return Cx;case 36294:return Px;case 36295:return Ix;case 36296:return Lx;case 35678:case 36198:case 36298:case 36306:case 35682:return Ux;case 35679:case 36299:case 36307:return Dx;case 35680:case 36300:case 36308:case 36293:return Nx;case 36289:case 36303:case 36311:case 36292:return Fx}}function Bx(i,e){i.uniform1fv(this.addr,e)}function zx(i,e){let t=Sr(e,this.size,2);i.uniform2fv(this.addr,t)}function Hx(i,e){let t=Sr(e,this.size,3);i.uniform3fv(this.addr,t)}function kx(i,e){let t=Sr(e,this.size,4);i.uniform4fv(this.addr,t)}function Vx(i,e){let t=Sr(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function Gx(i,e){let t=Sr(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function Wx(i,e){let t=Sr(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function Xx(i,e){i.uniform1iv(this.addr,e)}function qx(i,e){i.uniform2iv(this.addr,e)}function Yx(i,e){i.uniform3iv(this.addr,e)}function Zx(i,e){i.uniform4iv(this.addr,e)}function $x(i,e){i.uniform1uiv(this.addr,e)}function Jx(i,e){i.uniform2uiv(this.addr,e)}function Kx(i,e){i.uniform3uiv(this.addr,e)}function Qx(i,e){i.uniform4uiv(this.addr,e)}function jx(i,e,t){let n=this.cache,s=e.length,r=Wa(t,s);dn(n,r)||(i.uniform1iv(this.addr,r),pn(n,r));for(let a=0;a!==s;++a)t.setTexture2D(e[a]||Yf,r[a])}function ev(i,e,t){let n=this.cache,s=e.length,r=Wa(t,s);dn(n,r)||(i.uniform1iv(this.addr,r),pn(n,r));for(let a=0;a!==s;++a)t.setTexture3D(e[a]||Jf,r[a])}function tv(i,e,t){let n=this.cache,s=e.length,r=Wa(t,s);dn(n,r)||(i.uniform1iv(this.addr,r),pn(n,r));for(let a=0;a!==s;++a)t.setTextureCube(e[a]||Kf,r[a])}function nv(i,e,t){let n=this.cache,s=e.length,r=Wa(t,s);dn(n,r)||(i.uniform1iv(this.addr,r),pn(n,r));for(let a=0;a!==s;++a)t.setTexture2DArray(e[a]||$f,r[a])}function iv(i){switch(i){case 5126:return Bx;case 35664:return zx;case 35665:return Hx;case 35666:return kx;case 35674:return Vx;case 35675:return Gx;case 35676:return Wx;case 5124:case 35670:return Xx;case 35667:case 35671:return qx;case 35668:case 35672:return Yx;case 35669:case 35673:return Zx;case 5125:return $x;case 36294:return Jx;case 36295:return Kx;case 36296:return Qx;case 35678:case 36198:case 36298:case 36306:case 35682:return jx;case 35679:case 36299:case 36307:return ev;case 35680:case 36300:case 36308:case 36293:return tv;case 36289:case 36303:case 36311:case 36292:return nv}}var fc=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=Ox(t.type)}},dc=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=iv(t.type)}},pc=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(e,t[o.id],n)}}},$l=/(\w+)(\])?(\[|\.)?/g;function cf(i,e){i.seq.push(e),i.map[e.id]=e}function sv(i,e,t){let n=i.name,s=n.length;for($l.lastIndex=0;;){let r=$l.exec(n),a=$l.lastIndex,o=r[1],l=r[2]==="]",c=r[3];if(l&&(o=o|0),c===void 0||c==="["&&a+2===s){cf(t,c===void 0?new fc(o,i,e):new dc(o,i,e));break}else{let f=t.map[o];f===void 0&&(f=new pc(o),cf(t,f)),t=f}}}var fr=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let s=0;s<n;++s){let r=e.getActiveUniform(t,s),a=e.getUniformLocation(t,r.name);sv(r,a,this)}}setValue(e,t,n,s){let r=this.map[t];r!==void 0&&r.setValue(e,n,s)}setOptional(e,t,n){let s=t[n];s!==void 0&&this.setValue(e,n,s)}static upload(e,t,n,s){for(let r=0,a=t.length;r!==a;++r){let o=t[r],l=n[o.id];l.needsUpdate!==!1&&o.setValue(e,l.value,s)}}static seqWithValue(e,t){let n=[];for(let s=0,r=e.length;s!==r;++s){let a=e[s];a.id in t&&n.push(a)}return n}};function hf(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var rv=37297,ov=0;function av(i,e){let t=i.split(`
`),n=[],s=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===e?">":" "} ${o}: ${t[a]}`)}return n.join(`
`)}function lv(i){let e=Wt.getPrimaries(Wt.workingColorSpace),t=Wt.getPrimaries(i),n;switch(e===t?n="":e===ma&&t===pa?n="LinearDisplayP3ToLinearSRGB":e===pa&&t===ma&&(n="LinearSRGBToLinearDisplayP3"),i){case Bi:case Ga:return[n,"LinearTransferOETF"];case on:case Qc:return[n,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space:",i),[n,"LinearTransferOETF"]}}function uf(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),s=i.getShaderInfoLog(e).trim();if(n&&s==="")return"";let r=/ERROR: 0:(\d+)/.exec(s);if(r){let a=parseInt(r[1]);return t.toUpperCase()+`

`+s+`

`+av(i.getShaderSource(e),a)}else return s}function cv(i,e){let t=lv(e);return`vec4 ${i}( vec4 value ) { return ${t[0]}( ${t[1]}( value ) ); }`}function hv(i,e){let t;switch(e){case vp:t="Linear";break;case _p:t="Reinhard";break;case yp:t="OptimizedCineon";break;case Zc:t="ACESFilmic";break;case bp:t="AgX";break;case Mp:t="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",e),t="Linear"}return"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}function uv(i){return[i.extensionDerivatives||i.envMapCubeUVHeight||i.bumpMap||i.normalMapTangentSpace||i.clearcoatNormalMap||i.flatShading||i.shaderID==="physical"?"#extension GL_OES_standard_derivatives : enable":"",(i.extensionFragDepth||i.logarithmicDepthBuffer)&&i.rendererExtensionFragDepth?"#extension GL_EXT_frag_depth : enable":"",i.extensionDrawBuffers&&i.rendererExtensionDrawBuffers?"#extension GL_EXT_draw_buffers : require":"",(i.extensionShaderTextureLOD||i.envMap||i.transmission)&&i.rendererExtensionShaderTextureLod?"#extension GL_EXT_shader_texture_lod : enable":""].filter(lr).join(`
`)}function fv(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":""].filter(lr).join(`
`)}function dv(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function pv(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(e,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),t[a]={type:r.type,location:i.getAttribLocation(e,a),locationSize:o}}return t}function lr(i){return i!==""}function ff(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows)}function df(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var mv=/^[ \t]*#include +<([\w\d./]+)>/gm;function mc(i){return i.replace(mv,xv)}var gv=new Map([["encodings_fragment","colorspace_fragment"],["encodings_pars_fragment","colorspace_pars_fragment"],["output_fragment","opaque_fragment"]]);function xv(i,e){let t=_t[e];if(t===void 0){let n=gv.get(e);if(n!==void 0)t=_t[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',e,n);else throw new Error("Can not resolve #include <"+e+">")}return mc(t)}var vv=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function pf(i){return i.replace(vv,_v)}function _v(i,e,t,n){let s="";for(let r=parseInt(e);r<parseInt(t);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function mf(i){let e="precision "+i.precision+` float;
precision `+i.precision+" int;";return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}function yv(i){let e="SHADOWMAP_TYPE_BASIC";return i.shadowMapType===Lf?e="SHADOWMAP_TYPE_PCF":i.shadowMapType===qc?e="SHADOWMAP_TYPE_PCF_SOFT":i.shadowMapType===Di&&(e="SHADOWMAP_TYPE_VSM"),e}function Mv(i){let e="ENVMAP_TYPE_CUBE";if(i.envMap)switch(i.envMapMode){case pr:case mr:e="ENVMAP_TYPE_CUBE";break;case Va:e="ENVMAP_TYPE_CUBE_UV";break}return e}function bv(i){let e="ENVMAP_MODE_REFLECTION";return i.envMap&&i.envMapMode===mr&&(e="ENVMAP_MODE_REFRACTION"),e}function Sv(i){let e="ENVMAP_BLENDING_NONE";if(i.envMap)switch(i.combine){case Yc:e="ENVMAP_BLENDING_MULTIPLY";break;case gp:e="ENVMAP_BLENDING_MIX";break;case xp:e="ENVMAP_BLENDING_ADD";break}return e}function Ev(i){let e=i.envMapCubeUVHeight;if(e===null)return null;let t=Math.log2(e)-2,n=1/e;return{texelWidth:1/(3*Math.max(Math.pow(2,t),112)),texelHeight:n,maxMip:t}}function wv(i,e,t,n){let s=i.getContext(),r=t.defines,a=t.vertexShader,o=t.fragmentShader,l=yv(t),c=Mv(t),h=bv(t),f=Sv(t),d=Ev(t),g=t.isWebGL2?"":uv(t),v=fv(t),M=dv(r),x=s.createProgram(),m,w,b=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(m=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,M].filter(lr).join(`
`),m.length>0&&(m+=`
`),w=[g,"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,M].filter(lr).join(`
`),w.length>0&&(w+=`
`)):(m=[mf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,M,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors&&t.isWebGL2?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0&&t.isWebGL2?"#define MORPHTARGETS_TEXTURE":"",t.morphTargetsCount>0&&t.isWebGL2?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0&&t.isWebGL2?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.numLightProbes>0?"#define USE_LIGHT_PROBES":"",t.useLegacyLights?"#define LEGACY_LIGHTS":"",t.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",t.logarithmicDepthBuffer&&t.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#if ( defined( USE_MORPHTARGETS ) && ! defined( MORPHTARGETS_TEXTURE ) )","	attribute vec3 morphTarget0;","	attribute vec3 morphTarget1;","	attribute vec3 morphTarget2;","	attribute vec3 morphTarget3;","	#ifdef USE_MORPHNORMALS","		attribute vec3 morphNormal0;","		attribute vec3 morphNormal1;","		attribute vec3 morphNormal2;","		attribute vec3 morphNormal3;","	#else","		attribute vec3 morphTarget4;","		attribute vec3 morphTarget5;","		attribute vec3 morphTarget6;","		attribute vec3 morphTarget7;","	#endif","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(lr).join(`
`),w=[g,mf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,M,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+h:"",t.envMap?"#define "+f:"",d?"#define CUBEUV_TEXEL_WIDTH "+d.texelWidth:"",d?"#define CUBEUV_TEXEL_HEIGHT "+d.texelHeight:"",d?"#define CUBEUV_MAX_MIP "+d.maxMip+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.numLightProbes>0?"#define USE_LIGHT_PROBES":"",t.useLegacyLights?"#define LEGACY_LIGHTS":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",t.logarithmicDepthBuffer&&t.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==ts?"#define TONE_MAPPING":"",t.toneMapping!==ts?_t.tonemapping_pars_fragment:"",t.toneMapping!==ts?hv("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",_t.colorspace_pars_fragment,cv("linearToOutputTexel",t.outputColorSpace),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(lr).join(`
`)),a=mc(a),a=ff(a,t),a=df(a,t),o=mc(o),o=ff(o,t),o=df(o,t),a=pf(a),o=pf(o),t.isWebGL2&&t.isRawShaderMaterial!==!0&&(b=`#version 300 es
`,m=[v,"precision mediump sampler2DArray;","#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+m,w=["precision mediump sampler2DArray;","#define varying in",t.glslVersion===Uu?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Uu?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+w);let D=b+m+a,G=b+w+o,O=hf(s,s.VERTEX_SHADER,D),H=hf(s,s.FRAGMENT_SHADER,G);s.attachShader(x,O),s.attachShader(x,H),t.index0AttributeName!==void 0?s.bindAttribLocation(x,0,t.index0AttributeName):t.morphTargets===!0&&s.bindAttribLocation(x,0,"position"),s.linkProgram(x);function J(le){if(i.debug.checkShaderErrors){let be=s.getProgramInfoLog(x).trim(),X=s.getShaderInfoLog(O).trim(),K=s.getShaderInfoLog(H).trim(),se=!0,de=!0;if(s.getProgramParameter(x,s.LINK_STATUS)===!1)if(se=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,x,O,H);else{let re=uf(s,O,"vertex"),j=uf(s,H,"fragment");console.error("THREE.WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(x,s.VALIDATE_STATUS)+`

Program Info Log: `+be+`
`+re+`
`+j)}else be!==""?console.warn("THREE.WebGLProgram: Program Info Log:",be):(X===""||K==="")&&(de=!1);de&&(le.diagnostics={runnable:se,programLog:be,vertexShader:{log:X,prefix:m},fragmentShader:{log:K,prefix:w}})}s.deleteShader(O),s.deleteShader(H),R=new fr(s,x),N=pv(s,x)}let R;this.getUniforms=function(){return R===void 0&&J(this),R};let N;this.getAttributes=function(){return N===void 0&&J(this),N};let Y=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return Y===!1&&(Y=s.getProgramParameter(x,rv)),Y},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(x),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=ov++,this.cacheKey=e,this.usedTimes=1,this.program=x,this.vertexShader=O,this.fragmentShader=H,this}var Tv=0,gc=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e){let t=e.vertexShader,n=e.fragmentShader,s=this._getShaderStage(t),r=this._getShaderStage(n),a=this._getShaderCacheForMaterial(e);return a.has(s)===!1&&(a.add(s),s.usedTimes++),a.has(r)===!1&&(a.add(r),r.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderID(e){return this._getShaderStage(e.vertexShader).id}getFragmentShaderID(e){return this._getShaderStage(e.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new xc(e),t.set(e,n)),n}},xc=class{constructor(e){this.id=Tv++,this.code=e,this.usedTimes=0}};function Av(i,e,t,n,s,r,a){let o=new so,l=new gc,c=[],h=s.isWebGL2,f=s.logarithmicDepthBuffer,d=s.vertexTextures,g=s.precision,v={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function M(R){return R===0?"uv":`uv${R}`}function x(R,N,Y,le,be){let X=le.fog,K=be.geometry,se=R.isMeshStandardMaterial?le.environment:null,de=(R.isMeshStandardMaterial?t:e).get(R.envMap||se),re=de&&de.mapping===Va?de.image.height:null,j=v[R.type];R.precision!==null&&(g=s.getMaxPrecision(R.precision),g!==R.precision&&console.warn("THREE.WebGLProgram.getParameters:",R.precision,"not supported, using",g,"instead."));let ve=K.morphAttributes.position||K.morphAttributes.normal||K.morphAttributes.color,he=ve!==void 0?ve.length:0,Ee=0;K.morphAttributes.position!==void 0&&(Ee=1),K.morphAttributes.normal!==void 0&&(Ee=2),K.morphAttributes.color!==void 0&&(Ee=3);let ee,ge,Ne,Be;if(j){let vn=Ei[j];ee=vn.vertexShader,ge=vn.fragmentShader}else ee=R.vertexShader,ge=R.fragmentShader,l.update(R),Ne=l.getVertexShaderID(R),Be=l.getFragmentShaderID(R);let ke=i.getRenderTarget(),$e=be.isInstancedMesh===!0,ut=be.isBatchedMesh===!0,Je=!!R.map,nt=!!R.matcap,k=!!de,Ce=!!R.aoMap,oe=!!R.lightMap,Ae=!!R.bumpMap,ae=!!R.normalMap,je=!!R.displacementMap,He=!!R.emissiveMap,P=!!R.metalnessMap,E=!!R.roughnessMap,$=R.anisotropy>0,_e=R.clearcoat>0,ue=R.iridescence>0,me=R.sheen>0,We=R.transmission>0,Ue=$&&!!R.anisotropyMap,Ve=_e&&!!R.clearcoatMap,rt=_e&&!!R.clearcoatNormalMap,Ke=_e&&!!R.clearcoatRoughnessMap,ye=ue&&!!R.iridescenceMap,Pt=ue&&!!R.iridescenceThicknessMap,ct=me&&!!R.sheenColorMap,ft=me&&!!R.sheenRoughnessMap,st=!!R.specularMap,ze=!!R.specularColorMap,xt=!!R.specularIntensityMap,Lt=We&&!!R.transmissionMap,Ot=We&&!!R.thicknessMap,Et=!!R.gradientMap,Pe=!!R.alphaMap,V=R.alphaTest>0,Ie=!!R.alphaHash,Re=!!R.extensions,it=!!K.attributes.uv1,ot=!!K.attributes.uv2,zt=!!K.attributes.uv3,Ut=ts;return R.toneMapped&&(ke===null||ke.isXRRenderTarget===!0)&&(Ut=i.toneMapping),{isWebGL2:h,shaderID:j,shaderType:R.type,shaderName:R.name,vertexShader:ee,fragmentShader:ge,defines:R.defines,customVertexShaderID:Ne,customFragmentShaderID:Be,isRawShaderMaterial:R.isRawShaderMaterial===!0,glslVersion:R.glslVersion,precision:g,batching:ut,instancing:$e,instancingColor:$e&&be.instanceColor!==null,supportsVertexTextures:d,outputColorSpace:ke===null?i.outputColorSpace:ke.isXRRenderTarget===!0?ke.texture.colorSpace:Bi,map:Je,matcap:nt,envMap:k,envMapMode:k&&de.mapping,envMapCubeUVHeight:re,aoMap:Ce,lightMap:oe,bumpMap:Ae,normalMap:ae,displacementMap:d&&je,emissiveMap:He,normalMapObjectSpace:ae&&R.normalMapType===Kc,normalMapTangentSpace:ae&&R.normalMapType===Jc,metalnessMap:P,roughnessMap:E,anisotropy:$,anisotropyMap:Ue,clearcoat:_e,clearcoatMap:Ve,clearcoatNormalMap:rt,clearcoatRoughnessMap:Ke,iridescence:ue,iridescenceMap:ye,iridescenceThicknessMap:Pt,sheen:me,sheenColorMap:ct,sheenRoughnessMap:ft,specularMap:st,specularColorMap:ze,specularIntensityMap:xt,transmission:We,transmissionMap:Lt,thicknessMap:Ot,gradientMap:Et,opaque:R.transparent===!1&&R.blending===hr,alphaMap:Pe,alphaTest:V,alphaHash:Ie,combine:R.combine,mapUv:Je&&M(R.map.channel),aoMapUv:Ce&&M(R.aoMap.channel),lightMapUv:oe&&M(R.lightMap.channel),bumpMapUv:Ae&&M(R.bumpMap.channel),normalMapUv:ae&&M(R.normalMap.channel),displacementMapUv:je&&M(R.displacementMap.channel),emissiveMapUv:He&&M(R.emissiveMap.channel),metalnessMapUv:P&&M(R.metalnessMap.channel),roughnessMapUv:E&&M(R.roughnessMap.channel),anisotropyMapUv:Ue&&M(R.anisotropyMap.channel),clearcoatMapUv:Ve&&M(R.clearcoatMap.channel),clearcoatNormalMapUv:rt&&M(R.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:Ke&&M(R.clearcoatRoughnessMap.channel),iridescenceMapUv:ye&&M(R.iridescenceMap.channel),iridescenceThicknessMapUv:Pt&&M(R.iridescenceThicknessMap.channel),sheenColorMapUv:ct&&M(R.sheenColorMap.channel),sheenRoughnessMapUv:ft&&M(R.sheenRoughnessMap.channel),specularMapUv:st&&M(R.specularMap.channel),specularColorMapUv:ze&&M(R.specularColorMap.channel),specularIntensityMapUv:xt&&M(R.specularIntensityMap.channel),transmissionMapUv:Lt&&M(R.transmissionMap.channel),thicknessMapUv:Ot&&M(R.thicknessMap.channel),alphaMapUv:Pe&&M(R.alphaMap.channel),vertexTangents:!!K.attributes.tangent&&(ae||$),vertexColors:R.vertexColors,vertexAlphas:R.vertexColors===!0&&!!K.attributes.color&&K.attributes.color.itemSize===4,vertexUv1s:it,vertexUv2s:ot,vertexUv3s:zt,pointsUvs:be.isPoints===!0&&!!K.attributes.uv&&(Je||Pe),fog:!!X,useFog:R.fog===!0,fogExp2:X&&X.isFogExp2,flatShading:R.flatShading===!0,sizeAttenuation:R.sizeAttenuation===!0,logarithmicDepthBuffer:f,skinning:be.isSkinnedMesh===!0,morphTargets:K.morphAttributes.position!==void 0,morphNormals:K.morphAttributes.normal!==void 0,morphColors:K.morphAttributes.color!==void 0,morphTargetsCount:he,morphTextureStride:Ee,numDirLights:N.directional.length,numPointLights:N.point.length,numSpotLights:N.spot.length,numSpotLightMaps:N.spotLightMap.length,numRectAreaLights:N.rectArea.length,numHemiLights:N.hemi.length,numDirLightShadows:N.directionalShadowMap.length,numPointLightShadows:N.pointShadowMap.length,numSpotLightShadows:N.spotShadowMap.length,numSpotLightShadowsWithMaps:N.numSpotLightShadowsWithMaps,numLightProbes:N.numLightProbes,numClippingPlanes:a.numPlanes,numClipIntersection:a.numIntersection,dithering:R.dithering,shadowMapEnabled:i.shadowMap.enabled&&Y.length>0,shadowMapType:i.shadowMap.type,toneMapping:Ut,useLegacyLights:i._useLegacyLights,decodeVideoTexture:Je&&R.map.isVideoTexture===!0&&Wt.getTransfer(R.map.colorSpace)===Zt,premultipliedAlpha:R.premultipliedAlpha,doubleSided:R.side===an,flipSided:R.side===Rn,useDepthPacking:R.depthPacking>=0,depthPacking:R.depthPacking||0,index0AttributeName:R.index0AttributeName,extensionDerivatives:Re&&R.extensions.derivatives===!0,extensionFragDepth:Re&&R.extensions.fragDepth===!0,extensionDrawBuffers:Re&&R.extensions.drawBuffers===!0,extensionShaderTextureLOD:Re&&R.extensions.shaderTextureLOD===!0,extensionClipCullDistance:Re&&R.extensions.clipCullDistance&&n.has("WEBGL_clip_cull_distance"),rendererExtensionFragDepth:h||n.has("EXT_frag_depth"),rendererExtensionDrawBuffers:h||n.has("WEBGL_draw_buffers"),rendererExtensionShaderTextureLod:h||n.has("EXT_shader_texture_lod"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:R.customProgramCacheKey()}}function m(R){let N=[];if(R.shaderID?N.push(R.shaderID):(N.push(R.customVertexShaderID),N.push(R.customFragmentShaderID)),R.defines!==void 0)for(let Y in R.defines)N.push(Y),N.push(R.defines[Y]);return R.isRawShaderMaterial===!1&&(w(N,R),b(N,R),N.push(i.outputColorSpace)),N.push(R.customProgramCacheKey),N.join()}function w(R,N){R.push(N.precision),R.push(N.outputColorSpace),R.push(N.envMapMode),R.push(N.envMapCubeUVHeight),R.push(N.mapUv),R.push(N.alphaMapUv),R.push(N.lightMapUv),R.push(N.aoMapUv),R.push(N.bumpMapUv),R.push(N.normalMapUv),R.push(N.displacementMapUv),R.push(N.emissiveMapUv),R.push(N.metalnessMapUv),R.push(N.roughnessMapUv),R.push(N.anisotropyMapUv),R.push(N.clearcoatMapUv),R.push(N.clearcoatNormalMapUv),R.push(N.clearcoatRoughnessMapUv),R.push(N.iridescenceMapUv),R.push(N.iridescenceThicknessMapUv),R.push(N.sheenColorMapUv),R.push(N.sheenRoughnessMapUv),R.push(N.specularMapUv),R.push(N.specularColorMapUv),R.push(N.specularIntensityMapUv),R.push(N.transmissionMapUv),R.push(N.thicknessMapUv),R.push(N.combine),R.push(N.fogExp2),R.push(N.sizeAttenuation),R.push(N.morphTargetsCount),R.push(N.morphAttributeCount),R.push(N.numDirLights),R.push(N.numPointLights),R.push(N.numSpotLights),R.push(N.numSpotLightMaps),R.push(N.numHemiLights),R.push(N.numRectAreaLights),R.push(N.numDirLightShadows),R.push(N.numPointLightShadows),R.push(N.numSpotLightShadows),R.push(N.numSpotLightShadowsWithMaps),R.push(N.numLightProbes),R.push(N.shadowMapType),R.push(N.toneMapping),R.push(N.numClippingPlanes),R.push(N.numClipIntersection),R.push(N.depthPacking)}function b(R,N){o.disableAll(),N.isWebGL2&&o.enable(0),N.supportsVertexTextures&&o.enable(1),N.instancing&&o.enable(2),N.instancingColor&&o.enable(3),N.matcap&&o.enable(4),N.envMap&&o.enable(5),N.normalMapObjectSpace&&o.enable(6),N.normalMapTangentSpace&&o.enable(7),N.clearcoat&&o.enable(8),N.iridescence&&o.enable(9),N.alphaTest&&o.enable(10),N.vertexColors&&o.enable(11),N.vertexAlphas&&o.enable(12),N.vertexUv1s&&o.enable(13),N.vertexUv2s&&o.enable(14),N.vertexUv3s&&o.enable(15),N.vertexTangents&&o.enable(16),N.anisotropy&&o.enable(17),N.alphaHash&&o.enable(18),N.batching&&o.enable(19),R.push(o.mask),o.disableAll(),N.fog&&o.enable(0),N.useFog&&o.enable(1),N.flatShading&&o.enable(2),N.logarithmicDepthBuffer&&o.enable(3),N.skinning&&o.enable(4),N.morphTargets&&o.enable(5),N.morphNormals&&o.enable(6),N.morphColors&&o.enable(7),N.premultipliedAlpha&&o.enable(8),N.shadowMapEnabled&&o.enable(9),N.useLegacyLights&&o.enable(10),N.doubleSided&&o.enable(11),N.flipSided&&o.enable(12),N.useDepthPacking&&o.enable(13),N.dithering&&o.enable(14),N.transmission&&o.enable(15),N.sheen&&o.enable(16),N.opaque&&o.enable(17),N.pointsUvs&&o.enable(18),N.decodeVideoTexture&&o.enable(19),R.push(o.mask)}function D(R){let N=v[R.type],Y;if(N){let le=Ei[N];Y=eh.clone(le.uniforms)}else Y=R.uniforms;return Y}function G(R,N){let Y;for(let le=0,be=c.length;le<be;le++){let X=c[le];if(X.cacheKey===N){Y=X,++Y.usedTimes;break}}return Y===void 0&&(Y=new wv(i,N,R,r),c.push(Y)),Y}function O(R){if(--R.usedTimes===0){let N=c.indexOf(R);c[N]=c[c.length-1],c.pop(),R.destroy()}}function H(R){l.remove(R)}function J(){l.dispose()}return{getParameters:x,getProgramCacheKey:m,getUniforms:D,acquireProgram:G,releaseProgram:O,releaseShaderCache:H,programs:c,dispose:J}}function Rv(){let i=new WeakMap;function e(r){let a=i.get(r);return a===void 0&&(a={},i.set(r,a)),a}function t(r){i.delete(r)}function n(r,a,o){i.get(r)[a]=o}function s(){i=new WeakMap}return{get:e,remove:t,update:n,dispose:s}}function Cv(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.z!==e.z?i.z-e.z:i.id-e.id}function gf(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function xf(){let i=[],e=0,t=[],n=[],s=[];function r(){e=0,t.length=0,n.length=0,s.length=0}function a(f,d,g,v,M,x){let m=i[e];return m===void 0?(m={id:f.id,object:f,geometry:d,material:g,groupOrder:v,renderOrder:f.renderOrder,z:M,group:x},i[e]=m):(m.id=f.id,m.object=f,m.geometry=d,m.material=g,m.groupOrder=v,m.renderOrder=f.renderOrder,m.z=M,m.group=x),e++,m}function o(f,d,g,v,M,x){let m=a(f,d,g,v,M,x);g.transmission>0?n.push(m):g.transparent===!0?s.push(m):t.push(m)}function l(f,d,g,v,M,x){let m=a(f,d,g,v,M,x);g.transmission>0?n.unshift(m):g.transparent===!0?s.unshift(m):t.unshift(m)}function c(f,d){t.length>1&&t.sort(f||Cv),n.length>1&&n.sort(d||gf),s.length>1&&s.sort(d||gf)}function h(){for(let f=e,d=i.length;f<d;f++){let g=i[f];if(g.id===null)break;g.id=null,g.object=null,g.geometry=null,g.material=null,g.group=null}}return{opaque:t,transmissive:n,transparent:s,init:r,push:o,unshift:l,finish:h,sort:c}}function Pv(){let i=new WeakMap;function e(n,s){let r=i.get(n),a;return r===void 0?(a=new xf,i.set(n,[a])):s>=r.length?(a=new xf,r.push(a)):a=r[s],a}function t(){i=new WeakMap}return{get:e,dispose:t}}function Iv(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"DirectionalLight":t={direction:new F,color:new at};break;case"SpotLight":t={position:new F,direction:new F,color:new at,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new F,color:new at,distance:0,decay:0};break;case"HemisphereLight":t={direction:new F,skyColor:new at,groundColor:new at};break;case"RectAreaLight":t={color:new at,position:new F,halfWidth:new F,halfHeight:new F};break}return i[e.id]=t,t}}}function Lv(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"DirectionalLight":t={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Me};break;case"SpotLight":t={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Me};break;case"PointLight":t={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Me,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var Uv=0;function Dv(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function Nv(i,e){let t=new Iv,n=Lv(),s={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let h=0;h<9;h++)s.probe.push(new F);let r=new F,a=new Nt,o=new Nt;function l(h,f){let d=0,g=0,v=0;for(let le=0;le<9;le++)s.probe[le].set(0,0,0);let M=0,x=0,m=0,w=0,b=0,D=0,G=0,O=0,H=0,J=0,R=0;h.sort(Dv);let N=f===!0?Math.PI:1;for(let le=0,be=h.length;le<be;le++){let X=h[le],K=X.color,se=X.intensity,de=X.distance,re=X.shadow&&X.shadow.map?X.shadow.map.texture:null;if(X.isAmbientLight)d+=K.r*se*N,g+=K.g*se*N,v+=K.b*se*N;else if(X.isLightProbe){for(let j=0;j<9;j++)s.probe[j].addScaledVector(X.sh.coefficients[j],se);R++}else if(X.isDirectionalLight){let j=t.get(X);if(j.color.copy(X.color).multiplyScalar(X.intensity*N),X.castShadow){let ve=X.shadow,he=n.get(X);he.shadowBias=ve.bias,he.shadowNormalBias=ve.normalBias,he.shadowRadius=ve.radius,he.shadowMapSize=ve.mapSize,s.directionalShadow[M]=he,s.directionalShadowMap[M]=re,s.directionalShadowMatrix[M]=X.shadow.matrix,D++}s.directional[M]=j,M++}else if(X.isSpotLight){let j=t.get(X);j.position.setFromMatrixPosition(X.matrixWorld),j.color.copy(K).multiplyScalar(se*N),j.distance=de,j.coneCos=Math.cos(X.angle),j.penumbraCos=Math.cos(X.angle*(1-X.penumbra)),j.decay=X.decay,s.spot[m]=j;let ve=X.shadow;if(X.map&&(s.spotLightMap[H]=X.map,H++,ve.updateMatrices(X),X.castShadow&&J++),s.spotLightMatrix[m]=ve.matrix,X.castShadow){let he=n.get(X);he.shadowBias=ve.bias,he.shadowNormalBias=ve.normalBias,he.shadowRadius=ve.radius,he.shadowMapSize=ve.mapSize,s.spotShadow[m]=he,s.spotShadowMap[m]=re,O++}m++}else if(X.isRectAreaLight){let j=t.get(X);j.color.copy(K).multiplyScalar(se),j.halfWidth.set(X.width*.5,0,0),j.halfHeight.set(0,X.height*.5,0),s.rectArea[w]=j,w++}else if(X.isPointLight){let j=t.get(X);if(j.color.copy(X.color).multiplyScalar(X.intensity*N),j.distance=X.distance,j.decay=X.decay,X.castShadow){let ve=X.shadow,he=n.get(X);he.shadowBias=ve.bias,he.shadowNormalBias=ve.normalBias,he.shadowRadius=ve.radius,he.shadowMapSize=ve.mapSize,he.shadowCameraNear=ve.camera.near,he.shadowCameraFar=ve.camera.far,s.pointShadow[x]=he,s.pointShadowMap[x]=re,s.pointShadowMatrix[x]=X.shadow.matrix,G++}s.point[x]=j,x++}else if(X.isHemisphereLight){let j=t.get(X);j.skyColor.copy(X.color).multiplyScalar(se*N),j.groundColor.copy(X.groundColor).multiplyScalar(se*N),s.hemi[b]=j,b++}}w>0&&(e.isWebGL2?i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Le.LTC_FLOAT_1,s.rectAreaLTC2=Le.LTC_FLOAT_2):(s.rectAreaLTC1=Le.LTC_HALF_1,s.rectAreaLTC2=Le.LTC_HALF_2):i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Le.LTC_FLOAT_1,s.rectAreaLTC2=Le.LTC_FLOAT_2):i.has("OES_texture_half_float_linear")===!0?(s.rectAreaLTC1=Le.LTC_HALF_1,s.rectAreaLTC2=Le.LTC_HALF_2):console.error("THREE.WebGLRenderer: Unable to use RectAreaLight. Missing WebGL extensions.")),s.ambient[0]=d,s.ambient[1]=g,s.ambient[2]=v;let Y=s.hash;(Y.directionalLength!==M||Y.pointLength!==x||Y.spotLength!==m||Y.rectAreaLength!==w||Y.hemiLength!==b||Y.numDirectionalShadows!==D||Y.numPointShadows!==G||Y.numSpotShadows!==O||Y.numSpotMaps!==H||Y.numLightProbes!==R)&&(s.directional.length=M,s.spot.length=m,s.rectArea.length=w,s.point.length=x,s.hemi.length=b,s.directionalShadow.length=D,s.directionalShadowMap.length=D,s.pointShadow.length=G,s.pointShadowMap.length=G,s.spotShadow.length=O,s.spotShadowMap.length=O,s.directionalShadowMatrix.length=D,s.pointShadowMatrix.length=G,s.spotLightMatrix.length=O+H-J,s.spotLightMap.length=H,s.numSpotLightShadowsWithMaps=J,s.numLightProbes=R,Y.directionalLength=M,Y.pointLength=x,Y.spotLength=m,Y.rectAreaLength=w,Y.hemiLength=b,Y.numDirectionalShadows=D,Y.numPointShadows=G,Y.numSpotShadows=O,Y.numSpotMaps=H,Y.numLightProbes=R,s.version=Uv++)}function c(h,f){let d=0,g=0,v=0,M=0,x=0,m=f.matrixWorldInverse;for(let w=0,b=h.length;w<b;w++){let D=h[w];if(D.isDirectionalLight){let G=s.directional[d];G.direction.setFromMatrixPosition(D.matrixWorld),r.setFromMatrixPosition(D.target.matrixWorld),G.direction.sub(r),G.direction.transformDirection(m),d++}else if(D.isSpotLight){let G=s.spot[v];G.position.setFromMatrixPosition(D.matrixWorld),G.position.applyMatrix4(m),G.direction.setFromMatrixPosition(D.matrixWorld),r.setFromMatrixPosition(D.target.matrixWorld),G.direction.sub(r),G.direction.transformDirection(m),v++}else if(D.isRectAreaLight){let G=s.rectArea[M];G.position.setFromMatrixPosition(D.matrixWorld),G.position.applyMatrix4(m),o.identity(),a.copy(D.matrixWorld),a.premultiply(m),o.extractRotation(a),G.halfWidth.set(D.width*.5,0,0),G.halfHeight.set(0,D.height*.5,0),G.halfWidth.applyMatrix4(o),G.halfHeight.applyMatrix4(o),M++}else if(D.isPointLight){let G=s.point[g];G.position.setFromMatrixPosition(D.matrixWorld),G.position.applyMatrix4(m),g++}else if(D.isHemisphereLight){let G=s.hemi[x];G.direction.setFromMatrixPosition(D.matrixWorld),G.direction.transformDirection(m),x++}}}return{setup:l,setupView:c,state:s}}function vf(i,e){let t=new Nv(i,e),n=[],s=[];function r(){n.length=0,s.length=0}function a(f){n.push(f)}function o(f){s.push(f)}function l(f){t.setup(n,f)}function c(f){t.setupView(n,f)}return{init:r,state:{lightsArray:n,shadowsArray:s,lights:t},setupLights:l,setupLightsView:c,pushLight:a,pushShadow:o}}function Fv(i,e){let t=new WeakMap;function n(r,a=0){let o=t.get(r),l;return o===void 0?(l=new vf(i,e),t.set(r,[l])):a>=o.length?(l=new vf(i,e),o.push(l)):l=o[a],l}function s(){t=new WeakMap}return{get:n,dispose:s}}var vc=class extends mi{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Lp,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},_c=class extends mi{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}},Ov=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,Bv=`uniform sampler2D shadow_pass;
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
}`;function zv(i,e,t){let n=new ro,s=new Me,r=new Me,a=new Kt,o=new vc({depthPacking:Up}),l=new _c,c={},h=t.maxTextureSize,f={[ss]:Rn,[Rn]:ss,[an]:an},d=new En({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Me},radius:{value:4}},vertexShader:Ov,fragmentShader:Bv}),g=d.clone();g.defines.HORIZONTAL_PASS=1;let v=new Xt;v.setAttribute("position",new tn(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let M=new Ct(v,d),x=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Lf;let m=this.type;this.render=function(O,H,J){if(x.enabled===!1||x.autoUpdate===!1&&x.needsUpdate===!1||O.length===0)return;let R=i.getRenderTarget(),N=i.getActiveCubeFace(),Y=i.getActiveMipmapLevel(),le=i.state;le.setBlending(es),le.buffers.color.setClear(1,1,1,1),le.buffers.depth.setTest(!0),le.setScissorTest(!1);let be=m!==Di&&this.type===Di,X=m===Di&&this.type!==Di;for(let K=0,se=O.length;K<se;K++){let de=O[K],re=de.shadow;if(re===void 0){console.warn("THREE.WebGLShadowMap:",de,"has no shadow.");continue}if(re.autoUpdate===!1&&re.needsUpdate===!1)continue;s.copy(re.mapSize);let j=re.getFrameExtents();if(s.multiply(j),r.copy(re.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/j.x),s.x=r.x*j.x,re.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/j.y),s.y=r.y*j.y,re.mapSize.y=r.y)),re.map===null||be===!0||X===!0){let he=this.type!==Di?{minFilter:Fn,magFilter:Fn}:{};re.map!==null&&re.map.dispose(),re.map=new zi(s.x,s.y,he),re.map.texture.name=de.name+".shadowMap",re.camera.updateProjectionMatrix()}i.setRenderTarget(re.map),i.clear();let ve=re.getViewportCount();for(let he=0;he<ve;he++){let Ee=re.getViewport(he);a.set(r.x*Ee.x,r.y*Ee.y,r.x*Ee.z,r.y*Ee.w),le.viewport(a),re.updateMatrices(de,he),n=re.getFrustum(),D(H,J,re.camera,de,this.type)}re.isPointLightShadow!==!0&&this.type===Di&&w(re,J),re.needsUpdate=!1}m=this.type,x.needsUpdate=!1,i.setRenderTarget(R,N,Y)};function w(O,H){let J=e.update(M);d.defines.VSM_SAMPLES!==O.blurSamples&&(d.defines.VSM_SAMPLES=O.blurSamples,g.defines.VSM_SAMPLES=O.blurSamples,d.needsUpdate=!0,g.needsUpdate=!0),O.mapPass===null&&(O.mapPass=new zi(s.x,s.y)),d.uniforms.shadow_pass.value=O.map.texture,d.uniforms.resolution.value=O.mapSize,d.uniforms.radius.value=O.radius,i.setRenderTarget(O.mapPass),i.clear(),i.renderBufferDirect(H,null,J,d,M,null),g.uniforms.shadow_pass.value=O.mapPass.texture,g.uniforms.resolution.value=O.mapSize,g.uniforms.radius.value=O.radius,i.setRenderTarget(O.map),i.clear(),i.renderBufferDirect(H,null,J,g,M,null)}function b(O,H,J,R){let N=null,Y=J.isPointLight===!0?O.customDistanceMaterial:O.customDepthMaterial;if(Y!==void 0)N=Y;else if(N=J.isPointLight===!0?l:o,i.localClippingEnabled&&H.clipShadows===!0&&Array.isArray(H.clippingPlanes)&&H.clippingPlanes.length!==0||H.displacementMap&&H.displacementScale!==0||H.alphaMap&&H.alphaTest>0||H.map&&H.alphaTest>0){let le=N.uuid,be=H.uuid,X=c[le];X===void 0&&(X={},c[le]=X);let K=X[be];K===void 0&&(K=N.clone(),X[be]=K,H.addEventListener("dispose",G)),N=K}if(N.visible=H.visible,N.wireframe=H.wireframe,R===Di?N.side=H.shadowSide!==null?H.shadowSide:H.side:N.side=H.shadowSide!==null?H.shadowSide:f[H.side],N.alphaMap=H.alphaMap,N.alphaTest=H.alphaTest,N.map=H.map,N.clipShadows=H.clipShadows,N.clippingPlanes=H.clippingPlanes,N.clipIntersection=H.clipIntersection,N.displacementMap=H.displacementMap,N.displacementScale=H.displacementScale,N.displacementBias=H.displacementBias,N.wireframeLinewidth=H.wireframeLinewidth,N.linewidth=H.linewidth,J.isPointLight===!0&&N.isMeshDistanceMaterial===!0){let le=i.properties.get(N);le.light=J}return N}function D(O,H,J,R,N){if(O.visible===!1)return;if(O.layers.test(H.layers)&&(O.isMesh||O.isLine||O.isPoints)&&(O.castShadow||O.receiveShadow&&N===Di)&&(!O.frustumCulled||n.intersectsObject(O))){O.modelViewMatrix.multiplyMatrices(J.matrixWorldInverse,O.matrixWorld);let be=e.update(O),X=O.material;if(Array.isArray(X)){let K=be.groups;for(let se=0,de=K.length;se<de;se++){let re=K[se],j=X[re.materialIndex];if(j&&j.visible){let ve=b(O,j,R,N);O.onBeforeShadow(i,O,H,J,be,ve,re),i.renderBufferDirect(J,null,be,ve,O,re),O.onAfterShadow(i,O,H,J,be,ve,re)}}}else if(X.visible){let K=b(O,X,R,N);O.onBeforeShadow(i,O,H,J,be,K,null),i.renderBufferDirect(J,null,be,K,O,null),O.onAfterShadow(i,O,H,J,be,K,null)}}let le=O.children;for(let be=0,X=le.length;be<X;be++)D(le[be],H,J,R,N)}function G(O){O.target.removeEventListener("dispose",G);for(let J in c){let R=c[J],N=O.target.uuid;N in R&&(R[N].dispose(),delete R[N])}}}function Hv(i,e,t){let n=t.isWebGL2;function s(){let V=!1,Ie=new Kt,Re=null,it=new Kt(0,0,0,0);return{setMask:function(ot){Re!==ot&&!V&&(i.colorMask(ot,ot,ot,ot),Re=ot)},setLocked:function(ot){V=ot},setClear:function(ot,zt,Ut,rn,vn){vn===!0&&(ot*=rn,zt*=rn,Ut*=rn),Ie.set(ot,zt,Ut,rn),it.equals(Ie)===!1&&(i.clearColor(ot,zt,Ut,rn),it.copy(Ie))},reset:function(){V=!1,Re=null,it.set(-1,0,0,0)}}}function r(){let V=!1,Ie=null,Re=null,it=null;return{setTest:function(ot){ot?ut(i.DEPTH_TEST):Je(i.DEPTH_TEST)},setMask:function(ot){Ie!==ot&&!V&&(i.depthMask(ot),Ie=ot)},setFunc:function(ot){if(Re!==ot){switch(ot){case cp:i.depthFunc(i.NEVER);break;case hp:i.depthFunc(i.ALWAYS);break;case up:i.depthFunc(i.LESS);break;case ha:i.depthFunc(i.LEQUAL);break;case fp:i.depthFunc(i.EQUAL);break;case dp:i.depthFunc(i.GEQUAL);break;case pp:i.depthFunc(i.GREATER);break;case mp:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}Re=ot}},setLocked:function(ot){V=ot},setClear:function(ot){it!==ot&&(i.clearDepth(ot),it=ot)},reset:function(){V=!1,Ie=null,Re=null,it=null}}}function a(){let V=!1,Ie=null,Re=null,it=null,ot=null,zt=null,Ut=null,rn=null,vn=null;return{setTest:function(Ht){V||(Ht?ut(i.STENCIL_TEST):Je(i.STENCIL_TEST))},setMask:function(Ht){Ie!==Ht&&!V&&(i.stencilMask(Ht),Ie=Ht)},setFunc:function(Ht,_n,yn){(Re!==Ht||it!==_n||ot!==yn)&&(i.stencilFunc(Ht,_n,yn),Re=Ht,it=_n,ot=yn)},setOp:function(Ht,_n,yn){(zt!==Ht||Ut!==_n||rn!==yn)&&(i.stencilOp(Ht,_n,yn),zt=Ht,Ut=_n,rn=yn)},setLocked:function(Ht){V=Ht},setClear:function(Ht){vn!==Ht&&(i.clearStencil(Ht),vn=Ht)},reset:function(){V=!1,Ie=null,Re=null,it=null,ot=null,zt=null,Ut=null,rn=null,vn=null}}}let o=new s,l=new r,c=new a,h=new WeakMap,f=new WeakMap,d={},g={},v=new WeakMap,M=[],x=null,m=!1,w=null,b=null,D=null,G=null,O=null,H=null,J=null,R=new at(0,0,0),N=0,Y=!1,le=null,be=null,X=null,K=null,se=null,de=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),re=!1,j=0,ve=i.getParameter(i.VERSION);ve.indexOf("WebGL")!==-1?(j=parseFloat(/^WebGL (\d)/.exec(ve)[1]),re=j>=1):ve.indexOf("OpenGL ES")!==-1&&(j=parseFloat(/^OpenGL ES (\d)/.exec(ve)[1]),re=j>=2);let he=null,Ee={},ee=i.getParameter(i.SCISSOR_BOX),ge=i.getParameter(i.VIEWPORT),Ne=new Kt().fromArray(ee),Be=new Kt().fromArray(ge);function ke(V,Ie,Re,it){let ot=new Uint8Array(4),zt=i.createTexture();i.bindTexture(V,zt),i.texParameteri(V,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(V,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Ut=0;Ut<Re;Ut++)n&&(V===i.TEXTURE_3D||V===i.TEXTURE_2D_ARRAY)?i.texImage3D(Ie,0,i.RGBA,1,1,it,0,i.RGBA,i.UNSIGNED_BYTE,ot):i.texImage2D(Ie+Ut,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,ot);return zt}let $e={};$e[i.TEXTURE_2D]=ke(i.TEXTURE_2D,i.TEXTURE_2D,1),$e[i.TEXTURE_CUBE_MAP]=ke(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),n&&($e[i.TEXTURE_2D_ARRAY]=ke(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),$e[i.TEXTURE_3D]=ke(i.TEXTURE_3D,i.TEXTURE_3D,1,1)),o.setClear(0,0,0,1),l.setClear(1),c.setClear(0),ut(i.DEPTH_TEST),l.setFunc(ha),He(!1),P(Kh),ut(i.CULL_FACE),ae(es);function ut(V){d[V]!==!0&&(i.enable(V),d[V]=!0)}function Je(V){d[V]!==!1&&(i.disable(V),d[V]=!1)}function nt(V,Ie){return g[V]!==Ie?(i.bindFramebuffer(V,Ie),g[V]=Ie,n&&(V===i.DRAW_FRAMEBUFFER&&(g[i.FRAMEBUFFER]=Ie),V===i.FRAMEBUFFER&&(g[i.DRAW_FRAMEBUFFER]=Ie)),!0):!1}function k(V,Ie){let Re=M,it=!1;if(V)if(Re=v.get(Ie),Re===void 0&&(Re=[],v.set(Ie,Re)),V.isWebGLMultipleRenderTargets){let ot=V.texture;if(Re.length!==ot.length||Re[0]!==i.COLOR_ATTACHMENT0){for(let zt=0,Ut=ot.length;zt<Ut;zt++)Re[zt]=i.COLOR_ATTACHMENT0+zt;Re.length=ot.length,it=!0}}else Re[0]!==i.COLOR_ATTACHMENT0&&(Re[0]=i.COLOR_ATTACHMENT0,it=!0);else Re[0]!==i.BACK&&(Re[0]=i.BACK,it=!0);it&&(t.isWebGL2?i.drawBuffers(Re):e.get("WEBGL_draw_buffers").drawBuffersWEBGL(Re))}function Ce(V){return x!==V?(i.useProgram(V),x=V,!0):!1}let oe={[Ms]:i.FUNC_ADD,[Zd]:i.FUNC_SUBTRACT,[$d]:i.FUNC_REVERSE_SUBTRACT};if(n)oe[eu]=i.MIN,oe[tu]=i.MAX;else{let V=e.get("EXT_blend_minmax");V!==null&&(oe[eu]=V.MIN_EXT,oe[tu]=V.MAX_EXT)}let Ae={[Jd]:i.ZERO,[Kd]:i.ONE,[Qd]:i.SRC_COLOR,[tc]:i.SRC_ALPHA,[sp]:i.SRC_ALPHA_SATURATE,[np]:i.DST_COLOR,[ep]:i.DST_ALPHA,[jd]:i.ONE_MINUS_SRC_COLOR,[nc]:i.ONE_MINUS_SRC_ALPHA,[ip]:i.ONE_MINUS_DST_COLOR,[tp]:i.ONE_MINUS_DST_ALPHA,[rp]:i.CONSTANT_COLOR,[op]:i.ONE_MINUS_CONSTANT_COLOR,[ap]:i.CONSTANT_ALPHA,[lp]:i.ONE_MINUS_CONSTANT_ALPHA};function ae(V,Ie,Re,it,ot,zt,Ut,rn,vn,Ht){if(V===es){m===!0&&(Je(i.BLEND),m=!1);return}if(m===!1&&(ut(i.BLEND),m=!0),V!==Yd){if(V!==w||Ht!==Y){if((b!==Ms||O!==Ms)&&(i.blendEquation(i.FUNC_ADD),b=Ms,O=Ms),Ht)switch(V){case hr:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case dr:i.blendFunc(i.ONE,i.ONE);break;case Qh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case jh:i.blendFuncSeparate(i.ZERO,i.SRC_COLOR,i.ZERO,i.SRC_ALPHA);break;default:console.error("THREE.WebGLState: Invalid blending: ",V);break}else switch(V){case hr:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case dr:i.blendFunc(i.SRC_ALPHA,i.ONE);break;case Qh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case jh:i.blendFunc(i.ZERO,i.SRC_COLOR);break;default:console.error("THREE.WebGLState: Invalid blending: ",V);break}D=null,G=null,H=null,J=null,R.set(0,0,0),N=0,w=V,Y=Ht}return}ot=ot||Ie,zt=zt||Re,Ut=Ut||it,(Ie!==b||ot!==O)&&(i.blendEquationSeparate(oe[Ie],oe[ot]),b=Ie,O=ot),(Re!==D||it!==G||zt!==H||Ut!==J)&&(i.blendFuncSeparate(Ae[Re],Ae[it],Ae[zt],Ae[Ut]),D=Re,G=it,H=zt,J=Ut),(rn.equals(R)===!1||vn!==N)&&(i.blendColor(rn.r,rn.g,rn.b,vn),R.copy(rn),N=vn),w=V,Y=!1}function je(V,Ie){V.side===an?Je(i.CULL_FACE):ut(i.CULL_FACE);let Re=V.side===Rn;Ie&&(Re=!Re),He(Re),V.blending===hr&&V.transparent===!1?ae(es):ae(V.blending,V.blendEquation,V.blendSrc,V.blendDst,V.blendEquationAlpha,V.blendSrcAlpha,V.blendDstAlpha,V.blendColor,V.blendAlpha,V.premultipliedAlpha),l.setFunc(V.depthFunc),l.setTest(V.depthTest),l.setMask(V.depthWrite),o.setMask(V.colorWrite);let it=V.stencilWrite;c.setTest(it),it&&(c.setMask(V.stencilWriteMask),c.setFunc(V.stencilFunc,V.stencilRef,V.stencilFuncMask),c.setOp(V.stencilFail,V.stencilZFail,V.stencilZPass)),$(V.polygonOffset,V.polygonOffsetFactor,V.polygonOffsetUnits),V.alphaToCoverage===!0?ut(i.SAMPLE_ALPHA_TO_COVERAGE):Je(i.SAMPLE_ALPHA_TO_COVERAGE)}function He(V){le!==V&&(V?i.frontFace(i.CW):i.frontFace(i.CCW),le=V)}function P(V){V!==Xd?(ut(i.CULL_FACE),V!==be&&(V===Kh?i.cullFace(i.BACK):V===qd?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Je(i.CULL_FACE),be=V}function E(V){V!==X&&(re&&i.lineWidth(V),X=V)}function $(V,Ie,Re){V?(ut(i.POLYGON_OFFSET_FILL),(K!==Ie||se!==Re)&&(i.polygonOffset(Ie,Re),K=Ie,se=Re)):Je(i.POLYGON_OFFSET_FILL)}function _e(V){V?ut(i.SCISSOR_TEST):Je(i.SCISSOR_TEST)}function ue(V){V===void 0&&(V=i.TEXTURE0+de-1),he!==V&&(i.activeTexture(V),he=V)}function me(V,Ie,Re){Re===void 0&&(he===null?Re=i.TEXTURE0+de-1:Re=he);let it=Ee[Re];it===void 0&&(it={type:void 0,texture:void 0},Ee[Re]=it),(it.type!==V||it.texture!==Ie)&&(he!==Re&&(i.activeTexture(Re),he=Re),i.bindTexture(V,Ie||$e[V]),it.type=V,it.texture=Ie)}function We(){let V=Ee[he];V!==void 0&&V.type!==void 0&&(i.bindTexture(V.type,null),V.type=void 0,V.texture=void 0)}function Ue(){try{i.compressedTexImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Ve(){try{i.compressedTexImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function rt(){try{i.texSubImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Ke(){try{i.texSubImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ye(){try{i.compressedTexSubImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Pt(){try{i.compressedTexSubImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ct(){try{i.texStorage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ft(){try{i.texStorage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function st(){try{i.texImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ze(){try{i.texImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function xt(V){Ne.equals(V)===!1&&(i.scissor(V.x,V.y,V.z,V.w),Ne.copy(V))}function Lt(V){Be.equals(V)===!1&&(i.viewport(V.x,V.y,V.z,V.w),Be.copy(V))}function Ot(V,Ie){let Re=f.get(Ie);Re===void 0&&(Re=new WeakMap,f.set(Ie,Re));let it=Re.get(V);it===void 0&&(it=i.getUniformBlockIndex(Ie,V.name),Re.set(V,it))}function Et(V,Ie){let it=f.get(Ie).get(V);h.get(Ie)!==it&&(i.uniformBlockBinding(Ie,it,V.__bindingPointIndex),h.set(Ie,it))}function Pe(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),n===!0&&(i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null)),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),d={},he=null,Ee={},g={},v=new WeakMap,M=[],x=null,m=!1,w=null,b=null,D=null,G=null,O=null,H=null,J=null,R=new at(0,0,0),N=0,Y=!1,le=null,be=null,X=null,K=null,se=null,Ne.set(0,0,i.canvas.width,i.canvas.height),Be.set(0,0,i.canvas.width,i.canvas.height),o.reset(),l.reset(),c.reset()}return{buffers:{color:o,depth:l,stencil:c},enable:ut,disable:Je,bindFramebuffer:nt,drawBuffers:k,useProgram:Ce,setBlending:ae,setMaterial:je,setFlipSided:He,setCullFace:P,setLineWidth:E,setPolygonOffset:$,setScissorTest:_e,activeTexture:ue,bindTexture:me,unbindTexture:We,compressedTexImage2D:Ue,compressedTexImage3D:Ve,texImage2D:st,texImage3D:ze,updateUBOMapping:Ot,uniformBlockBinding:Et,texStorage2D:ct,texStorage3D:ft,texSubImage2D:rt,texSubImage3D:Ke,compressedTexSubImage2D:ye,compressedTexSubImage3D:Pt,scissor:xt,viewport:Lt,reset:Pe}}function kv(i,e,t,n,s,r,a){let o=s.isWebGL2,l=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),h=new WeakMap,f,d=new WeakMap,g=!1;try{g=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function v(P,E){return g?new OffscreenCanvas(P,E):no("canvas")}function M(P,E,$,_e){let ue=1;if((P.width>_e||P.height>_e)&&(ue=_e/Math.max(P.width,P.height)),ue<1||E===!0)if(typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&P instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&P instanceof ImageBitmap){let me=E?xa:Math.floor,We=me(ue*P.width),Ue=me(ue*P.height);f===void 0&&(f=v(We,Ue));let Ve=$?v(We,Ue):f;return Ve.width=We,Ve.height=Ue,Ve.getContext("2d").drawImage(P,0,0,We,Ue),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+P.width+"x"+P.height+") to ("+We+"x"+Ue+")."),Ve}else return"data"in P&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+P.width+"x"+P.height+")."),P;return P}function x(P){return ac(P.width)&&ac(P.height)}function m(P){return o?!1:P.wrapS!==On||P.wrapT!==On||P.minFilter!==Fn&&P.minFilter!==ti}function w(P,E){return P.generateMipmaps&&E&&P.minFilter!==Fn&&P.minFilter!==ti}function b(P){i.generateMipmap(P)}function D(P,E,$,_e,ue=!1){if(o===!1)return E;if(P!==null){if(i[P]!==void 0)return i[P];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+P+"'")}let me=E;if(E===i.RED&&($===i.FLOAT&&(me=i.R32F),$===i.HALF_FLOAT&&(me=i.R16F),$===i.UNSIGNED_BYTE&&(me=i.R8)),E===i.RED_INTEGER&&($===i.UNSIGNED_BYTE&&(me=i.R8UI),$===i.UNSIGNED_SHORT&&(me=i.R16UI),$===i.UNSIGNED_INT&&(me=i.R32UI),$===i.BYTE&&(me=i.R8I),$===i.SHORT&&(me=i.R16I),$===i.INT&&(me=i.R32I)),E===i.RG&&($===i.FLOAT&&(me=i.RG32F),$===i.HALF_FLOAT&&(me=i.RG16F),$===i.UNSIGNED_BYTE&&(me=i.RG8)),E===i.RGBA){let We=ue?da:Wt.getTransfer(_e);$===i.FLOAT&&(me=i.RGBA32F),$===i.HALF_FLOAT&&(me=i.RGBA16F),$===i.UNSIGNED_BYTE&&(me=We===Zt?i.SRGB8_ALPHA8:i.RGBA8),$===i.UNSIGNED_SHORT_4_4_4_4&&(me=i.RGBA4),$===i.UNSIGNED_SHORT_5_5_5_1&&(me=i.RGB5_A1)}return(me===i.R16F||me===i.R32F||me===i.RG16F||me===i.RG32F||me===i.RGBA16F||me===i.RGBA32F)&&e.get("EXT_color_buffer_float"),me}function G(P,E,$){return w(P,$)===!0||P.isFramebufferTexture&&P.minFilter!==Fn&&P.minFilter!==ti?Math.log2(Math.max(E.width,E.height))+1:P.mipmaps!==void 0&&P.mipmaps.length>0?P.mipmaps.length:P.isCompressedTexture&&Array.isArray(P.image)?E.mipmaps.length:1}function O(P){return P===Fn||P===nu||P===Ml?i.NEAREST:i.LINEAR}function H(P){let E=P.target;E.removeEventListener("dispose",H),R(E),E.isVideoTexture&&h.delete(E)}function J(P){let E=P.target;E.removeEventListener("dispose",J),Y(E)}function R(P){let E=n.get(P);if(E.__webglInit===void 0)return;let $=P.source,_e=d.get($);if(_e){let ue=_e[E.__cacheKey];ue.usedTimes--,ue.usedTimes===0&&N(P),Object.keys(_e).length===0&&d.delete($)}n.remove(P)}function N(P){let E=n.get(P);i.deleteTexture(E.__webglTexture);let $=P.source,_e=d.get($);delete _e[E.__cacheKey],a.memory.textures--}function Y(P){let E=P.texture,$=n.get(P),_e=n.get(E);if(_e.__webglTexture!==void 0&&(i.deleteTexture(_e.__webglTexture),a.memory.textures--),P.depthTexture&&P.depthTexture.dispose(),P.isWebGLCubeRenderTarget)for(let ue=0;ue<6;ue++){if(Array.isArray($.__webglFramebuffer[ue]))for(let me=0;me<$.__webglFramebuffer[ue].length;me++)i.deleteFramebuffer($.__webglFramebuffer[ue][me]);else i.deleteFramebuffer($.__webglFramebuffer[ue]);$.__webglDepthbuffer&&i.deleteRenderbuffer($.__webglDepthbuffer[ue])}else{if(Array.isArray($.__webglFramebuffer))for(let ue=0;ue<$.__webglFramebuffer.length;ue++)i.deleteFramebuffer($.__webglFramebuffer[ue]);else i.deleteFramebuffer($.__webglFramebuffer);if($.__webglDepthbuffer&&i.deleteRenderbuffer($.__webglDepthbuffer),$.__webglMultisampledFramebuffer&&i.deleteFramebuffer($.__webglMultisampledFramebuffer),$.__webglColorRenderbuffer)for(let ue=0;ue<$.__webglColorRenderbuffer.length;ue++)$.__webglColorRenderbuffer[ue]&&i.deleteRenderbuffer($.__webglColorRenderbuffer[ue]);$.__webglDepthRenderbuffer&&i.deleteRenderbuffer($.__webglDepthRenderbuffer)}if(P.isWebGLMultipleRenderTargets)for(let ue=0,me=E.length;ue<me;ue++){let We=n.get(E[ue]);We.__webglTexture&&(i.deleteTexture(We.__webglTexture),a.memory.textures--),n.remove(E[ue])}n.remove(E),n.remove(P)}let le=0;function be(){le=0}function X(){let P=le;return P>=s.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+P+" texture units while this GPU supports only "+s.maxTextures),le+=1,P}function K(P){let E=[];return E.push(P.wrapS),E.push(P.wrapT),E.push(P.wrapR||0),E.push(P.magFilter),E.push(P.minFilter),E.push(P.anisotropy),E.push(P.internalFormat),E.push(P.format),E.push(P.type),E.push(P.generateMipmaps),E.push(P.premultiplyAlpha),E.push(P.flipY),E.push(P.unpackAlignment),E.push(P.colorSpace),E.join()}function se(P,E){let $=n.get(P);if(P.isVideoTexture&&je(P),P.isRenderTargetTexture===!1&&P.version>0&&$.__version!==P.version){let _e=P.image;if(_e===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(_e.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{Ne($,P,E);return}}t.bindTexture(i.TEXTURE_2D,$.__webglTexture,i.TEXTURE0+E)}function de(P,E){let $=n.get(P);if(P.version>0&&$.__version!==P.version){Ne($,P,E);return}t.bindTexture(i.TEXTURE_2D_ARRAY,$.__webglTexture,i.TEXTURE0+E)}function re(P,E){let $=n.get(P);if(P.version>0&&$.__version!==P.version){Ne($,P,E);return}t.bindTexture(i.TEXTURE_3D,$.__webglTexture,i.TEXTURE0+E)}function j(P,E){let $=n.get(P);if(P.version>0&&$.__version!==P.version){Be($,P,E);return}t.bindTexture(i.TEXTURE_CUBE_MAP,$.__webglTexture,i.TEXTURE0+E)}let ve={[Oi]:i.REPEAT,[On]:i.CLAMP_TO_EDGE,[rc]:i.MIRRORED_REPEAT},he={[Fn]:i.NEAREST,[nu]:i.NEAREST_MIPMAP_NEAREST,[Ml]:i.NEAREST_MIPMAP_LINEAR,[ti]:i.LINEAR,[Sp]:i.LINEAR_MIPMAP_NEAREST,[jr]:i.LINEAR_MIPMAP_LINEAR},Ee={[Dp]:i.NEVER,[Hp]:i.ALWAYS,[Np]:i.LESS,[Vf]:i.LEQUAL,[Fp]:i.EQUAL,[zp]:i.GEQUAL,[Op]:i.GREATER,[Bp]:i.NOTEQUAL};function ee(P,E,$){if($?(i.texParameteri(P,i.TEXTURE_WRAP_S,ve[E.wrapS]),i.texParameteri(P,i.TEXTURE_WRAP_T,ve[E.wrapT]),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,ve[E.wrapR]),i.texParameteri(P,i.TEXTURE_MAG_FILTER,he[E.magFilter]),i.texParameteri(P,i.TEXTURE_MIN_FILTER,he[E.minFilter])):(i.texParameteri(P,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(P,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,i.CLAMP_TO_EDGE),(E.wrapS!==On||E.wrapT!==On)&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.wrapS and Texture.wrapT should be set to THREE.ClampToEdgeWrapping."),i.texParameteri(P,i.TEXTURE_MAG_FILTER,O(E.magFilter)),i.texParameteri(P,i.TEXTURE_MIN_FILTER,O(E.minFilter)),E.minFilter!==Fn&&E.minFilter!==ti&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.minFilter should be set to THREE.NearestFilter or THREE.LinearFilter.")),E.compareFunction&&(i.texParameteri(P,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(P,i.TEXTURE_COMPARE_FUNC,Ee[E.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){let _e=e.get("EXT_texture_filter_anisotropic");if(E.magFilter===Fn||E.minFilter!==Ml&&E.minFilter!==jr||E.type===ji&&e.has("OES_texture_float_linear")===!1||o===!1&&E.type===eo&&e.has("OES_texture_half_float_linear")===!1)return;(E.anisotropy>1||n.get(E).__currentAnisotropy)&&(i.texParameterf(P,_e.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(E.anisotropy,s.getMaxAnisotropy())),n.get(E).__currentAnisotropy=E.anisotropy)}}function ge(P,E){let $=!1;P.__webglInit===void 0&&(P.__webglInit=!0,E.addEventListener("dispose",H));let _e=E.source,ue=d.get(_e);ue===void 0&&(ue={},d.set(_e,ue));let me=K(E);if(me!==P.__cacheKey){ue[me]===void 0&&(ue[me]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,$=!0),ue[me].usedTimes++;let We=ue[P.__cacheKey];We!==void 0&&(ue[P.__cacheKey].usedTimes--,We.usedTimes===0&&N(E)),P.__cacheKey=me,P.__webglTexture=ue[me].texture}return $}function Ne(P,E,$){let _e=i.TEXTURE_2D;(E.isDataArrayTexture||E.isCompressedArrayTexture)&&(_e=i.TEXTURE_2D_ARRAY),E.isData3DTexture&&(_e=i.TEXTURE_3D);let ue=ge(P,E),me=E.source;t.bindTexture(_e,P.__webglTexture,i.TEXTURE0+$);let We=n.get(me);if(me.version!==We.__version||ue===!0){t.activeTexture(i.TEXTURE0+$);let Ue=Wt.getPrimaries(Wt.workingColorSpace),Ve=E.colorSpace===Hn?null:Wt.getPrimaries(E.colorSpace),rt=E.colorSpace===Hn||Ue===Ve?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,rt);let Ke=m(E)&&x(E.image)===!1,ye=M(E.image,Ke,!1,s.maxTextureSize);ye=He(E,ye);let Pt=x(ye)||o,ct=r.convert(E.format,E.colorSpace),ft=r.convert(E.type),st=D(E.internalFormat,ct,ft,E.colorSpace,E.isVideoTexture);ee(_e,E,Pt);let ze,xt=E.mipmaps,Lt=o&&E.isVideoTexture!==!0&&st!==Hf,Ot=We.__version===void 0||ue===!0,Et=G(E,ye,Pt);if(E.isDepthTexture)st=i.DEPTH_COMPONENT,o?E.type===ji?st=i.DEPTH_COMPONENT32F:E.type===Qi?st=i.DEPTH_COMPONENT24:E.type===Ss?st=i.DEPTH24_STENCIL8:st=i.DEPTH_COMPONENT16:E.type===ji&&console.error("WebGLRenderer: Floating point depth texture requires WebGL2."),E.format===Es&&st===i.DEPTH_COMPONENT&&E.type!==$c&&E.type!==Qi&&(console.warn("THREE.WebGLRenderer: Use UnsignedShortType or UnsignedIntType for DepthFormat DepthTexture."),E.type=Qi,ft=r.convert(E.type)),E.format===gr&&st===i.DEPTH_COMPONENT&&(st=i.DEPTH_STENCIL,E.type!==Ss&&(console.warn("THREE.WebGLRenderer: Use UnsignedInt248Type for DepthStencilFormat DepthTexture."),E.type=Ss,ft=r.convert(E.type))),Ot&&(Lt?t.texStorage2D(i.TEXTURE_2D,1,st,ye.width,ye.height):t.texImage2D(i.TEXTURE_2D,0,st,ye.width,ye.height,0,ct,ft,null));else if(E.isDataTexture)if(xt.length>0&&Pt){Lt&&Ot&&t.texStorage2D(i.TEXTURE_2D,Et,st,xt[0].width,xt[0].height);for(let Pe=0,V=xt.length;Pe<V;Pe++)ze=xt[Pe],Lt?t.texSubImage2D(i.TEXTURE_2D,Pe,0,0,ze.width,ze.height,ct,ft,ze.data):t.texImage2D(i.TEXTURE_2D,Pe,st,ze.width,ze.height,0,ct,ft,ze.data);E.generateMipmaps=!1}else Lt?(Ot&&t.texStorage2D(i.TEXTURE_2D,Et,st,ye.width,ye.height),t.texSubImage2D(i.TEXTURE_2D,0,0,0,ye.width,ye.height,ct,ft,ye.data)):t.texImage2D(i.TEXTURE_2D,0,st,ye.width,ye.height,0,ct,ft,ye.data);else if(E.isCompressedTexture)if(E.isCompressedArrayTexture){Lt&&Ot&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Et,st,xt[0].width,xt[0].height,ye.depth);for(let Pe=0,V=xt.length;Pe<V;Pe++)ze=xt[Pe],E.format!==pi?ct!==null?Lt?t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,Pe,0,0,0,ze.width,ze.height,ye.depth,ct,ze.data,0,0):t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,Pe,st,ze.width,ze.height,ye.depth,0,ze.data,0,0):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Lt?t.texSubImage3D(i.TEXTURE_2D_ARRAY,Pe,0,0,0,ze.width,ze.height,ye.depth,ct,ft,ze.data):t.texImage3D(i.TEXTURE_2D_ARRAY,Pe,st,ze.width,ze.height,ye.depth,0,ct,ft,ze.data)}else{Lt&&Ot&&t.texStorage2D(i.TEXTURE_2D,Et,st,xt[0].width,xt[0].height);for(let Pe=0,V=xt.length;Pe<V;Pe++)ze=xt[Pe],E.format!==pi?ct!==null?Lt?t.compressedTexSubImage2D(i.TEXTURE_2D,Pe,0,0,ze.width,ze.height,ct,ze.data):t.compressedTexImage2D(i.TEXTURE_2D,Pe,st,ze.width,ze.height,0,ze.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Lt?t.texSubImage2D(i.TEXTURE_2D,Pe,0,0,ze.width,ze.height,ct,ft,ze.data):t.texImage2D(i.TEXTURE_2D,Pe,st,ze.width,ze.height,0,ct,ft,ze.data)}else if(E.isDataArrayTexture)Lt?(Ot&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Et,st,ye.width,ye.height,ye.depth),t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,ye.width,ye.height,ye.depth,ct,ft,ye.data)):t.texImage3D(i.TEXTURE_2D_ARRAY,0,st,ye.width,ye.height,ye.depth,0,ct,ft,ye.data);else if(E.isData3DTexture)Lt?(Ot&&t.texStorage3D(i.TEXTURE_3D,Et,st,ye.width,ye.height,ye.depth),t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,ye.width,ye.height,ye.depth,ct,ft,ye.data)):t.texImage3D(i.TEXTURE_3D,0,st,ye.width,ye.height,ye.depth,0,ct,ft,ye.data);else if(E.isFramebufferTexture){if(Ot)if(Lt)t.texStorage2D(i.TEXTURE_2D,Et,st,ye.width,ye.height);else{let Pe=ye.width,V=ye.height;for(let Ie=0;Ie<Et;Ie++)t.texImage2D(i.TEXTURE_2D,Ie,st,Pe,V,0,ct,ft,null),Pe>>=1,V>>=1}}else if(xt.length>0&&Pt){Lt&&Ot&&t.texStorage2D(i.TEXTURE_2D,Et,st,xt[0].width,xt[0].height);for(let Pe=0,V=xt.length;Pe<V;Pe++)ze=xt[Pe],Lt?t.texSubImage2D(i.TEXTURE_2D,Pe,0,0,ct,ft,ze):t.texImage2D(i.TEXTURE_2D,Pe,st,ct,ft,ze);E.generateMipmaps=!1}else Lt?(Ot&&t.texStorage2D(i.TEXTURE_2D,Et,st,ye.width,ye.height),t.texSubImage2D(i.TEXTURE_2D,0,0,0,ct,ft,ye)):t.texImage2D(i.TEXTURE_2D,0,st,ct,ft,ye);w(E,Pt)&&b(_e),We.__version=me.version,E.onUpdate&&E.onUpdate(E)}P.__version=E.version}function Be(P,E,$){if(E.image.length!==6)return;let _e=ge(P,E),ue=E.source;t.bindTexture(i.TEXTURE_CUBE_MAP,P.__webglTexture,i.TEXTURE0+$);let me=n.get(ue);if(ue.version!==me.__version||_e===!0){t.activeTexture(i.TEXTURE0+$);let We=Wt.getPrimaries(Wt.workingColorSpace),Ue=E.colorSpace===Hn?null:Wt.getPrimaries(E.colorSpace),Ve=E.colorSpace===Hn||We===Ue?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Ve);let rt=E.isCompressedTexture||E.image[0].isCompressedTexture,Ke=E.image[0]&&E.image[0].isDataTexture,ye=[];for(let Pe=0;Pe<6;Pe++)!rt&&!Ke?ye[Pe]=M(E.image[Pe],!1,!0,s.maxCubemapSize):ye[Pe]=Ke?E.image[Pe].image:E.image[Pe],ye[Pe]=He(E,ye[Pe]);let Pt=ye[0],ct=x(Pt)||o,ft=r.convert(E.format,E.colorSpace),st=r.convert(E.type),ze=D(E.internalFormat,ft,st,E.colorSpace),xt=o&&E.isVideoTexture!==!0,Lt=me.__version===void 0||_e===!0,Ot=G(E,Pt,ct);ee(i.TEXTURE_CUBE_MAP,E,ct);let Et;if(rt){xt&&Lt&&t.texStorage2D(i.TEXTURE_CUBE_MAP,Ot,ze,Pt.width,Pt.height);for(let Pe=0;Pe<6;Pe++){Et=ye[Pe].mipmaps;for(let V=0;V<Et.length;V++){let Ie=Et[V];E.format!==pi?ft!==null?xt?t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V,0,0,Ie.width,Ie.height,ft,Ie.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V,ze,Ie.width,Ie.height,0,Ie.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):xt?t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V,0,0,Ie.width,Ie.height,ft,st,Ie.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V,ze,Ie.width,Ie.height,0,ft,st,Ie.data)}}}else{Et=E.mipmaps,xt&&Lt&&(Et.length>0&&Ot++,t.texStorage2D(i.TEXTURE_CUBE_MAP,Ot,ze,ye[0].width,ye[0].height));for(let Pe=0;Pe<6;Pe++)if(Ke){xt?t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,0,0,0,ye[Pe].width,ye[Pe].height,ft,st,ye[Pe].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,0,ze,ye[Pe].width,ye[Pe].height,0,ft,st,ye[Pe].data);for(let V=0;V<Et.length;V++){let Re=Et[V].image[Pe].image;xt?t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V+1,0,0,Re.width,Re.height,ft,st,Re.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V+1,ze,Re.width,Re.height,0,ft,st,Re.data)}}else{xt?t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,0,0,0,ft,st,ye[Pe]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,0,ze,ft,st,ye[Pe]);for(let V=0;V<Et.length;V++){let Ie=Et[V];xt?t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V+1,0,0,ft,st,Ie.image[Pe]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Pe,V+1,ze,ft,st,Ie.image[Pe])}}}w(E,ct)&&b(i.TEXTURE_CUBE_MAP),me.__version=ue.version,E.onUpdate&&E.onUpdate(E)}P.__version=E.version}function ke(P,E,$,_e,ue,me){let We=r.convert($.format,$.colorSpace),Ue=r.convert($.type),Ve=D($.internalFormat,We,Ue,$.colorSpace);if(!n.get(E).__hasExternalTextures){let Ke=Math.max(1,E.width>>me),ye=Math.max(1,E.height>>me);ue===i.TEXTURE_3D||ue===i.TEXTURE_2D_ARRAY?t.texImage3D(ue,me,Ve,Ke,ye,E.depth,0,We,Ue,null):t.texImage2D(ue,me,Ve,Ke,ye,0,We,Ue,null)}t.bindFramebuffer(i.FRAMEBUFFER,P),ae(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,_e,ue,n.get($).__webglTexture,0,Ae(E)):(ue===i.TEXTURE_2D||ue>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&ue<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,_e,ue,n.get($).__webglTexture,me),t.bindFramebuffer(i.FRAMEBUFFER,null)}function $e(P,E,$){if(i.bindRenderbuffer(i.RENDERBUFFER,P),E.depthBuffer&&!E.stencilBuffer){let _e=o===!0?i.DEPTH_COMPONENT24:i.DEPTH_COMPONENT16;if($||ae(E)){let ue=E.depthTexture;ue&&ue.isDepthTexture&&(ue.type===ji?_e=i.DEPTH_COMPONENT32F:ue.type===Qi&&(_e=i.DEPTH_COMPONENT24));let me=Ae(E);ae(E)?l.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,me,_e,E.width,E.height):i.renderbufferStorageMultisample(i.RENDERBUFFER,me,_e,E.width,E.height)}else i.renderbufferStorage(i.RENDERBUFFER,_e,E.width,E.height);i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.RENDERBUFFER,P)}else if(E.depthBuffer&&E.stencilBuffer){let _e=Ae(E);$&&ae(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,_e,i.DEPTH24_STENCIL8,E.width,E.height):ae(E)?l.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,_e,i.DEPTH24_STENCIL8,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,i.DEPTH_STENCIL,E.width,E.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.RENDERBUFFER,P)}else{let _e=E.isWebGLMultipleRenderTargets===!0?E.texture:[E.texture];for(let ue=0;ue<_e.length;ue++){let me=_e[ue],We=r.convert(me.format,me.colorSpace),Ue=r.convert(me.type),Ve=D(me.internalFormat,We,Ue,me.colorSpace),rt=Ae(E);$&&ae(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,rt,Ve,E.width,E.height):ae(E)?l.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,rt,Ve,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,Ve,E.width,E.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function ut(P,E){if(E&&E.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(t.bindFramebuffer(i.FRAMEBUFFER,P),!(E.depthTexture&&E.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");(!n.get(E.depthTexture).__webglTexture||E.depthTexture.image.width!==E.width||E.depthTexture.image.height!==E.height)&&(E.depthTexture.image.width=E.width,E.depthTexture.image.height=E.height,E.depthTexture.needsUpdate=!0),se(E.depthTexture,0);let _e=n.get(E.depthTexture).__webglTexture,ue=Ae(E);if(E.depthTexture.format===Es)ae(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,_e,0,ue):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,_e,0);else if(E.depthTexture.format===gr)ae(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,_e,0,ue):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,_e,0);else throw new Error("Unknown depthTexture format")}function Je(P){let E=n.get(P),$=P.isWebGLCubeRenderTarget===!0;if(P.depthTexture&&!E.__autoAllocateDepthBuffer){if($)throw new Error("target.depthTexture not supported in Cube render targets");ut(E.__webglFramebuffer,P)}else if($){E.__webglDepthbuffer=[];for(let _e=0;_e<6;_e++)t.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer[_e]),E.__webglDepthbuffer[_e]=i.createRenderbuffer(),$e(E.__webglDepthbuffer[_e],P,!1)}else t.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer),E.__webglDepthbuffer=i.createRenderbuffer(),$e(E.__webglDepthbuffer,P,!1);t.bindFramebuffer(i.FRAMEBUFFER,null)}function nt(P,E,$){let _e=n.get(P);E!==void 0&&ke(_e.__webglFramebuffer,P,P.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),$!==void 0&&Je(P)}function k(P){let E=P.texture,$=n.get(P),_e=n.get(E);P.addEventListener("dispose",J),P.isWebGLMultipleRenderTargets!==!0&&(_e.__webglTexture===void 0&&(_e.__webglTexture=i.createTexture()),_e.__version=E.version,a.memory.textures++);let ue=P.isWebGLCubeRenderTarget===!0,me=P.isWebGLMultipleRenderTargets===!0,We=x(P)||o;if(ue){$.__webglFramebuffer=[];for(let Ue=0;Ue<6;Ue++)if(o&&E.mipmaps&&E.mipmaps.length>0){$.__webglFramebuffer[Ue]=[];for(let Ve=0;Ve<E.mipmaps.length;Ve++)$.__webglFramebuffer[Ue][Ve]=i.createFramebuffer()}else $.__webglFramebuffer[Ue]=i.createFramebuffer()}else{if(o&&E.mipmaps&&E.mipmaps.length>0){$.__webglFramebuffer=[];for(let Ue=0;Ue<E.mipmaps.length;Ue++)$.__webglFramebuffer[Ue]=i.createFramebuffer()}else $.__webglFramebuffer=i.createFramebuffer();if(me)if(s.drawBuffers){let Ue=P.texture;for(let Ve=0,rt=Ue.length;Ve<rt;Ve++){let Ke=n.get(Ue[Ve]);Ke.__webglTexture===void 0&&(Ke.__webglTexture=i.createTexture(),a.memory.textures++)}}else console.warn("THREE.WebGLRenderer: WebGLMultipleRenderTargets can only be used with WebGL2 or WEBGL_draw_buffers extension.");if(o&&P.samples>0&&ae(P)===!1){let Ue=me?E:[E];$.__webglMultisampledFramebuffer=i.createFramebuffer(),$.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,$.__webglMultisampledFramebuffer);for(let Ve=0;Ve<Ue.length;Ve++){let rt=Ue[Ve];$.__webglColorRenderbuffer[Ve]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,$.__webglColorRenderbuffer[Ve]);let Ke=r.convert(rt.format,rt.colorSpace),ye=r.convert(rt.type),Pt=D(rt.internalFormat,Ke,ye,rt.colorSpace,P.isXRRenderTarget===!0),ct=Ae(P);i.renderbufferStorageMultisample(i.RENDERBUFFER,ct,Pt,P.width,P.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Ve,i.RENDERBUFFER,$.__webglColorRenderbuffer[Ve])}i.bindRenderbuffer(i.RENDERBUFFER,null),P.depthBuffer&&($.__webglDepthRenderbuffer=i.createRenderbuffer(),$e($.__webglDepthRenderbuffer,P,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(ue){t.bindTexture(i.TEXTURE_CUBE_MAP,_e.__webglTexture),ee(i.TEXTURE_CUBE_MAP,E,We);for(let Ue=0;Ue<6;Ue++)if(o&&E.mipmaps&&E.mipmaps.length>0)for(let Ve=0;Ve<E.mipmaps.length;Ve++)ke($.__webglFramebuffer[Ue][Ve],P,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Ue,Ve);else ke($.__webglFramebuffer[Ue],P,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Ue,0);w(E,We)&&b(i.TEXTURE_CUBE_MAP),t.unbindTexture()}else if(me){let Ue=P.texture;for(let Ve=0,rt=Ue.length;Ve<rt;Ve++){let Ke=Ue[Ve],ye=n.get(Ke);t.bindTexture(i.TEXTURE_2D,ye.__webglTexture),ee(i.TEXTURE_2D,Ke,We),ke($.__webglFramebuffer,P,Ke,i.COLOR_ATTACHMENT0+Ve,i.TEXTURE_2D,0),w(Ke,We)&&b(i.TEXTURE_2D)}t.unbindTexture()}else{let Ue=i.TEXTURE_2D;if((P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(o?Ue=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY:console.error("THREE.WebGLTextures: THREE.Data3DTexture and THREE.DataArrayTexture only supported with WebGL2.")),t.bindTexture(Ue,_e.__webglTexture),ee(Ue,E,We),o&&E.mipmaps&&E.mipmaps.length>0)for(let Ve=0;Ve<E.mipmaps.length;Ve++)ke($.__webglFramebuffer[Ve],P,E,i.COLOR_ATTACHMENT0,Ue,Ve);else ke($.__webglFramebuffer,P,E,i.COLOR_ATTACHMENT0,Ue,0);w(E,We)&&b(Ue),t.unbindTexture()}P.depthBuffer&&Je(P)}function Ce(P){let E=x(P)||o,$=P.isWebGLMultipleRenderTargets===!0?P.texture:[P.texture];for(let _e=0,ue=$.length;_e<ue;_e++){let me=$[_e];if(w(me,E)){let We=P.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:i.TEXTURE_2D,Ue=n.get(me).__webglTexture;t.bindTexture(We,Ue),b(We),t.unbindTexture()}}}function oe(P){if(o&&P.samples>0&&ae(P)===!1){let E=P.isWebGLMultipleRenderTargets?P.texture:[P.texture],$=P.width,_e=P.height,ue=i.COLOR_BUFFER_BIT,me=[],We=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,Ue=n.get(P),Ve=P.isWebGLMultipleRenderTargets===!0;if(Ve)for(let rt=0;rt<E.length;rt++)t.bindFramebuffer(i.FRAMEBUFFER,Ue.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+rt,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,Ue.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+rt,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,Ue.__webglMultisampledFramebuffer),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,Ue.__webglFramebuffer);for(let rt=0;rt<E.length;rt++){me.push(i.COLOR_ATTACHMENT0+rt),P.depthBuffer&&me.push(We);let Ke=Ue.__ignoreDepthValues!==void 0?Ue.__ignoreDepthValues:!1;if(Ke===!1&&(P.depthBuffer&&(ue|=i.DEPTH_BUFFER_BIT),P.stencilBuffer&&(ue|=i.STENCIL_BUFFER_BIT)),Ve&&i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,Ue.__webglColorRenderbuffer[rt]),Ke===!0&&(i.invalidateFramebuffer(i.READ_FRAMEBUFFER,[We]),i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[We])),Ve){let ye=n.get(E[rt]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,ye,0)}i.blitFramebuffer(0,0,$,_e,0,0,$,_e,ue,i.NEAREST),c&&i.invalidateFramebuffer(i.READ_FRAMEBUFFER,me)}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Ve)for(let rt=0;rt<E.length;rt++){t.bindFramebuffer(i.FRAMEBUFFER,Ue.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+rt,i.RENDERBUFFER,Ue.__webglColorRenderbuffer[rt]);let Ke=n.get(E[rt]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,Ue.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+rt,i.TEXTURE_2D,Ke,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,Ue.__webglMultisampledFramebuffer)}}function Ae(P){return Math.min(s.maxSamples,P.samples)}function ae(P){let E=n.get(P);return o&&P.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&E.__useRenderToTexture!==!1}function je(P){let E=a.render.frame;h.get(P)!==E&&(h.set(P,E),P.update())}function He(P,E){let $=P.colorSpace,_e=P.format,ue=P.type;return P.isCompressedTexture===!0||P.isVideoTexture===!0||P.format===oc||$!==Bi&&$!==Hn&&(Wt.getTransfer($)===Zt?o===!1?e.has("EXT_sRGB")===!0&&_e===pi?(P.format=oc,P.minFilter=ti,P.generateMipmaps=!1):E=va.sRGBToLinear(E):(_e!==pi||ue!==ns)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",$)),E}this.allocateTextureUnit=X,this.resetTextureUnits=be,this.setTexture2D=se,this.setTexture2DArray=de,this.setTexture3D=re,this.setTextureCube=j,this.rebindTextures=nt,this.setupRenderTarget=k,this.updateRenderTargetMipmap=Ce,this.updateMultisampleRenderTarget=oe,this.setupDepthRenderbuffer=Je,this.setupFrameBufferTexture=ke,this.useMultisampledRTT=ae}function Vv(i,e,t){let n=t.isWebGL2;function s(r,a=Hn){let o,l=Wt.getTransfer(a);if(r===ns)return i.UNSIGNED_BYTE;if(r===Nf)return i.UNSIGNED_SHORT_4_4_4_4;if(r===Ff)return i.UNSIGNED_SHORT_5_5_5_1;if(r===Ep)return i.BYTE;if(r===wp)return i.SHORT;if(r===$c)return i.UNSIGNED_SHORT;if(r===Df)return i.INT;if(r===Qi)return i.UNSIGNED_INT;if(r===ji)return i.FLOAT;if(r===eo)return n?i.HALF_FLOAT:(o=e.get("OES_texture_half_float"),o!==null?o.HALF_FLOAT_OES:null);if(r===Tp)return i.ALPHA;if(r===pi)return i.RGBA;if(r===Ap)return i.LUMINANCE;if(r===Rp)return i.LUMINANCE_ALPHA;if(r===Es)return i.DEPTH_COMPONENT;if(r===gr)return i.DEPTH_STENCIL;if(r===oc)return o=e.get("EXT_sRGB"),o!==null?o.SRGB_ALPHA_EXT:null;if(r===Cp)return i.RED;if(r===Of)return i.RED_INTEGER;if(r===Pp)return i.RG;if(r===Bf)return i.RG_INTEGER;if(r===zf)return i.RGBA_INTEGER;if(r===bl||r===Sl||r===El||r===wl)if(l===Zt)if(o=e.get("WEBGL_compressed_texture_s3tc_srgb"),o!==null){if(r===bl)return o.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(r===Sl)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(r===El)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(r===wl)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(o=e.get("WEBGL_compressed_texture_s3tc"),o!==null){if(r===bl)return o.COMPRESSED_RGB_S3TC_DXT1_EXT;if(r===Sl)return o.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(r===El)return o.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(r===wl)return o.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(r===iu||r===su||r===ru||r===ou)if(o=e.get("WEBGL_compressed_texture_pvrtc"),o!==null){if(r===iu)return o.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(r===su)return o.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(r===ru)return o.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(r===ou)return o.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(r===Hf)return o=e.get("WEBGL_compressed_texture_etc1"),o!==null?o.COMPRESSED_RGB_ETC1_WEBGL:null;if(r===au||r===lu)if(o=e.get("WEBGL_compressed_texture_etc"),o!==null){if(r===au)return l===Zt?o.COMPRESSED_SRGB8_ETC2:o.COMPRESSED_RGB8_ETC2;if(r===lu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:o.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(r===cu||r===hu||r===uu||r===fu||r===du||r===pu||r===mu||r===gu||r===xu||r===vu||r===_u||r===yu||r===Mu||r===bu)if(o=e.get("WEBGL_compressed_texture_astc"),o!==null){if(r===cu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:o.COMPRESSED_RGBA_ASTC_4x4_KHR;if(r===hu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:o.COMPRESSED_RGBA_ASTC_5x4_KHR;if(r===uu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:o.COMPRESSED_RGBA_ASTC_5x5_KHR;if(r===fu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:o.COMPRESSED_RGBA_ASTC_6x5_KHR;if(r===du)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:o.COMPRESSED_RGBA_ASTC_6x6_KHR;if(r===pu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:o.COMPRESSED_RGBA_ASTC_8x5_KHR;if(r===mu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:o.COMPRESSED_RGBA_ASTC_8x6_KHR;if(r===gu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:o.COMPRESSED_RGBA_ASTC_8x8_KHR;if(r===xu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:o.COMPRESSED_RGBA_ASTC_10x5_KHR;if(r===vu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:o.COMPRESSED_RGBA_ASTC_10x6_KHR;if(r===_u)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:o.COMPRESSED_RGBA_ASTC_10x8_KHR;if(r===yu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:o.COMPRESSED_RGBA_ASTC_10x10_KHR;if(r===Mu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:o.COMPRESSED_RGBA_ASTC_12x10_KHR;if(r===bu)return l===Zt?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:o.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(r===Tl||r===Su||r===Eu)if(o=e.get("EXT_texture_compression_bptc"),o!==null){if(r===Tl)return l===Zt?o.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:o.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(r===Su)return o.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(r===Eu)return o.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(r===Ip||r===wu||r===Tu||r===Au)if(o=e.get("EXT_texture_compression_rgtc"),o!==null){if(r===Tl)return o.COMPRESSED_RED_RGTC1_EXT;if(r===wu)return o.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(r===Tu)return o.COMPRESSED_RED_GREEN_RGTC2_EXT;if(r===Au)return o.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return r===Ss?n?i.UNSIGNED_INT_24_8:(o=e.get("WEBGL_depth_texture"),o!==null?o.UNSIGNED_INT_24_8_WEBGL:null):i[r]!==void 0?i[r]:null}return{convert:s}}var yc=class extends An{constructor(e=[]){super(),this.isArrayCamera=!0,this.cameras=e}},Yn=class extends Cn{constructor(){super(),this.isGroup=!0,this.type="Group"}},Gv={type:"move"},Jr=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Yn,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Yn,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new F,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new F),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Yn,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new F,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new F),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let s=null,r=null,a=null,o=this._targetRay,l=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){a=!0;for(let M of e.hand.values()){let x=t.getJointPose(M,n),m=this._getHandJoint(c,M);x!==null&&(m.matrix.fromArray(x.transform.matrix),m.matrix.decompose(m.position,m.rotation,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=x.radius),m.visible=x!==null}let h=c.joints["index-finger-tip"],f=c.joints["thumb-tip"],d=h.position.distanceTo(f.position),g=.02,v=.005;c.inputState.pinching&&d>g+v?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&d<=g-v&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else l!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.rotation,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1));o!==null&&(s=t.getPose(e.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(Gv)))}return o!==null&&(o.visible=s!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=a!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new Yn;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},Mc=class extends rs{constructor(e,t){super();let n=this,s=null,r=1,a=null,o="local-floor",l=1,c=null,h=null,f=null,d=null,g=null,v=null,M=t.getContextAttributes(),x=null,m=null,w=[],b=[],D=new Me,G=null,O=new An;O.layers.enable(1),O.viewport=new Kt;let H=new An;H.layers.enable(2),H.viewport=new Kt;let J=[O,H],R=new yc;R.layers.enable(1),R.layers.enable(2);let N=null,Y=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(ee){let ge=w[ee];return ge===void 0&&(ge=new Jr,w[ee]=ge),ge.getTargetRaySpace()},this.getControllerGrip=function(ee){let ge=w[ee];return ge===void 0&&(ge=new Jr,w[ee]=ge),ge.getGripSpace()},this.getHand=function(ee){let ge=w[ee];return ge===void 0&&(ge=new Jr,w[ee]=ge),ge.getHandSpace()};function le(ee){let ge=b.indexOf(ee.inputSource);if(ge===-1)return;let Ne=w[ge];Ne!==void 0&&(Ne.update(ee.inputSource,ee.frame,c||a),Ne.dispatchEvent({type:ee.type,data:ee.inputSource}))}function be(){s.removeEventListener("select",le),s.removeEventListener("selectstart",le),s.removeEventListener("selectend",le),s.removeEventListener("squeeze",le),s.removeEventListener("squeezestart",le),s.removeEventListener("squeezeend",le),s.removeEventListener("end",be),s.removeEventListener("inputsourceschange",X);for(let ee=0;ee<w.length;ee++){let ge=b[ee];ge!==null&&(b[ee]=null,w[ee].disconnect(ge))}N=null,Y=null,e.setRenderTarget(x),g=null,d=null,f=null,s=null,m=null,Ee.stop(),n.isPresenting=!1,e.setPixelRatio(G),e.setSize(D.width,D.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(ee){r=ee,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(ee){o=ee,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||a},this.setReferenceSpace=function(ee){c=ee},this.getBaseLayer=function(){return d!==null?d:g},this.getBinding=function(){return f},this.getFrame=function(){return v},this.getSession=function(){return s},this.setSession=async function(ee){if(s=ee,s!==null){if(x=e.getRenderTarget(),s.addEventListener("select",le),s.addEventListener("selectstart",le),s.addEventListener("selectend",le),s.addEventListener("squeeze",le),s.addEventListener("squeezestart",le),s.addEventListener("squeezeend",le),s.addEventListener("end",be),s.addEventListener("inputsourceschange",X),M.xrCompatible!==!0&&await t.makeXRCompatible(),G=e.getPixelRatio(),e.getSize(D),s.renderState.layers===void 0||e.capabilities.isWebGL2===!1){let ge={antialias:s.renderState.layers===void 0?M.antialias:!0,alpha:!0,depth:M.depth,stencil:M.stencil,framebufferScaleFactor:r};g=new XRWebGLLayer(s,t,ge),s.updateRenderState({baseLayer:g}),e.setPixelRatio(1),e.setSize(g.framebufferWidth,g.framebufferHeight,!1),m=new zi(g.framebufferWidth,g.framebufferHeight,{format:pi,type:ns,colorSpace:e.outputColorSpace,stencilBuffer:M.stencil})}else{let ge=null,Ne=null,Be=null;M.depth&&(Be=M.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,ge=M.stencil?gr:Es,Ne=M.stencil?Ss:Qi);let ke={colorFormat:t.RGBA8,depthFormat:Be,scaleFactor:r};f=new XRWebGLBinding(s,t),d=f.createProjectionLayer(ke),s.updateRenderState({layers:[d]}),e.setPixelRatio(1),e.setSize(d.textureWidth,d.textureHeight,!1),m=new zi(d.textureWidth,d.textureHeight,{format:pi,type:ns,depthTexture:new Ta(d.textureWidth,d.textureHeight,Ne,void 0,void 0,void 0,void 0,void 0,void 0,ge),stencilBuffer:M.stencil,colorSpace:e.outputColorSpace,samples:M.antialias?4:0});let $e=e.properties.get(m);$e.__ignoreDepthValues=d.ignoreDepthValues}m.isXRRenderTarget=!0,this.setFoveation(l),c=null,a=await s.requestReferenceSpace(o),Ee.setContext(s),Ee.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode};function X(ee){for(let ge=0;ge<ee.removed.length;ge++){let Ne=ee.removed[ge],Be=b.indexOf(Ne);Be>=0&&(b[Be]=null,w[Be].disconnect(Ne))}for(let ge=0;ge<ee.added.length;ge++){let Ne=ee.added[ge],Be=b.indexOf(Ne);if(Be===-1){for(let $e=0;$e<w.length;$e++)if($e>=b.length){b.push(Ne),Be=$e;break}else if(b[$e]===null){b[$e]=Ne,Be=$e;break}if(Be===-1)break}let ke=w[Be];ke&&ke.connect(Ne)}}let K=new F,se=new F;function de(ee,ge,Ne){K.setFromMatrixPosition(ge.matrixWorld),se.setFromMatrixPosition(Ne.matrixWorld);let Be=K.distanceTo(se),ke=ge.projectionMatrix.elements,$e=Ne.projectionMatrix.elements,ut=ke[14]/(ke[10]-1),Je=ke[14]/(ke[10]+1),nt=(ke[9]+1)/ke[5],k=(ke[9]-1)/ke[5],Ce=(ke[8]-1)/ke[0],oe=($e[8]+1)/$e[0],Ae=ut*Ce,ae=ut*oe,je=Be/(-Ce+oe),He=je*-Ce;ge.matrixWorld.decompose(ee.position,ee.quaternion,ee.scale),ee.translateX(He),ee.translateZ(je),ee.matrixWorld.compose(ee.position,ee.quaternion,ee.scale),ee.matrixWorldInverse.copy(ee.matrixWorld).invert();let P=ut+je,E=Je+je,$=Ae-He,_e=ae+(Be-He),ue=nt*Je/E*P,me=k*Je/E*P;ee.projectionMatrix.makePerspective($,_e,ue,me,P,E),ee.projectionMatrixInverse.copy(ee.projectionMatrix).invert()}function re(ee,ge){ge===null?ee.matrixWorld.copy(ee.matrix):ee.matrixWorld.multiplyMatrices(ge.matrixWorld,ee.matrix),ee.matrixWorldInverse.copy(ee.matrixWorld).invert()}this.updateCamera=function(ee){if(s===null)return;R.near=H.near=O.near=ee.near,R.far=H.far=O.far=ee.far,(N!==R.near||Y!==R.far)&&(s.updateRenderState({depthNear:R.near,depthFar:R.far}),N=R.near,Y=R.far);let ge=ee.parent,Ne=R.cameras;re(R,ge);for(let Be=0;Be<Ne.length;Be++)re(Ne[Be],ge);Ne.length===2?de(R,O,H):R.projectionMatrix.copy(O.projectionMatrix),j(ee,R,ge)};function j(ee,ge,Ne){Ne===null?ee.matrix.copy(ge.matrixWorld):(ee.matrix.copy(Ne.matrixWorld),ee.matrix.invert(),ee.matrix.multiply(ge.matrixWorld)),ee.matrix.decompose(ee.position,ee.quaternion,ee.scale),ee.updateMatrixWorld(!0),ee.projectionMatrix.copy(ge.projectionMatrix),ee.projectionMatrixInverse.copy(ge.projectionMatrixInverse),ee.isPerspectiveCamera&&(ee.fov=to*2*Math.atan(1/ee.projectionMatrix.elements[5]),ee.zoom=1)}this.getCamera=function(){return R},this.getFoveation=function(){if(!(d===null&&g===null))return l},this.setFoveation=function(ee){l=ee,d!==null&&(d.fixedFoveation=ee),g!==null&&g.fixedFoveation!==void 0&&(g.fixedFoveation=ee)};let ve=null;function he(ee,ge){if(h=ge.getViewerPose(c||a),v=ge,h!==null){let Ne=h.views;g!==null&&(e.setRenderTargetFramebuffer(m,g.framebuffer),e.setRenderTarget(m));let Be=!1;Ne.length!==R.cameras.length&&(R.cameras.length=0,Be=!0);for(let ke=0;ke<Ne.length;ke++){let $e=Ne[ke],ut=null;if(g!==null)ut=g.getViewport($e);else{let nt=f.getViewSubImage(d,$e);ut=nt.viewport,ke===0&&(e.setRenderTargetTextures(m,nt.colorTexture,d.ignoreDepthValues?void 0:nt.depthStencilTexture),e.setRenderTarget(m))}let Je=J[ke];Je===void 0&&(Je=new An,Je.layers.enable(ke),Je.viewport=new Kt,J[ke]=Je),Je.matrix.fromArray($e.transform.matrix),Je.matrix.decompose(Je.position,Je.quaternion,Je.scale),Je.projectionMatrix.fromArray($e.projectionMatrix),Je.projectionMatrixInverse.copy(Je.projectionMatrix).invert(),Je.viewport.set(ut.x,ut.y,ut.width,ut.height),ke===0&&(R.matrix.copy(Je.matrix),R.matrix.decompose(R.position,R.quaternion,R.scale)),Be===!0&&R.cameras.push(Je)}}for(let Ne=0;Ne<w.length;Ne++){let Be=b[Ne],ke=w[Ne];Be!==null&&ke!==void 0&&ke.update(Be,ge,c||a)}ve&&ve(ee,ge),ge.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ge}),v=null}let Ee=new qf;Ee.setAnimationLoop(he),this.setAnimationLoop=function(ee){ve=ee},this.dispose=function(){}}};function Wv(i,e){function t(x,m){x.matrixAutoUpdate===!0&&x.updateMatrix(),m.value.copy(x.matrix)}function n(x,m){m.color.getRGB(x.fogColor.value,Xf(i)),m.isFog?(x.fogNear.value=m.near,x.fogFar.value=m.far):m.isFogExp2&&(x.fogDensity.value=m.density)}function s(x,m,w,b,D){m.isMeshBasicMaterial||m.isMeshLambertMaterial?r(x,m):m.isMeshToonMaterial?(r(x,m),f(x,m)):m.isMeshPhongMaterial?(r(x,m),h(x,m)):m.isMeshStandardMaterial?(r(x,m),d(x,m),m.isMeshPhysicalMaterial&&g(x,m,D)):m.isMeshMatcapMaterial?(r(x,m),v(x,m)):m.isMeshDepthMaterial?r(x,m):m.isMeshDistanceMaterial?(r(x,m),M(x,m)):m.isMeshNormalMaterial?r(x,m):m.isLineBasicMaterial?(a(x,m),m.isLineDashedMaterial&&o(x,m)):m.isPointsMaterial?l(x,m,w,b):m.isSpriteMaterial?c(x,m):m.isShadowMaterial?(x.color.value.copy(m.color),x.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function r(x,m){x.opacity.value=m.opacity,m.color&&x.diffuse.value.copy(m.color),m.emissive&&x.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(x.map.value=m.map,t(m.map,x.mapTransform)),m.alphaMap&&(x.alphaMap.value=m.alphaMap,t(m.alphaMap,x.alphaMapTransform)),m.bumpMap&&(x.bumpMap.value=m.bumpMap,t(m.bumpMap,x.bumpMapTransform),x.bumpScale.value=m.bumpScale,m.side===Rn&&(x.bumpScale.value*=-1)),m.normalMap&&(x.normalMap.value=m.normalMap,t(m.normalMap,x.normalMapTransform),x.normalScale.value.copy(m.normalScale),m.side===Rn&&x.normalScale.value.negate()),m.displacementMap&&(x.displacementMap.value=m.displacementMap,t(m.displacementMap,x.displacementMapTransform),x.displacementScale.value=m.displacementScale,x.displacementBias.value=m.displacementBias),m.emissiveMap&&(x.emissiveMap.value=m.emissiveMap,t(m.emissiveMap,x.emissiveMapTransform)),m.specularMap&&(x.specularMap.value=m.specularMap,t(m.specularMap,x.specularMapTransform)),m.alphaTest>0&&(x.alphaTest.value=m.alphaTest);let w=e.get(m).envMap;if(w&&(x.envMap.value=w,x.flipEnvMap.value=w.isCubeTexture&&w.isRenderTargetTexture===!1?-1:1,x.reflectivity.value=m.reflectivity,x.ior.value=m.ior,x.refractionRatio.value=m.refractionRatio),m.lightMap){x.lightMap.value=m.lightMap;let b=i._useLegacyLights===!0?Math.PI:1;x.lightMapIntensity.value=m.lightMapIntensity*b,t(m.lightMap,x.lightMapTransform)}m.aoMap&&(x.aoMap.value=m.aoMap,x.aoMapIntensity.value=m.aoMapIntensity,t(m.aoMap,x.aoMapTransform))}function a(x,m){x.diffuse.value.copy(m.color),x.opacity.value=m.opacity,m.map&&(x.map.value=m.map,t(m.map,x.mapTransform))}function o(x,m){x.dashSize.value=m.dashSize,x.totalSize.value=m.dashSize+m.gapSize,x.scale.value=m.scale}function l(x,m,w,b){x.diffuse.value.copy(m.color),x.opacity.value=m.opacity,x.size.value=m.size*w,x.scale.value=b*.5,m.map&&(x.map.value=m.map,t(m.map,x.uvTransform)),m.alphaMap&&(x.alphaMap.value=m.alphaMap,t(m.alphaMap,x.alphaMapTransform)),m.alphaTest>0&&(x.alphaTest.value=m.alphaTest)}function c(x,m){x.diffuse.value.copy(m.color),x.opacity.value=m.opacity,x.rotation.value=m.rotation,m.map&&(x.map.value=m.map,t(m.map,x.mapTransform)),m.alphaMap&&(x.alphaMap.value=m.alphaMap,t(m.alphaMap,x.alphaMapTransform)),m.alphaTest>0&&(x.alphaTest.value=m.alphaTest)}function h(x,m){x.specular.value.copy(m.specular),x.shininess.value=Math.max(m.shininess,1e-4)}function f(x,m){m.gradientMap&&(x.gradientMap.value=m.gradientMap)}function d(x,m){x.metalness.value=m.metalness,m.metalnessMap&&(x.metalnessMap.value=m.metalnessMap,t(m.metalnessMap,x.metalnessMapTransform)),x.roughness.value=m.roughness,m.roughnessMap&&(x.roughnessMap.value=m.roughnessMap,t(m.roughnessMap,x.roughnessMapTransform)),e.get(m).envMap&&(x.envMapIntensity.value=m.envMapIntensity)}function g(x,m,w){x.ior.value=m.ior,m.sheen>0&&(x.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),x.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(x.sheenColorMap.value=m.sheenColorMap,t(m.sheenColorMap,x.sheenColorMapTransform)),m.sheenRoughnessMap&&(x.sheenRoughnessMap.value=m.sheenRoughnessMap,t(m.sheenRoughnessMap,x.sheenRoughnessMapTransform))),m.clearcoat>0&&(x.clearcoat.value=m.clearcoat,x.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(x.clearcoatMap.value=m.clearcoatMap,t(m.clearcoatMap,x.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(x.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,t(m.clearcoatRoughnessMap,x.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(x.clearcoatNormalMap.value=m.clearcoatNormalMap,t(m.clearcoatNormalMap,x.clearcoatNormalMapTransform),x.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===Rn&&x.clearcoatNormalScale.value.negate())),m.iridescence>0&&(x.iridescence.value=m.iridescence,x.iridescenceIOR.value=m.iridescenceIOR,x.iridescenceThicknessMinimum.value=m.iridescenceThicknessRange[0],x.iridescenceThicknessMaximum.value=m.iridescenceThicknessRange[1],m.iridescenceMap&&(x.iridescenceMap.value=m.iridescenceMap,t(m.iridescenceMap,x.iridescenceMapTransform)),m.iridescenceThicknessMap&&(x.iridescenceThicknessMap.value=m.iridescenceThicknessMap,t(m.iridescenceThicknessMap,x.iridescenceThicknessMapTransform))),m.transmission>0&&(x.transmission.value=m.transmission,x.transmissionSamplerMap.value=w.texture,x.transmissionSamplerSize.value.set(w.width,w.height),m.transmissionMap&&(x.transmissionMap.value=m.transmissionMap,t(m.transmissionMap,x.transmissionMapTransform)),x.thickness.value=m.thickness,m.thicknessMap&&(x.thicknessMap.value=m.thicknessMap,t(m.thicknessMap,x.thicknessMapTransform)),x.attenuationDistance.value=m.attenuationDistance,x.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(x.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(x.anisotropyMap.value=m.anisotropyMap,t(m.anisotropyMap,x.anisotropyMapTransform))),x.specularIntensity.value=m.specularIntensity,x.specularColor.value.copy(m.specularColor),m.specularColorMap&&(x.specularColorMap.value=m.specularColorMap,t(m.specularColorMap,x.specularColorMapTransform)),m.specularIntensityMap&&(x.specularIntensityMap.value=m.specularIntensityMap,t(m.specularIntensityMap,x.specularIntensityMapTransform))}function v(x,m){m.matcap&&(x.matcap.value=m.matcap)}function M(x,m){let w=e.get(m).light;x.referencePosition.value.setFromMatrixPosition(w.matrixWorld),x.nearDistance.value=w.shadow.camera.near,x.farDistance.value=w.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function Xv(i,e,t,n){let s={},r={},a=[],o=t.isWebGL2?i.getParameter(i.MAX_UNIFORM_BUFFER_BINDINGS):0;function l(w,b){let D=b.program;n.uniformBlockBinding(w,D)}function c(w,b){let D=s[w.id];D===void 0&&(v(w),D=h(w),s[w.id]=D,w.addEventListener("dispose",x));let G=b.program;n.updateUBOMapping(w,G);let O=e.render.frame;r[w.id]!==O&&(d(w),r[w.id]=O)}function h(w){let b=f();w.__bindingPointIndex=b;let D=i.createBuffer(),G=w.__size,O=w.usage;return i.bindBuffer(i.UNIFORM_BUFFER,D),i.bufferData(i.UNIFORM_BUFFER,G,O),i.bindBuffer(i.UNIFORM_BUFFER,null),i.bindBufferBase(i.UNIFORM_BUFFER,b,D),D}function f(){for(let w=0;w<o;w++)if(a.indexOf(w)===-1)return a.push(w),w;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function d(w){let b=s[w.id],D=w.uniforms,G=w.__cache;i.bindBuffer(i.UNIFORM_BUFFER,b);for(let O=0,H=D.length;O<H;O++){let J=Array.isArray(D[O])?D[O]:[D[O]];for(let R=0,N=J.length;R<N;R++){let Y=J[R];if(g(Y,O,R,G)===!0){let le=Y.__offset,be=Array.isArray(Y.value)?Y.value:[Y.value],X=0;for(let K=0;K<be.length;K++){let se=be[K],de=M(se);typeof se=="number"||typeof se=="boolean"?(Y.__data[0]=se,i.bufferSubData(i.UNIFORM_BUFFER,le+X,Y.__data)):se.isMatrix3?(Y.__data[0]=se.elements[0],Y.__data[1]=se.elements[1],Y.__data[2]=se.elements[2],Y.__data[3]=0,Y.__data[4]=se.elements[3],Y.__data[5]=se.elements[4],Y.__data[6]=se.elements[5],Y.__data[7]=0,Y.__data[8]=se.elements[6],Y.__data[9]=se.elements[7],Y.__data[10]=se.elements[8],Y.__data[11]=0):(se.toArray(Y.__data,X),X+=de.storage/Float32Array.BYTES_PER_ELEMENT)}i.bufferSubData(i.UNIFORM_BUFFER,le,Y.__data)}}}i.bindBuffer(i.UNIFORM_BUFFER,null)}function g(w,b,D,G){let O=w.value,H=b+"_"+D;if(G[H]===void 0)return typeof O=="number"||typeof O=="boolean"?G[H]=O:G[H]=O.clone(),!0;{let J=G[H];if(typeof O=="number"||typeof O=="boolean"){if(J!==O)return G[H]=O,!0}else if(J.equals(O)===!1)return J.copy(O),!0}return!1}function v(w){let b=w.uniforms,D=0,G=16;for(let H=0,J=b.length;H<J;H++){let R=Array.isArray(b[H])?b[H]:[b[H]];for(let N=0,Y=R.length;N<Y;N++){let le=R[N],be=Array.isArray(le.value)?le.value:[le.value];for(let X=0,K=be.length;X<K;X++){let se=be[X],de=M(se),re=D%G;re!==0&&G-re<de.boundary&&(D+=G-re),le.__data=new Float32Array(de.storage/Float32Array.BYTES_PER_ELEMENT),le.__offset=D,D+=de.storage}}}let O=D%G;return O>0&&(D+=G-O),w.__size=D,w.__cache={},this}function M(w){let b={boundary:0,storage:0};return typeof w=="number"||typeof w=="boolean"?(b.boundary=4,b.storage=4):w.isVector2?(b.boundary=8,b.storage=8):w.isVector3||w.isColor?(b.boundary=16,b.storage=12):w.isVector4?(b.boundary=16,b.storage=16):w.isMatrix3?(b.boundary=48,b.storage=48):w.isMatrix4?(b.boundary=64,b.storage=64):w.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",w),b}function x(w){let b=w.target;b.removeEventListener("dispose",x);let D=a.indexOf(b.__bindingPointIndex);a.splice(D,1),i.deleteBuffer(s[b.id]),delete s[b.id],delete r[b.id]}function m(){for(let w in s)i.deleteBuffer(s[w]);a=[],s={},r={}}return{bind:l,update:c,dispose:m}}var oo=class{constructor(e={}){let{canvas:t=tm(),context:n=null,depth:s=!0,stencil:r=!0,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:f=!1}=e;this.isWebGLRenderer=!0;let d;n!==null?d=n.getContextAttributes().alpha:d=a;let g=new Uint32Array(4),v=new Int32Array(4),M=null,x=null,m=[],w=[];this.domElement=t,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this._outputColorSpace=on,this._useLegacyLights=!1,this.toneMapping=ts,this.toneMappingExposure=1;let b=this,D=!1,G=0,O=0,H=null,J=-1,R=null,N=new Kt,Y=new Kt,le=null,be=new at(0),X=0,K=t.width,se=t.height,de=1,re=null,j=null,ve=new Kt(0,0,K,se),he=new Kt(0,0,K,se),Ee=!1,ee=new ro,ge=!1,Ne=!1,Be=null,ke=new Nt,$e=new Me,ut=new F,Je={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0};function nt(){return H===null?de:1}let k=n;function Ce(A,q){for(let ne=0;ne<A.length;ne++){let ie=A[ne],te=t.getContext(ie,q);if(te!==null)return te}return null}try{let A={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:h,failIfMajorPerformanceCaveat:f};if("setAttribute"in t&&t.setAttribute("data-engine","three.js r160"),t.addEventListener("webglcontextlost",Pe,!1),t.addEventListener("webglcontextrestored",V,!1),t.addEventListener("webglcontextcreationerror",Ie,!1),k===null){let q=["webgl2","webgl","experimental-webgl"];if(b.isWebGL1Renderer===!0&&q.shift(),k=Ce(q,A),k===null)throw Ce(q)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}typeof WebGLRenderingContext<"u"&&k instanceof WebGLRenderingContext&&console.warn("THREE.WebGLRenderer: WebGL 1 support was deprecated in r153 and will be removed in r163."),k.getShaderPrecisionFormat===void 0&&(k.getShaderPrecisionFormat=function(){return{rangeMin:1,rangeMax:1,precision:1}})}catch(A){throw console.error("THREE.WebGLRenderer: "+A.message),A}let oe,Ae,ae,je,He,P,E,$,_e,ue,me,We,Ue,Ve,rt,Ke,ye,Pt,ct,ft,st,ze,xt,Lt;function Ot(){oe=new hx(k),Ae=new sx(k,oe,e),oe.init(Ae),ze=new Vv(k,oe,Ae),ae=new Hv(k,oe,Ae),je=new dx(k),He=new Rv,P=new kv(k,oe,ae,He,Ae,ze,je),E=new ox(b),$=new cx(b),_e=new Mm(k,Ae),xt=new nx(k,oe,_e,Ae),ue=new ux(k,_e,je,xt),me=new xx(k,ue,_e,je),ct=new gx(k,Ae,P),Ke=new rx(He),We=new Av(b,E,$,oe,Ae,xt,Ke),Ue=new Wv(b,He),Ve=new Pv,rt=new Fv(oe,Ae),Pt=new tx(b,E,$,ae,me,d,l),ye=new zv(b,me,Ae),Lt=new Xv(k,je,Ae,ae),ft=new ix(k,oe,je,Ae),st=new fx(k,oe,je,Ae),je.programs=We.programs,b.capabilities=Ae,b.extensions=oe,b.properties=He,b.renderLists=Ve,b.shadowMap=ye,b.state=ae,b.info=je}Ot();let Et=new Mc(b,k);this.xr=Et,this.getContext=function(){return k},this.getContextAttributes=function(){return k.getContextAttributes()},this.forceContextLoss=function(){let A=oe.get("WEBGL_lose_context");A&&A.loseContext()},this.forceContextRestore=function(){let A=oe.get("WEBGL_lose_context");A&&A.restoreContext()},this.getPixelRatio=function(){return de},this.setPixelRatio=function(A){A!==void 0&&(de=A,this.setSize(K,se,!1))},this.getSize=function(A){return A.set(K,se)},this.setSize=function(A,q,ne=!0){if(Et.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}K=A,se=q,t.width=Math.floor(A*de),t.height=Math.floor(q*de),ne===!0&&(t.style.width=A+"px",t.style.height=q+"px"),this.setViewport(0,0,A,q)},this.getDrawingBufferSize=function(A){return A.set(K*de,se*de).floor()},this.setDrawingBufferSize=function(A,q,ne){K=A,se=q,de=ne,t.width=Math.floor(A*ne),t.height=Math.floor(q*ne),this.setViewport(0,0,A,q)},this.getCurrentViewport=function(A){return A.copy(N)},this.getViewport=function(A){return A.copy(ve)},this.setViewport=function(A,q,ne,ie){A.isVector4?ve.set(A.x,A.y,A.z,A.w):ve.set(A,q,ne,ie),ae.viewport(N.copy(ve).multiplyScalar(de).floor())},this.getScissor=function(A){return A.copy(he)},this.setScissor=function(A,q,ne,ie){A.isVector4?he.set(A.x,A.y,A.z,A.w):he.set(A,q,ne,ie),ae.scissor(Y.copy(he).multiplyScalar(de).floor())},this.getScissorTest=function(){return Ee},this.setScissorTest=function(A){ae.setScissorTest(Ee=A)},this.setOpaqueSort=function(A){re=A},this.setTransparentSort=function(A){j=A},this.getClearColor=function(A){return A.copy(Pt.getClearColor())},this.setClearColor=function(){Pt.setClearColor.apply(Pt,arguments)},this.getClearAlpha=function(){return Pt.getClearAlpha()},this.setClearAlpha=function(){Pt.setClearAlpha.apply(Pt,arguments)},this.clear=function(A=!0,q=!0,ne=!0){let ie=0;if(A){let te=!1;if(H!==null){let Fe=H.texture.format;te=Fe===zf||Fe===Bf||Fe===Of}if(te){let Fe=H.texture.type,et=Fe===ns||Fe===Qi||Fe===$c||Fe===Ss||Fe===Nf||Fe===Ff,De=Pt.getClearColor(),L=Pt.getClearAlpha(),bt=De.r,ht=De.g,dt=De.b;et?(g[0]=bt,g[1]=ht,g[2]=dt,g[3]=L,k.clearBufferuiv(k.COLOR,0,g)):(v[0]=bt,v[1]=ht,v[2]=dt,v[3]=L,k.clearBufferiv(k.COLOR,0,v))}else ie|=k.COLOR_BUFFER_BIT}q&&(ie|=k.DEPTH_BUFFER_BIT),ne&&(ie|=k.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),k.clear(ie)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){t.removeEventListener("webglcontextlost",Pe,!1),t.removeEventListener("webglcontextrestored",V,!1),t.removeEventListener("webglcontextcreationerror",Ie,!1),Ve.dispose(),rt.dispose(),He.dispose(),E.dispose(),$.dispose(),me.dispose(),xt.dispose(),Lt.dispose(),We.dispose(),Et.dispose(),Et.removeEventListener("sessionstart",vn),Et.removeEventListener("sessionend",Ht),Be&&(Be.dispose(),Be=null),_n.stop()};function Pe(A){A.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),D=!0}function V(){console.log("THREE.WebGLRenderer: Context Restored."),D=!1;let A=je.autoReset,q=ye.enabled,ne=ye.autoUpdate,ie=ye.needsUpdate,te=ye.type;Ot(),je.autoReset=A,ye.enabled=q,ye.autoUpdate=ne,ye.needsUpdate=ie,ye.type=te}function Ie(A){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",A.statusMessage)}function Re(A){let q=A.target;q.removeEventListener("dispose",Re),it(q)}function it(A){ot(A),He.remove(A)}function ot(A){let q=He.get(A).programs;q!==void 0&&(q.forEach(function(ne){We.releaseProgram(ne)}),A.isShaderMaterial&&We.releaseShaderCache(A))}this.renderBufferDirect=function(A,q,ne,ie,te,Fe){q===null&&(q=Je);let et=te.isMesh&&te.matrixWorld.determinant()<0,De=Qa(A,q,ne,ie,te);ae.setMaterial(ie,et);let L=ne.index,bt=1;if(ie.wireframe===!0){if(L=ue.getWireframeAttribute(ne),L===void 0)return;bt=2}let ht=ne.drawRange,dt=ne.attributes.position,Yt=ht.start*bt,In=(ht.start+ht.count)*bt;Fe!==null&&(Yt=Math.max(Yt,Fe.start*bt),In=Math.min(In,(Fe.start+Fe.count)*bt)),L!==null?(Yt=Math.max(Yt,0),In=Math.min(In,L.count)):dt!=null&&(Yt=Math.max(Yt,0),In=Math.min(In,dt.count));let ln=In-Yt;if(ln<0||ln===1/0)return;xt.setup(te,ie,De,ne,L);let Mn,xe=ft;if(L!==null&&(Mn=_e.get(L),xe=st,xe.setIndex(Mn)),te.isMesh)ie.wireframe===!0?(ae.setLineWidth(ie.wireframeLinewidth*nt()),xe.setMode(k.LINES)):xe.setMode(k.TRIANGLES);else if(te.isLine){let Se=ie.linewidth;Se===void 0&&(Se=1),ae.setLineWidth(Se*nt()),te.isLineSegments?xe.setMode(k.LINES):te.isLineLoop?xe.setMode(k.LINE_LOOP):xe.setMode(k.LINE_STRIP)}else te.isPoints?xe.setMode(k.POINTS):te.isSprite&&xe.setMode(k.TRIANGLES);if(te.isBatchedMesh)xe.renderMultiDraw(te._multiDrawStarts,te._multiDrawCounts,te._multiDrawCount);else if(te.isInstancedMesh)xe.renderInstances(Yt,ln,te.count);else if(ne.isInstancedBufferGeometry){let Se=ne._maxInstanceCount!==void 0?ne._maxInstanceCount:1/0,lt=Math.min(ne.instanceCount,Se);xe.renderInstances(Yt,ln,lt)}else xe.render(Yt,ln)};function zt(A,q,ne){A.transparent===!0&&A.side===an&&A.forceSinglePass===!1?(A.side=Rn,A.needsUpdate=!0,Bs(A,q,ne),A.side=ss,A.needsUpdate=!0,Bs(A,q,ne),A.side=an):Bs(A,q,ne)}this.compile=function(A,q,ne=null){ne===null&&(ne=A),x=rt.get(ne),x.init(),w.push(x),ne.traverseVisible(function(te){te.isLight&&te.layers.test(q.layers)&&(x.pushLight(te),te.castShadow&&x.pushShadow(te))}),A!==ne&&A.traverseVisible(function(te){te.isLight&&te.layers.test(q.layers)&&(x.pushLight(te),te.castShadow&&x.pushShadow(te))}),x.setupLights(b._useLegacyLights);let ie=new Set;return A.traverse(function(te){let Fe=te.material;if(Fe)if(Array.isArray(Fe))for(let et=0;et<Fe.length;et++){let De=Fe[et];zt(De,ne,te),ie.add(De)}else zt(Fe,ne,te),ie.add(Fe)}),w.pop(),x=null,ie},this.compileAsync=function(A,q,ne=null){let ie=this.compile(A,q,ne);return new Promise(te=>{function Fe(){if(ie.forEach(function(et){He.get(et).currentProgram.isReady()&&ie.delete(et)}),ie.size===0){te(A);return}setTimeout(Fe,10)}oe.get("KHR_parallel_shader_compile")!==null?Fe():setTimeout(Fe,10)})};let Ut=null;function rn(A){Ut&&Ut(A)}function vn(){_n.stop()}function Ht(){_n.start()}let _n=new qf;_n.setAnimationLoop(rn),typeof self<"u"&&_n.setContext(self),this.setAnimationLoop=function(A){Ut=A,Et.setAnimationLoop(A),A===null?_n.stop():_n.start()},Et.addEventListener("sessionstart",vn),Et.addEventListener("sessionend",Ht),this.render=function(A,q){if(q!==void 0&&q.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(D===!0)return;A.matrixWorldAutoUpdate===!0&&A.updateMatrixWorld(),q.parent===null&&q.matrixWorldAutoUpdate===!0&&q.updateMatrixWorld(),Et.enabled===!0&&Et.isPresenting===!0&&(Et.cameraAutoUpdate===!0&&Et.updateCamera(q),q=Et.getCamera()),A.isScene===!0&&A.onBeforeRender(b,A,q,H),x=rt.get(A,w.length),x.init(),w.push(x),ke.multiplyMatrices(q.projectionMatrix,q.matrixWorldInverse),ee.setFromProjectionMatrix(ke),Ne=this.localClippingEnabled,ge=Ke.init(this.clippingPlanes,Ne),M=Ve.get(A,m.length),M.init(),m.push(M),yn(A,q,0,b.sortObjects),M.finish(),b.sortObjects===!0&&M.sort(re,j),this.info.render.frame++,ge===!0&&Ke.beginShadows();let ne=x.state.shadowsArray;if(ye.render(ne,A,q),ge===!0&&Ke.endShadows(),this.info.autoReset===!0&&this.info.reset(),Pt.render(M,A),x.setupLights(b._useLegacyLights),q.isArrayCamera){let ie=q.cameras;for(let te=0,Fe=ie.length;te<Fe;te++){let et=ie[te];Cr(M,A,et,et.viewport)}}else Cr(M,A,q);H!==null&&(P.updateMultisampleRenderTarget(H),P.updateRenderTargetMipmap(H)),A.isScene===!0&&A.onAfterRender(b,A,q),xt.resetDefaultState(),J=-1,R=null,w.pop(),w.length>0?x=w[w.length-1]:x=null,m.pop(),m.length>0?M=m[m.length-1]:M=null};function yn(A,q,ne,ie){if(A.visible===!1)return;if(A.layers.test(q.layers)){if(A.isGroup)ne=A.renderOrder;else if(A.isLOD)A.autoUpdate===!0&&A.update(q);else if(A.isLight)x.pushLight(A),A.castShadow&&x.pushShadow(A);else if(A.isSprite){if(!A.frustumCulled||ee.intersectsSprite(A)){ie&&ut.setFromMatrixPosition(A.matrixWorld).applyMatrix4(ke);let et=me.update(A),De=A.material;De.visible&&M.push(A,et,De,ne,ut.z,null)}}else if((A.isMesh||A.isLine||A.isPoints)&&(!A.frustumCulled||ee.intersectsObject(A))){let et=me.update(A),De=A.material;if(ie&&(A.boundingSphere!==void 0?(A.boundingSphere===null&&A.computeBoundingSphere(),ut.copy(A.boundingSphere.center)):(et.boundingSphere===null&&et.computeBoundingSphere(),ut.copy(et.boundingSphere.center)),ut.applyMatrix4(A.matrixWorld).applyMatrix4(ke)),Array.isArray(De)){let L=et.groups;for(let bt=0,ht=L.length;bt<ht;bt++){let dt=L[bt],Yt=De[dt.materialIndex];Yt&&Yt.visible&&M.push(A,et,Yt,ne,ut.z,dt)}}else De.visible&&M.push(A,et,De,ne,ut.z,null)}}let Fe=A.children;for(let et=0,De=Fe.length;et<De;et++)yn(Fe[et],q,ne,ie)}function Cr(A,q,ne,ie){let te=A.opaque,Fe=A.transmissive,et=A.transparent;x.setupLightsView(ne),ge===!0&&Ke.setGlobalState(b.clippingPlanes,ne),Fe.length>0&&Ka(te,Fe,q,ne),ie&&ae.viewport(N.copy(ie)),te.length>0&&wi(te,q,ne),Fe.length>0&&wi(Fe,q,ne),et.length>0&&wi(et,q,ne),ae.buffers.depth.setTest(!0),ae.buffers.depth.setMask(!0),ae.buffers.color.setMask(!0),ae.setPolygonOffset(!1)}function Ka(A,q,ne,ie){if((ne.isScene===!0?ne.overrideMaterial:null)!==null)return;let Fe=Ae.isWebGL2;Be===null&&(Be=new zi(1,1,{generateMipmaps:!0,type:oe.has("EXT_color_buffer_half_float")?eo:ns,minFilter:jr,samples:Fe?4:0})),b.getDrawingBufferSize($e),Fe?Be.setSize($e.x,$e.y):Be.setSize(xa($e.x),xa($e.y));let et=b.getRenderTarget();b.setRenderTarget(Be),b.getClearColor(be),X=b.getClearAlpha(),X<1&&b.setClearColor(16777215,.5),b.clear();let De=b.toneMapping;b.toneMapping=ts,wi(A,ne,ie),P.updateMultisampleRenderTarget(Be),P.updateRenderTargetMipmap(Be);let L=!1;for(let bt=0,ht=q.length;bt<ht;bt++){let dt=q[bt],Yt=dt.object,In=dt.geometry,ln=dt.material,Mn=dt.group;if(ln.side===an&&Yt.layers.test(ie.layers)){let xe=ln.side;ln.side=Rn,ln.needsUpdate=!0,bo(Yt,ne,ie,In,ln,Mn),ln.side=xe,ln.needsUpdate=!0,L=!0}}L===!0&&(P.updateMultisampleRenderTarget(Be),P.updateRenderTargetMipmap(Be)),b.setRenderTarget(et),b.setClearColor(be,X),b.toneMapping=De}function wi(A,q,ne){let ie=q.isScene===!0?q.overrideMaterial:null;for(let te=0,Fe=A.length;te<Fe;te++){let et=A[te],De=et.object,L=et.geometry,bt=ie===null?et.material:ie,ht=et.group;De.layers.test(ne.layers)&&bo(De,q,ne,L,bt,ht)}}function bo(A,q,ne,ie,te,Fe){A.onBeforeRender(b,q,ne,ie,te,Fe),A.modelViewMatrix.multiplyMatrices(ne.matrixWorldInverse,A.matrixWorld),A.normalMatrix.getNormalMatrix(A.modelViewMatrix),te.onBeforeRender(b,q,ne,ie,A,Fe),te.transparent===!0&&te.side===an&&te.forceSinglePass===!1?(te.side=Rn,te.needsUpdate=!0,b.renderBufferDirect(ne,q,ie,te,A,Fe),te.side=ss,te.needsUpdate=!0,b.renderBufferDirect(ne,q,ie,te,A,Fe),te.side=an):b.renderBufferDirect(ne,q,ie,te,A,Fe),A.onAfterRender(b,q,ne,ie,te,Fe)}function Bs(A,q,ne){q.isScene!==!0&&(q=Je);let ie=He.get(A),te=x.state.lights,Fe=x.state.shadowsArray,et=te.state.version,De=We.getParameters(A,te.state,Fe,q,ne),L=We.getProgramCacheKey(De),bt=ie.programs;ie.environment=A.isMeshStandardMaterial?q.environment:null,ie.fog=q.fog,ie.envMap=(A.isMeshStandardMaterial?$:E).get(A.envMap||ie.environment),bt===void 0&&(A.addEventListener("dispose",Re),bt=new Map,ie.programs=bt);let ht=bt.get(L);if(ht!==void 0){if(ie.currentProgram===ht&&ie.lightsStateVersion===et)return hs(A,De),ht}else De.uniforms=We.getUniforms(A),A.onBuild(ne,De,b),A.onBeforeCompile(De,b),ht=We.acquireProgram(De,L),bt.set(L,ht),ie.uniforms=De.uniforms;let dt=ie.uniforms;return(!A.isShaderMaterial&&!A.isRawShaderMaterial||A.clipping===!0)&&(dt.clippingPlanes=Ke.uniform),hs(A,De),ie.needsLights=ja(A),ie.lightsStateVersion=et,ie.needsLights&&(dt.ambientLightColor.value=te.state.ambient,dt.lightProbe.value=te.state.probe,dt.directionalLights.value=te.state.directional,dt.directionalLightShadows.value=te.state.directionalShadow,dt.spotLights.value=te.state.spot,dt.spotLightShadows.value=te.state.spotShadow,dt.rectAreaLights.value=te.state.rectArea,dt.ltc_1.value=te.state.rectAreaLTC1,dt.ltc_2.value=te.state.rectAreaLTC2,dt.pointLights.value=te.state.point,dt.pointLightShadows.value=te.state.pointShadow,dt.hemisphereLights.value=te.state.hemi,dt.directionalShadowMap.value=te.state.directionalShadowMap,dt.directionalShadowMatrix.value=te.state.directionalShadowMatrix,dt.spotShadowMap.value=te.state.spotShadowMap,dt.spotLightMatrix.value=te.state.spotLightMatrix,dt.spotLightMap.value=te.state.spotLightMap,dt.pointShadowMap.value=te.state.pointShadowMap,dt.pointShadowMatrix.value=te.state.pointShadowMatrix),ie.currentProgram=ht,ie.uniformsList=null,ht}function cs(A){if(A.uniformsList===null){let q=A.currentProgram.getUniforms();A.uniformsList=fr.seqWithValue(q.seq,A.uniforms)}return A.uniformsList}function hs(A,q){let ne=He.get(A);ne.outputColorSpace=q.outputColorSpace,ne.batching=q.batching,ne.instancing=q.instancing,ne.instancingColor=q.instancingColor,ne.skinning=q.skinning,ne.morphTargets=q.morphTargets,ne.morphNormals=q.morphNormals,ne.morphColors=q.morphColors,ne.morphTargetsCount=q.morphTargetsCount,ne.numClippingPlanes=q.numClippingPlanes,ne.numIntersection=q.numClipIntersection,ne.vertexAlphas=q.vertexAlphas,ne.vertexTangents=q.vertexTangents,ne.toneMapping=q.toneMapping}function Qa(A,q,ne,ie,te){q.isScene!==!0&&(q=Je),P.resetTextureUnits();let Fe=q.fog,et=ie.isMeshStandardMaterial?q.environment:null,De=H===null?b.outputColorSpace:H.isXRRenderTarget===!0?H.texture.colorSpace:Bi,L=(ie.isMeshStandardMaterial?$:E).get(ie.envMap||et),bt=ie.vertexColors===!0&&!!ne.attributes.color&&ne.attributes.color.itemSize===4,ht=!!ne.attributes.tangent&&(!!ie.normalMap||ie.anisotropy>0),dt=!!ne.morphAttributes.position,Yt=!!ne.morphAttributes.normal,In=!!ne.morphAttributes.color,ln=ts;ie.toneMapped&&(H===null||H.isXRRenderTarget===!0)&&(ln=b.toneMapping);let Mn=ne.morphAttributes.position||ne.morphAttributes.normal||ne.morphAttributes.color,xe=Mn!==void 0?Mn.length:0,Se=He.get(ie),lt=x.state.lights;if(ge===!0&&(Ne===!0||A!==R)){let Ln=A===R&&ie.id===J;Ke.setState(ie,A,Ln)}let Rt=!1;ie.version===Se.__version?(Se.needsLights&&Se.lightsStateVersion!==lt.state.version||Se.outputColorSpace!==De||te.isBatchedMesh&&Se.batching===!1||!te.isBatchedMesh&&Se.batching===!0||te.isInstancedMesh&&Se.instancing===!1||!te.isInstancedMesh&&Se.instancing===!0||te.isSkinnedMesh&&Se.skinning===!1||!te.isSkinnedMesh&&Se.skinning===!0||te.isInstancedMesh&&Se.instancingColor===!0&&te.instanceColor===null||te.isInstancedMesh&&Se.instancingColor===!1&&te.instanceColor!==null||Se.envMap!==L||ie.fog===!0&&Se.fog!==Fe||Se.numClippingPlanes!==void 0&&(Se.numClippingPlanes!==Ke.numPlanes||Se.numIntersection!==Ke.numIntersection)||Se.vertexAlphas!==bt||Se.vertexTangents!==ht||Se.morphTargets!==dt||Se.morphNormals!==Yt||Se.morphColors!==In||Se.toneMapping!==ln||Ae.isWebGL2===!0&&Se.morphTargetsCount!==xe)&&(Rt=!0):(Rt=!0,Se.__version=ie.version);let xi=Se.currentProgram;Rt===!0&&(xi=Bs(ie,q,te));let si=!1,cn=!1,ri=!1,un=xi.getUniforms(),Gn=Se.uniforms;if(ae.useProgram(xi.program)&&(si=!0,cn=!0,ri=!0),ie.id!==J&&(J=ie.id,cn=!0),si||R!==A){un.setValue(k,"projectionMatrix",A.projectionMatrix),un.setValue(k,"viewMatrix",A.matrixWorldInverse);let Ln=un.map.cameraPosition;Ln!==void 0&&Ln.setValue(k,ut.setFromMatrixPosition(A.matrixWorld)),Ae.logarithmicDepthBuffer&&un.setValue(k,"logDepthBufFC",2/(Math.log(A.far+1)/Math.LN2)),(ie.isMeshPhongMaterial||ie.isMeshToonMaterial||ie.isMeshLambertMaterial||ie.isMeshBasicMaterial||ie.isMeshStandardMaterial||ie.isShaderMaterial)&&un.setValue(k,"isOrthographic",A.isOrthographicCamera===!0),R!==A&&(R=A,cn=!0,ri=!0)}if(te.isSkinnedMesh){un.setOptional(k,te,"bindMatrix"),un.setOptional(k,te,"bindMatrixInverse");let Ln=te.skeleton;Ln&&(Ae.floatVertexTextures?(Ln.boneTexture===null&&Ln.computeBoneTexture(),un.setValue(k,"boneTexture",Ln.boneTexture,P)):console.warn("THREE.WebGLRenderer: SkinnedMesh can only be used with WebGL 2. With WebGL 1 OES_texture_float and vertex textures support is required."))}te.isBatchedMesh&&(un.setOptional(k,te,"batchingTexture"),un.setValue(k,"batchingTexture",te._matricesTexture,P));let us=ne.morphAttributes;if((us.position!==void 0||us.normal!==void 0||us.color!==void 0&&Ae.isWebGL2===!0)&&ct.update(te,ne,xi),(cn||Se.receiveShadow!==te.receiveShadow)&&(Se.receiveShadow=te.receiveShadow,un.setValue(k,"receiveShadow",te.receiveShadow)),ie.isMeshGouraudMaterial&&ie.envMap!==null&&(Gn.envMap.value=L,Gn.flipEnvMap.value=L.isCubeTexture&&L.isRenderTargetTexture===!1?-1:1),cn&&(un.setValue(k,"toneMappingExposure",b.toneMappingExposure),Se.needsLights&&Wi(Gn,ri),Fe&&ie.fog===!0&&Ue.refreshFogUniforms(Gn,Fe),Ue.refreshMaterialUniforms(Gn,ie,de,se,Be),fr.upload(k,cs(Se),Gn,P)),ie.isShaderMaterial&&ie.uniformsNeedUpdate===!0&&(fr.upload(k,cs(Se),Gn,P),ie.uniformsNeedUpdate=!1),ie.isSpriteMaterial&&un.setValue(k,"center",te.center),un.setValue(k,"modelViewMatrix",te.modelViewMatrix),un.setValue(k,"normalMatrix",te.normalMatrix),un.setValue(k,"modelMatrix",te.matrixWorld),ie.isShaderMaterial||ie.isRawShaderMaterial){let Ln=ie.uniformsGroups;for(let oi=0,Pr=Ln.length;oi<Pr;oi++)if(Ae.isWebGL2){let fs=Ln[oi];Lt.update(fs,xi),Lt.bind(fs,xi)}else console.warn("THREE.WebGLRenderer: Uniform Buffer Objects can only be used with WebGL 2.")}return xi}function Wi(A,q){A.ambientLightColor.needsUpdate=q,A.lightProbe.needsUpdate=q,A.directionalLights.needsUpdate=q,A.directionalLightShadows.needsUpdate=q,A.pointLights.needsUpdate=q,A.pointLightShadows.needsUpdate=q,A.spotLights.needsUpdate=q,A.spotLightShadows.needsUpdate=q,A.rectAreaLights.needsUpdate=q,A.hemisphereLights.needsUpdate=q}function ja(A){return A.isMeshLambertMaterial||A.isMeshToonMaterial||A.isMeshPhongMaterial||A.isMeshStandardMaterial||A.isShadowMaterial||A.isShaderMaterial&&A.lights===!0}this.getActiveCubeFace=function(){return G},this.getActiveMipmapLevel=function(){return O},this.getRenderTarget=function(){return H},this.setRenderTargetTextures=function(A,q,ne){He.get(A.texture).__webglTexture=q,He.get(A.depthTexture).__webglTexture=ne;let ie=He.get(A);ie.__hasExternalTextures=!0,ie.__hasExternalTextures&&(ie.__autoAllocateDepthBuffer=ne===void 0,ie.__autoAllocateDepthBuffer||oe.has("WEBGL_multisampled_render_to_texture")===!0&&(console.warn("THREE.WebGLRenderer: Render-to-texture extension was disabled because an external texture was provided"),ie.__useRenderToTexture=!1))},this.setRenderTargetFramebuffer=function(A,q){let ne=He.get(A);ne.__webglFramebuffer=q,ne.__useDefaultFramebuffer=q===void 0},this.setRenderTarget=function(A,q=0,ne=0){H=A,G=q,O=ne;let ie=!0,te=null,Fe=!1,et=!1;if(A){let L=He.get(A);L.__useDefaultFramebuffer!==void 0?(ae.bindFramebuffer(k.FRAMEBUFFER,null),ie=!1):L.__webglFramebuffer===void 0?P.setupRenderTarget(A):L.__hasExternalTextures&&P.rebindTextures(A,He.get(A.texture).__webglTexture,He.get(A.depthTexture).__webglTexture);let bt=A.texture;(bt.isData3DTexture||bt.isDataArrayTexture||bt.isCompressedArrayTexture)&&(et=!0);let ht=He.get(A).__webglFramebuffer;A.isWebGLCubeRenderTarget?(Array.isArray(ht[q])?te=ht[q][ne]:te=ht[q],Fe=!0):Ae.isWebGL2&&A.samples>0&&P.useMultisampledRTT(A)===!1?te=He.get(A).__webglMultisampledFramebuffer:Array.isArray(ht)?te=ht[ne]:te=ht,N.copy(A.viewport),Y.copy(A.scissor),le=A.scissorTest}else N.copy(ve).multiplyScalar(de).floor(),Y.copy(he).multiplyScalar(de).floor(),le=Ee;if(ae.bindFramebuffer(k.FRAMEBUFFER,te)&&Ae.drawBuffers&&ie&&ae.drawBuffers(A,te),ae.viewport(N),ae.scissor(Y),ae.setScissorTest(le),Fe){let L=He.get(A.texture);k.framebufferTexture2D(k.FRAMEBUFFER,k.COLOR_ATTACHMENT0,k.TEXTURE_CUBE_MAP_POSITIVE_X+q,L.__webglTexture,ne)}else if(et){let L=He.get(A.texture),bt=q||0;k.framebufferTextureLayer(k.FRAMEBUFFER,k.COLOR_ATTACHMENT0,L.__webglTexture,ne||0,bt)}J=-1},this.readRenderTargetPixels=function(A,q,ne,ie,te,Fe,et){if(!(A&&A.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let De=He.get(A).__webglFramebuffer;if(A.isWebGLCubeRenderTarget&&et!==void 0&&(De=De[et]),De){ae.bindFramebuffer(k.FRAMEBUFFER,De);try{let L=A.texture,bt=L.format,ht=L.type;if(bt!==pi&&ze.convert(bt)!==k.getParameter(k.IMPLEMENTATION_COLOR_READ_FORMAT)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}let dt=ht===eo&&(oe.has("EXT_color_buffer_half_float")||Ae.isWebGL2&&oe.has("EXT_color_buffer_float"));if(ht!==ns&&ze.convert(ht)!==k.getParameter(k.IMPLEMENTATION_COLOR_READ_TYPE)&&!(ht===ji&&(Ae.isWebGL2||oe.has("OES_texture_float")||oe.has("WEBGL_color_buffer_float")))&&!dt){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}q>=0&&q<=A.width-ie&&ne>=0&&ne<=A.height-te&&k.readPixels(q,ne,ie,te,ze.convert(bt),ze.convert(ht),Fe)}finally{let L=H!==null?He.get(H).__webglFramebuffer:null;ae.bindFramebuffer(k.FRAMEBUFFER,L)}}},this.copyFramebufferToTexture=function(A,q,ne=0){let ie=Math.pow(2,-ne),te=Math.floor(q.image.width*ie),Fe=Math.floor(q.image.height*ie);P.setTexture2D(q,0),k.copyTexSubImage2D(k.TEXTURE_2D,ne,0,0,A.x,A.y,te,Fe),ae.unbindTexture()},this.copyTextureToTexture=function(A,q,ne,ie=0){let te=q.image.width,Fe=q.image.height,et=ze.convert(ne.format),De=ze.convert(ne.type);P.setTexture2D(ne,0),k.pixelStorei(k.UNPACK_FLIP_Y_WEBGL,ne.flipY),k.pixelStorei(k.UNPACK_PREMULTIPLY_ALPHA_WEBGL,ne.premultiplyAlpha),k.pixelStorei(k.UNPACK_ALIGNMENT,ne.unpackAlignment),q.isDataTexture?k.texSubImage2D(k.TEXTURE_2D,ie,A.x,A.y,te,Fe,et,De,q.image.data):q.isCompressedTexture?k.compressedTexSubImage2D(k.TEXTURE_2D,ie,A.x,A.y,q.mipmaps[0].width,q.mipmaps[0].height,et,q.mipmaps[0].data):k.texSubImage2D(k.TEXTURE_2D,ie,A.x,A.y,et,De,q.image),ie===0&&ne.generateMipmaps&&k.generateMipmap(k.TEXTURE_2D),ae.unbindTexture()},this.copyTextureToTexture3D=function(A,q,ne,ie,te=0){if(b.isWebGL1Renderer){console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: can only be used with WebGL2.");return}let Fe=A.max.x-A.min.x+1,et=A.max.y-A.min.y+1,De=A.max.z-A.min.z+1,L=ze.convert(ie.format),bt=ze.convert(ie.type),ht;if(ie.isData3DTexture)P.setTexture3D(ie,0),ht=k.TEXTURE_3D;else if(ie.isDataArrayTexture||ie.isCompressedArrayTexture)P.setTexture2DArray(ie,0),ht=k.TEXTURE_2D_ARRAY;else{console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: only supports THREE.DataTexture3D and THREE.DataTexture2DArray.");return}k.pixelStorei(k.UNPACK_FLIP_Y_WEBGL,ie.flipY),k.pixelStorei(k.UNPACK_PREMULTIPLY_ALPHA_WEBGL,ie.premultiplyAlpha),k.pixelStorei(k.UNPACK_ALIGNMENT,ie.unpackAlignment);let dt=k.getParameter(k.UNPACK_ROW_LENGTH),Yt=k.getParameter(k.UNPACK_IMAGE_HEIGHT),In=k.getParameter(k.UNPACK_SKIP_PIXELS),ln=k.getParameter(k.UNPACK_SKIP_ROWS),Mn=k.getParameter(k.UNPACK_SKIP_IMAGES),xe=ne.isCompressedTexture?ne.mipmaps[te]:ne.image;k.pixelStorei(k.UNPACK_ROW_LENGTH,xe.width),k.pixelStorei(k.UNPACK_IMAGE_HEIGHT,xe.height),k.pixelStorei(k.UNPACK_SKIP_PIXELS,A.min.x),k.pixelStorei(k.UNPACK_SKIP_ROWS,A.min.y),k.pixelStorei(k.UNPACK_SKIP_IMAGES,A.min.z),ne.isDataTexture||ne.isData3DTexture?k.texSubImage3D(ht,te,q.x,q.y,q.z,Fe,et,De,L,bt,xe.data):ne.isCompressedArrayTexture?(console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: untested support for compressed srcTexture."),k.compressedTexSubImage3D(ht,te,q.x,q.y,q.z,Fe,et,De,L,xe.data)):k.texSubImage3D(ht,te,q.x,q.y,q.z,Fe,et,De,L,bt,xe),k.pixelStorei(k.UNPACK_ROW_LENGTH,dt),k.pixelStorei(k.UNPACK_IMAGE_HEIGHT,Yt),k.pixelStorei(k.UNPACK_SKIP_PIXELS,In),k.pixelStorei(k.UNPACK_SKIP_ROWS,ln),k.pixelStorei(k.UNPACK_SKIP_IMAGES,Mn),te===0&&ie.generateMipmaps&&k.generateMipmap(ht),ae.unbindTexture()},this.initTexture=function(A){A.isCubeTexture?P.setTextureCube(A,0):A.isData3DTexture?P.setTexture3D(A,0):A.isDataArrayTexture||A.isCompressedArrayTexture?P.setTexture2DArray(A,0):P.setTexture2D(A,0),ae.unbindTexture()},this.resetState=function(){G=0,O=0,H=null,ae.reset(),xt.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Fi}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=e===Qc?"display-p3":"srgb",t.unpackColorSpace=Wt.workingColorSpace===Ga?"display-p3":"srgb"}get outputEncoding(){return console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace===on?ws:kf}set outputEncoding(e){console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace=e===ws?on:Bi}get useLegacyLights(){return console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights}set useLegacyLights(e){console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights=e}},bc=class extends oo{};bc.prototype.isWebGL1Renderer=!0;var Aa=class i{constructor(e,t=25e-5){this.isFogExp2=!0,this.name="",this.color=new at(e),this.density=t}clone(){return new i(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}};var ao=class extends Cn{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),e.background!==null&&(this.background=e.background.clone()),e.environment!==null&&(this.environment=e.environment.clone()),e.fog!==null&&(this.fog=e.fog.clone()),this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,e.overrideMaterial!==null&&(this.overrideMaterial=e.overrideMaterial.clone()),this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(t.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(t.object.backgroundIntensity=this.backgroundIntensity),t}};var ki=class extends tn{constructor(e,t,n,s=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},sr=new Nt,_f=new Nt,ia=[],yf=new Hi,qv=new Nt,Wr=new Ct,Xr=new os,As=class extends Ct{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new ki(new Float32Array(n*16),16),this.instanceColor=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<n;s++)this.setMatrixAt(s,qv)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new Hi),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,sr),yf.copy(e.boundingBox).applyMatrix4(sr),this.boundingBox.union(yf)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new os),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,sr),Xr.copy(e.boundingSphere).applyMatrix4(sr),this.boundingSphere.union(Xr)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),e.instanceColor!==null&&(this.instanceColor=e.instanceColor.clone()),this.count=e.count,e.boundingBox!==null&&(this.boundingBox=e.boundingBox.clone()),e.boundingSphere!==null&&(this.boundingSphere=e.boundingSphere.clone()),this}getColorAt(e,t){t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){t.fromArray(this.instanceMatrix.array,e*16)}raycast(e,t){let n=this.matrixWorld,s=this.count;if(Wr.geometry=this.geometry,Wr.material=this.material,Wr.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Xr.copy(this.boundingSphere),Xr.applyMatrix4(n),e.ray.intersectsSphere(Xr)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,sr),_f.multiplyMatrices(n,sr),Wr.matrixWorld=_f,Wr.raycast(e,ia);for(let a=0,o=ia.length;a<o;a++){let l=ia[a];l.instanceId=r,l.object=this,t.push(l)}ia.length=0}}setColorAt(e,t){this.instanceColor===null&&(this.instanceColor=new ki(new Float32Array(this.instanceMatrix.count*3),3)),t.toArray(this.instanceColor.array,e*3)}setMatrixAt(e,t){t.toArray(this.instanceMatrix.array,e*16)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"})}};var lo=class extends mi{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new at(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},Mf=new Nt,Sc=new io,sa=new os,ra=new F,Ra=class extends Cn{constructor(e=new Xt,t=new lo){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}raycast(e,t){let n=this.geometry,s=this.matrixWorld,r=e.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),sa.copy(n.boundingSphere),sa.applyMatrix4(s),sa.radius+=r,e.ray.intersectsSphere(sa)===!1)return;Mf.copy(s).invert(),Sc.copy(e.ray).applyMatrix4(Mf);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),l=o*o,c=n.index,f=n.attributes.position;if(c!==null){let d=Math.max(0,a.start),g=Math.min(c.count,a.start+a.count);for(let v=d,M=g;v<M;v++){let x=c.getX(v);ra.fromBufferAttribute(f,x),bf(ra,x,l,s,e,t,this)}}else{let d=Math.max(0,a.start),g=Math.min(f.count,a.start+a.count);for(let v=d,M=g;v<M;v++)ra.fromBufferAttribute(f,v),bf(ra,v,l,s,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function bf(i,e,t,n,s,r,a){let o=Sc.distanceSqToPoint(i);if(o<t){let l=new F;Sc.closestPointToPoint(i,l),l.applyMatrix4(n);let c=s.ray.origin.distanceTo(l);if(c<s.near||c>s.far)return;r.push({distance:c,distanceToRay:Math.sqrt(o),point:l,index:e,face:null,object:a})}}var Ca=class extends Zn{constructor(e,t,n,s,r,a,o,l,c){super(e,t,n,s,r,a,o,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}},ni=class{constructor(){this.type="Curve",this.arcLengthDivisions=200}getPoint(){return console.warn("THREE.Curve: .getPoint() not implemented."),null}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,s=this.getPoint(0),r=0;t.push(0);for(let a=1;a<=e;a++)n=this.getPoint(a/e),r+=n.distanceTo(s),t.push(r),s=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t){let n=this.getLengths(),s=0,r=n.length,a;t?a=t:a=e*n[r-1];let o=0,l=r-1,c;for(;o<=l;)if(s=Math.floor(o+(l-o)/2),c=n[s]-a,c<0)o=s+1;else if(c>0)l=s-1;else{l=s;break}if(s=l,n[s]===a)return s/(r-1);let h=n[s],d=n[s+1]-h,g=(a-h)/d;return(s+g)/(r-1)}getTangent(e,t){let s=e-1e-4,r=e+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),l=t||(a.isVector2?new Me:new F);return l.copy(o).sub(a).normalize(),l}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t){let n=new F,s=[],r=[],a=[],o=new F,l=new Nt;for(let g=0;g<=e;g++){let v=g/e;s[g]=this.getTangentAt(v,new F)}r[0]=new F,a[0]=new F;let c=Number.MAX_VALUE,h=Math.abs(s[0].x),f=Math.abs(s[0].y),d=Math.abs(s[0].z);h<=c&&(c=h,n.set(1,0,0)),f<=c&&(c=f,n.set(0,1,0)),d<=c&&n.set(0,0,1),o.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let g=1;g<=e;g++){if(r[g]=r[g-1].clone(),a[g]=a[g-1].clone(),o.crossVectors(s[g-1],s[g]),o.length()>Number.EPSILON){o.normalize();let v=Math.acos(gn(s[g-1].dot(s[g]),-1,1));r[g].applyMatrix4(l.makeRotationAxis(o,v))}a[g].crossVectors(s[g],r[g])}if(t===!0){let g=Math.acos(gn(r[0].dot(r[e]),-1,1));g/=e,s[0].dot(o.crossVectors(r[0],r[e]))>0&&(g=-g);for(let v=1;v<=e;v++)r[v].applyMatrix4(l.makeRotationAxis(s[v],g*v)),a[v].crossVectors(s[v],r[v])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this}toJSON(){let e={metadata:{version:4.6,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this}},co=class extends ni{constructor(e=0,t=0,n=1,s=1,r=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(e,t){let n=t||new Me,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+e*r,l=this.aX+this.xRadius*Math.cos(o),c=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let h=Math.cos(this.aRotation),f=Math.sin(this.aRotation),d=l-this.aX,g=c-this.aY;l=d*h-g*f+this.aX,c=d*f+g*h+this.aY}return n.set(l,c)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},Ec=class extends co{constructor(e,t,n,s,r,a){super(e,t,n,n,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function nh(){let i=0,e=0,t=0,n=0;function s(r,a,o,l){i=r,e=o,t=-3*r+3*a-2*o-l,n=2*r-2*a+o+l}return{initCatmullRom:function(r,a,o,l,c){s(a,o,c*(o-r),c*(l-a))},initNonuniformCatmullRom:function(r,a,o,l,c,h,f){let d=(a-r)/c-(o-r)/(c+h)+(o-a)/h,g=(o-a)/h-(l-a)/(h+f)+(l-o)/f;d*=h,g*=h,s(a,o,d,g)},calc:function(r){let a=r*r,o=a*r;return i+e*r+t*a+n*o}}}var oa=new F,Jl=new nh,Kl=new nh,Ql=new nh,wc=class extends ni{constructor(e=[],t=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=s}getPoint(e,t=new F){let n=t,s=this.points,r=s.length,a=(r-(this.closed?0:1))*e,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:l===0&&o===r-1&&(o=r-2,l=1);let c,h;this.closed||o>0?c=s[(o-1)%r]:(oa.subVectors(s[0],s[1]).add(s[0]),c=oa);let f=s[o%r],d=s[(o+1)%r];if(this.closed||o+2<r?h=s[(o+2)%r]:(oa.subVectors(s[r-1],s[r-2]).add(s[r-1]),h=oa),this.curveType==="centripetal"||this.curveType==="chordal"){let g=this.curveType==="chordal"?.5:.25,v=Math.pow(c.distanceToSquared(f),g),M=Math.pow(f.distanceToSquared(d),g),x=Math.pow(d.distanceToSquared(h),g);M<1e-4&&(M=1),v<1e-4&&(v=M),x<1e-4&&(x=M),Jl.initNonuniformCatmullRom(c.x,f.x,d.x,h.x,v,M,x),Kl.initNonuniformCatmullRom(c.y,f.y,d.y,h.y,v,M,x),Ql.initNonuniformCatmullRom(c.z,f.z,d.z,h.z,v,M,x)}else this.curveType==="catmullrom"&&(Jl.initCatmullRom(c.x,f.x,d.x,h.x,this.tension),Kl.initCatmullRom(c.y,f.y,d.y,h.y,this.tension),Ql.initCatmullRom(c.z,f.z,d.z,h.z,this.tension));return n.set(Jl.calc(l),Kl.calc(l),Ql.calc(l)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new F().fromArray(s))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function Sf(i,e,t,n,s){let r=(n-e)*.5,a=(s-t)*.5,o=i*i,l=i*o;return(2*t-2*n+r+a)*l+(-3*t+3*n-2*r-a)*o+r*i+t}function Yv(i,e){let t=1-i;return t*t*e}function Zv(i,e){return 2*(1-i)*i*e}function $v(i,e){return i*i*e}function Kr(i,e,t,n){return Yv(i,e)+Zv(i,t)+$v(i,n)}function Jv(i,e){let t=1-i;return t*t*t*e}function Kv(i,e){let t=1-i;return 3*t*t*i*e}function Qv(i,e){return 3*(1-i)*i*i*e}function jv(i,e){return i*i*i*e}function Qr(i,e,t,n,s){return Jv(i,e)+Kv(i,t)+Qv(i,n)+jv(i,s)}var Pa=class extends ni{constructor(e=new Me,t=new Me,n=new Me,s=new Me){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new Me){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Qr(e,s.x,r.x,a.x,o.x),Qr(e,s.y,r.y,a.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Tc=class extends ni{constructor(e=new F,t=new F,n=new F,s=new F){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new F){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Qr(e,s.x,r.x,a.x,o.x),Qr(e,s.y,r.y,a.y,o.y),Qr(e,s.z,r.z,a.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Ia=class extends ni{constructor(e=new Me,t=new Me){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new Me){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new Me){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Ac=class extends ni{constructor(e=new F,t=new F){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new F){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new F){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},La=class extends ni{constructor(e=new Me,t=new Me,n=new Me){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new Me){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(Kr(e,s.x,r.x,a.x),Kr(e,s.y,r.y,a.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Rc=class extends ni{constructor(e=new F,t=new F,n=new F){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new F){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(Kr(e,s.x,r.x,a.x),Kr(e,s.y,r.y,a.y),Kr(e,s.z,r.z,a.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Ua=class extends ni{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new Me){let n=t,s=this.points,r=(s.length-1)*e,a=Math.floor(r),o=r-a,l=s[a===0?a:a-1],c=s[a],h=s[a>s.length-2?s.length-1:a+1],f=s[a>s.length-3?s.length-1:a+2];return n.set(Sf(o,l.x,c.x,h.x,f.x),Sf(o,l.y,c.y,h.y,f.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new Me().fromArray(s))}return this}},Cc=Object.freeze({__proto__:null,ArcCurve:Ec,CatmullRomCurve3:wc,CubicBezierCurve:Pa,CubicBezierCurve3:Tc,EllipseCurve:co,LineCurve:Ia,LineCurve3:Ac,QuadraticBezierCurve:La,QuadraticBezierCurve3:Rc,SplineCurve:Ua}),Pc=class extends ni{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Cc[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let a=s[r]-n,o=this.curves[r],l=o.getLength(),c=l===0?0:1-a/l;return o.getPointAt(c,t)}r++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,s=this.curves.length;n<s;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?e*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?e*a.points.length:e,l=a.getPoints(o);for(let c=0;c<l.length;c++){let h=l[c];n&&n.equals(h)||(t.push(h),n=h)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(s.clone())}return this.autoClose=e.autoClose,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let s=this.curves[t];e.curves.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(new Cc[s.type]().fromJSON(s))}return this}},Rs=class extends Pc{constructor(e){super(),this.type="Path",this.currentPoint=new Me,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new Ia(this.currentPoint.clone(),new Me(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,s){let r=new La(this.currentPoint.clone(),new Me(e,t),new Me(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(e,t,n,s,r,a){let o=new Pa(this.currentPoint.clone(),new Me(e,t),new Me(n,s),new Me(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new Ua(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,s,r,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(e+o,t+l,n,s,r,a),this}absarc(e,t,n,s,r,a){return this.absellipse(e,t,n,n,s,r,a),this}ellipse(e,t,n,s,r,a,o,l){let c=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(e+c,t+h,n,s,r,a,o,l),this}absellipse(e,t,n,s,r,a,o,l){let c=new co(e,t,n,s,r,a,o,l);if(this.curves.length>0){let f=c.getPoint(0);f.equals(this.currentPoint)||this.lineTo(f.x,f.y)}this.curves.push(c);let h=c.getPoint(1);return this.currentPoint.copy(h),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},Cs=class i extends Xt{constructor(e=[new Me(0,-.5),new Me(.5,0),new Me(0,.5)],t=12,n=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:e,segments:t,phiStart:n,phiLength:s},t=Math.floor(t),s=gn(s,0,Math.PI*2);let r=[],a=[],o=[],l=[],c=[],h=1/t,f=new F,d=new Me,g=new F,v=new F,M=new F,x=0,m=0;for(let w=0;w<=e.length-1;w++)switch(w){case 0:x=e[w+1].x-e[w].x,m=e[w+1].y-e[w].y,g.x=m*1,g.y=-x,g.z=m*0,M.copy(g),g.normalize(),l.push(g.x,g.y,g.z);break;case e.length-1:l.push(M.x,M.y,M.z);break;default:x=e[w+1].x-e[w].x,m=e[w+1].y-e[w].y,g.x=m*1,g.y=-x,g.z=m*0,v.copy(g),g.x+=M.x,g.y+=M.y,g.z+=M.z,g.normalize(),l.push(g.x,g.y,g.z),M.copy(v)}for(let w=0;w<=t;w++){let b=n+w*h*s,D=Math.sin(b),G=Math.cos(b);for(let O=0;O<=e.length-1;O++){f.x=e[O].x*D,f.y=e[O].y,f.z=e[O].x*G,a.push(f.x,f.y,f.z),d.x=w/t,d.y=O/(e.length-1),o.push(d.x,d.y);let H=l[3*O+0]*D,J=l[3*O+1],R=l[3*O+0]*G;c.push(H,J,R)}}for(let w=0;w<t;w++)for(let b=0;b<e.length-1;b++){let D=b+w*e.length,G=D,O=D+e.length,H=D+e.length+1,J=D+1;r.push(G,O,J),r.push(H,J,O)}this.setIndex(r),this.setAttribute("position",new gt(a,3)),this.setAttribute("uv",new gt(o,2)),this.setAttribute("normal",new gt(c,3))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.points,e.segments,e.phiStart,e.phiLength)}},Ps=class i extends Cs{constructor(e=1,t=1,n=4,s=8){let r=new Rs;r.absarc(0,-t/2,e,Math.PI*1.5,0),r.absarc(0,t/2,e,0,Math.PI*.5),super(r.getPoints(n),s),this.type="CapsuleGeometry",this.parameters={radius:e,length:t,capSegments:n,radialSegments:s}}static fromJSON(e){return new i(e.radius,e.length,e.capSegments,e.radialSegments)}},_r=class i extends Xt{constructor(e=1,t=32,n=0,s=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:n,thetaLength:s},t=Math.max(3,t);let r=[],a=[],o=[],l=[],c=new F,h=new Me;a.push(0,0,0),o.push(0,0,1),l.push(.5,.5);for(let f=0,d=3;f<=t;f++,d+=3){let g=n+f/t*s;c.x=e*Math.cos(g),c.y=e*Math.sin(g),a.push(c.x,c.y,c.z),o.push(0,0,1),h.x=(a[d]/e+1)/2,h.y=(a[d+1]/e+1)/2,l.push(h.x,h.y)}for(let f=1;f<=t;f++)r.push(f,f+1,0);this.setIndex(r),this.setAttribute("position",new gt(a,3)),this.setAttribute("normal",new gt(o,3)),this.setAttribute("uv",new gt(l,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.segments,e.thetaStart,e.thetaLength)}},Qt=class i extends Xt{constructor(e=1,t=1,n=1,s=32,r=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:l};let c=this;s=Math.floor(s),r=Math.floor(r);let h=[],f=[],d=[],g=[],v=0,M=[],x=n/2,m=0;w(),a===!1&&(e>0&&b(!0),t>0&&b(!1)),this.setIndex(h),this.setAttribute("position",new gt(f,3)),this.setAttribute("normal",new gt(d,3)),this.setAttribute("uv",new gt(g,2));function w(){let D=new F,G=new F,O=0,H=(t-e)/n;for(let J=0;J<=r;J++){let R=[],N=J/r,Y=N*(t-e)+e;for(let le=0;le<=s;le++){let be=le/s,X=be*l+o,K=Math.sin(X),se=Math.cos(X);G.x=Y*K,G.y=-N*n+x,G.z=Y*se,f.push(G.x,G.y,G.z),D.set(K,H,se).normalize(),d.push(D.x,D.y,D.z),g.push(be,1-N),R.push(v++)}M.push(R)}for(let J=0;J<s;J++)for(let R=0;R<r;R++){let N=M[R][J],Y=M[R+1][J],le=M[R+1][J+1],be=M[R][J+1];h.push(N,Y,be),h.push(Y,le,be),O+=6}c.addGroup(m,O,0),m+=O}function b(D){let G=v,O=new Me,H=new F,J=0,R=D===!0?e:t,N=D===!0?1:-1;for(let le=1;le<=s;le++)f.push(0,x*N,0),d.push(0,N,0),g.push(.5,.5),v++;let Y=v;for(let le=0;le<=s;le++){let X=le/s*l+o,K=Math.cos(X),se=Math.sin(X);H.x=R*se,H.y=x*N,H.z=R*K,f.push(H.x,H.y,H.z),d.push(0,N,0),O.x=K*.5+.5,O.y=se*.5*N+.5,g.push(O.x,O.y),v++}for(let le=0;le<s;le++){let be=G+le,X=Y+le;D===!0?h.push(X,X+1,be):h.push(X+1,X,be),J+=3}c.addGroup(m,J,D===!0?1:2),m+=J}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},yr=class i extends Qt{constructor(e=1,t=1,n=32,s=1,r=!1,a=0,o=Math.PI*2){super(0,e,t,n,s,r,a,o),this.type="ConeGeometry",this.parameters={radius:e,height:t,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:a,thetaLength:o}}static fromJSON(e){return new i(e.radius,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},Da=class i extends Xt{constructor(e=[],t=[],n=1,s=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:e,indices:t,radius:n,detail:s};let r=[],a=[];o(s),c(n),h(),this.setAttribute("position",new gt(r,3)),this.setAttribute("normal",new gt(r.slice(),3)),this.setAttribute("uv",new gt(a,2)),s===0?this.computeVertexNormals():this.normalizeNormals();function o(w){let b=new F,D=new F,G=new F;for(let O=0;O<t.length;O+=3)g(t[O+0],b),g(t[O+1],D),g(t[O+2],G),l(b,D,G,w)}function l(w,b,D,G){let O=G+1,H=[];for(let J=0;J<=O;J++){H[J]=[];let R=w.clone().lerp(D,J/O),N=b.clone().lerp(D,J/O),Y=O-J;for(let le=0;le<=Y;le++)le===0&&J===O?H[J][le]=R:H[J][le]=R.clone().lerp(N,le/Y)}for(let J=0;J<O;J++)for(let R=0;R<2*(O-J)-1;R++){let N=Math.floor(R/2);R%2===0?(d(H[J][N+1]),d(H[J+1][N]),d(H[J][N])):(d(H[J][N+1]),d(H[J+1][N+1]),d(H[J+1][N]))}}function c(w){let b=new F;for(let D=0;D<r.length;D+=3)b.x=r[D+0],b.y=r[D+1],b.z=r[D+2],b.normalize().multiplyScalar(w),r[D+0]=b.x,r[D+1]=b.y,r[D+2]=b.z}function h(){let w=new F;for(let b=0;b<r.length;b+=3){w.x=r[b+0],w.y=r[b+1],w.z=r[b+2];let D=x(w)/2/Math.PI+.5,G=m(w)/Math.PI+.5;a.push(D,1-G)}v(),f()}function f(){for(let w=0;w<a.length;w+=6){let b=a[w+0],D=a[w+2],G=a[w+4],O=Math.max(b,D,G),H=Math.min(b,D,G);O>.9&&H<.1&&(b<.2&&(a[w+0]+=1),D<.2&&(a[w+2]+=1),G<.2&&(a[w+4]+=1))}}function d(w){r.push(w.x,w.y,w.z)}function g(w,b){let D=w*3;b.x=e[D+0],b.y=e[D+1],b.z=e[D+2]}function v(){let w=new F,b=new F,D=new F,G=new F,O=new Me,H=new Me,J=new Me;for(let R=0,N=0;R<r.length;R+=9,N+=6){w.set(r[R+0],r[R+1],r[R+2]),b.set(r[R+3],r[R+4],r[R+5]),D.set(r[R+6],r[R+7],r[R+8]),O.set(a[N+0],a[N+1]),H.set(a[N+2],a[N+3]),J.set(a[N+4],a[N+5]),G.copy(w).add(b).add(D).divideScalar(3);let Y=x(G);M(O,N+0,w,Y),M(H,N+2,b,Y),M(J,N+4,D,Y)}}function M(w,b,D,G){G<0&&w.x===1&&(a[b]=w.x-1),D.x===0&&D.z===0&&(a[b]=G/2/Math.PI+.5)}function x(w){return Math.atan2(w.z,-w.x)}function m(w){return Math.atan2(-w.y,Math.sqrt(w.x*w.x+w.z*w.z))}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.vertices,e.indices,e.radius,e.details)}},ho=class i extends Da{constructor(e=1,t=0){let n=(1+Math.sqrt(5))/2,s=1/n,r=[-1,-1,-1,-1,-1,1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,1,1,1,-1,1,1,1,0,-s,-n,0,-s,n,0,s,-n,0,s,n,-s,-n,0,-s,n,0,s,-n,0,s,n,0,-n,0,-s,n,0,-s,-n,0,s,n,0,s],a=[3,11,7,3,7,15,3,15,13,7,19,17,7,17,6,7,6,15,17,4,8,17,8,10,17,10,6,8,0,16,8,16,2,8,2,10,0,12,1,0,1,18,0,18,16,6,10,2,6,2,13,6,13,15,2,16,18,2,18,3,2,3,13,18,1,9,18,9,11,18,11,3,4,14,12,4,12,0,4,0,8,11,9,5,11,5,19,11,19,7,19,5,14,19,14,4,19,4,17,1,12,14,1,14,5,1,5,9];super(r,a,e,t),this.type="DodecahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new i(e.radius,e.detail)}};var ii=class extends Rs{constructor(e){super(e),this.uuid=Ds(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,s=this.holes.length;n<s;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let s=this.holes[t];e.holes.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(new Rs().fromJSON(s))}return this}},e_={triangulate:function(i,e,t=2){let n=e&&e.length,s=n?e[0]*t:i.length,r=Qf(i,0,s,t,!0),a=[];if(!r||r.next===r.prev)return a;let o,l,c,h,f,d,g;if(n&&(r=r_(i,e,r,t)),i.length>80*t){o=c=i[0],l=h=i[1];for(let v=t;v<s;v+=t)f=i[v],d=i[v+1],f<o&&(o=f),d<l&&(l=d),f>c&&(c=f),d>h&&(h=d);g=Math.max(c-o,h-l),g=g!==0?32767/g:0}return uo(r,a,t,o,l,g,0),a}};function Qf(i,e,t,n,s){let r,a;if(s===g_(i,e,t,n)>0)for(r=e;r<t;r+=n)a=Ef(r,i[r],i[r+1],a);else for(r=t-n;r>=e;r-=n)a=Ef(r,i[r],i[r+1],a);return a&&Xa(a,a.next)&&(po(a),a=a.next),a}function Is(i,e){if(!i)return i;e||(e=i);let t=i,n;do if(n=!1,!t.steiner&&(Xa(t,t.next)||en(t.prev,t,t.next)===0)){if(po(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function uo(i,e,t,n,s,r,a){if(!i)return;!a&&r&&h_(i,n,s,r);let o=i,l,c;for(;i.prev!==i.next;){if(l=i.prev,c=i.next,r?n_(i,n,s,r):t_(i)){e.push(l.i/t|0),e.push(i.i/t|0),e.push(c.i/t|0),po(i),i=c.next,o=c.next;continue}if(i=c,i===o){a?a===1?(i=i_(Is(i),e,t),uo(i,e,t,n,s,r,2)):a===2&&s_(i,e,t,n,s,r):uo(Is(i),e,t,n,s,r,1);break}}}function t_(i){let e=i.prev,t=i,n=i.next;if(en(e,t,n)>=0)return!1;let s=e.x,r=t.x,a=n.x,o=e.y,l=t.y,c=n.y,h=s<r?s<a?s:a:r<a?r:a,f=o<l?o<c?o:c:l<c?l:c,d=s>r?s>a?s:a:r>a?r:a,g=o>l?o>c?o:c:l>c?l:c,v=n.next;for(;v!==e;){if(v.x>=h&&v.x<=d&&v.y>=f&&v.y<=g&&cr(s,o,r,l,a,c,v.x,v.y)&&en(v.prev,v,v.next)>=0)return!1;v=v.next}return!0}function n_(i,e,t,n){let s=i.prev,r=i,a=i.next;if(en(s,r,a)>=0)return!1;let o=s.x,l=r.x,c=a.x,h=s.y,f=r.y,d=a.y,g=o<l?o<c?o:c:l<c?l:c,v=h<f?h<d?h:d:f<d?f:d,M=o>l?o>c?o:c:l>c?l:c,x=h>f?h>d?h:d:f>d?f:d,m=Ic(g,v,e,t,n),w=Ic(M,x,e,t,n),b=i.prevZ,D=i.nextZ;for(;b&&b.z>=m&&D&&D.z<=w;){if(b.x>=g&&b.x<=M&&b.y>=v&&b.y<=x&&b!==s&&b!==a&&cr(o,h,l,f,c,d,b.x,b.y)&&en(b.prev,b,b.next)>=0||(b=b.prevZ,D.x>=g&&D.x<=M&&D.y>=v&&D.y<=x&&D!==s&&D!==a&&cr(o,h,l,f,c,d,D.x,D.y)&&en(D.prev,D,D.next)>=0))return!1;D=D.nextZ}for(;b&&b.z>=m;){if(b.x>=g&&b.x<=M&&b.y>=v&&b.y<=x&&b!==s&&b!==a&&cr(o,h,l,f,c,d,b.x,b.y)&&en(b.prev,b,b.next)>=0)return!1;b=b.prevZ}for(;D&&D.z<=w;){if(D.x>=g&&D.x<=M&&D.y>=v&&D.y<=x&&D!==s&&D!==a&&cr(o,h,l,f,c,d,D.x,D.y)&&en(D.prev,D,D.next)>=0)return!1;D=D.nextZ}return!0}function i_(i,e,t){let n=i;do{let s=n.prev,r=n.next.next;!Xa(s,r)&&jf(s,n,n.next,r)&&fo(s,r)&&fo(r,s)&&(e.push(s.i/t|0),e.push(n.i/t|0),e.push(r.i/t|0),po(n),po(n.next),n=i=r),n=n.next}while(n!==i);return Is(n)}function s_(i,e,t,n,s,r){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&d_(a,o)){let l=ed(a,o);a=Is(a,a.next),l=Is(l,l.next),uo(a,e,t,n,s,r,0),uo(l,e,t,n,s,r,0);return}o=o.next}a=a.next}while(a!==i)}function r_(i,e,t,n){let s=[],r,a,o,l,c;for(r=0,a=e.length;r<a;r++)o=e[r]*n,l=r<a-1?e[r+1]*n:i.length,c=Qf(i,o,l,n,!1),c===c.next&&(c.steiner=!0),s.push(f_(c));for(s.sort(o_),r=0;r<s.length;r++)t=a_(s[r],t);return t}function o_(i,e){return i.x-e.x}function a_(i,e){let t=l_(i,e);if(!t)return e;let n=ed(t,i);return Is(n,n.next),Is(t,t.next)}function l_(i,e){let t=e,n=-1/0,s,r=i.x,a=i.y;do{if(a<=t.y&&a>=t.next.y&&t.next.y!==t.y){let d=t.x+(a-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(d<=r&&d>n&&(n=d,s=t.x<t.next.x?t:t.next,d===r))return s}t=t.next}while(t!==e);if(!s)return null;let o=s,l=s.x,c=s.y,h=1/0,f;t=s;do r>=t.x&&t.x>=l&&r!==t.x&&cr(a<c?r:n,a,l,c,a<c?n:r,a,t.x,t.y)&&(f=Math.abs(a-t.y)/(r-t.x),fo(t,i)&&(f<h||f===h&&(t.x>s.x||t.x===s.x&&c_(s,t)))&&(s=t,h=f)),t=t.next;while(t!==o);return s}function c_(i,e){return en(i.prev,i,e.prev)<0&&en(e.next,i,i.next)<0}function h_(i,e,t,n){let s=i;do s.z===0&&(s.z=Ic(s.x,s.y,e,t,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,u_(s)}function u_(i){let e,t,n,s,r,a,o,l,c=1;do{for(t=i,i=null,r=null,a=0;t;){for(a++,n=t,o=0,e=0;e<c&&(o++,n=n.nextZ,!!n);e++);for(l=c;o>0||l>0&&n;)o!==0&&(l===0||!n||t.z<=n.z)?(s=t,t=t.nextZ,o--):(s=n,n=n.nextZ,l--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;t=n}r.nextZ=null,c*=2}while(a>1);return i}function Ic(i,e,t,n,s){return i=(i-t)*s|0,e=(e-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function f_(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function cr(i,e,t,n,s,r,a,o){return(s-a)*(e-o)>=(i-a)*(r-o)&&(i-a)*(n-o)>=(t-a)*(e-o)&&(t-a)*(r-o)>=(s-a)*(n-o)}function d_(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!p_(i,e)&&(fo(i,e)&&fo(e,i)&&m_(i,e)&&(en(i.prev,i,e.prev)||en(i,e.prev,e))||Xa(i,e)&&en(i.prev,i,i.next)>0&&en(e.prev,e,e.next)>0)}function en(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function Xa(i,e){return i.x===e.x&&i.y===e.y}function jf(i,e,t,n){let s=la(en(i,e,t)),r=la(en(i,e,n)),a=la(en(t,n,i)),o=la(en(t,n,e));return!!(s!==r&&a!==o||s===0&&aa(i,t,e)||r===0&&aa(i,n,e)||a===0&&aa(t,i,n)||o===0&&aa(t,e,n))}function aa(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function la(i){return i>0?1:i<0?-1:0}function p_(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&jf(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function fo(i,e){return en(i.prev,i,i.next)<0?en(i,e,i.next)>=0&&en(i,i.prev,e)>=0:en(i,e,i.prev)<0||en(i,i.next,e)<0}function m_(i,e){let t=i,n=!1,s=(i.x+e.x)/2,r=(i.y+e.y)/2;do t.y>r!=t.next.y>r&&t.next.y!==t.y&&s<(t.next.x-t.x)*(r-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==i);return n}function ed(i,e){let t=new Lc(i.i,i.x,i.y),n=new Lc(e.i,e.x,e.y),s=i.next,r=e.prev;return i.next=e,e.prev=i,t.next=s,s.prev=t,n.next=t,t.prev=n,r.next=n,n.prev=r,n}function Ef(i,e,t,n){let s=new Lc(i,e,t);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function po(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function Lc(i,e,t){this.i=i,this.x=e,this.y=t,this.prev=null,this.next=null,this.z=0,this.prevZ=null,this.nextZ=null,this.steiner=!1}function g_(i,e,t,n){let s=0;for(let r=e,a=t-n;r<t;r+=n)s+=(i[a]-i[r])*(i[r+1]+i[a+1]),a=r;return s}var is=class i{static area(e){let t=e.length,n=0;for(let s=t-1,r=0;r<t;s=r++)n+=e[s].x*e[r].y-e[r].x*e[s].y;return n*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let n=[],s=[],r=[];wf(e),Tf(n,e);let a=e.length;t.forEach(wf);for(let l=0;l<t.length;l++)s.push(a),a+=t[l].length,Tf(n,t[l]);let o=e_.triangulate(n,s);for(let l=0;l<o.length;l+=3)r.push(o.slice(l,l+3));return r}};function wf(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function Tf(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var Vi=class i extends Xt{constructor(e=new ii([new Me(.5,.5),new Me(-.5,.5),new Me(-.5,-.5),new Me(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let n=this,s=[],r=[];for(let o=0,l=e.length;o<l;o++){let c=e[o];a(c)}this.setAttribute("position",new gt(s,3)),this.setAttribute("uv",new gt(r,2)),this.computeVertexNormals();function a(o){let l=[],c=t.curveSegments!==void 0?t.curveSegments:12,h=t.steps!==void 0?t.steps:1,f=t.depth!==void 0?t.depth:1,d=t.bevelEnabled!==void 0?t.bevelEnabled:!0,g=t.bevelThickness!==void 0?t.bevelThickness:.2,v=t.bevelSize!==void 0?t.bevelSize:g-.1,M=t.bevelOffset!==void 0?t.bevelOffset:0,x=t.bevelSegments!==void 0?t.bevelSegments:3,m=t.extrudePath,w=t.UVGenerator!==void 0?t.UVGenerator:x_,b,D=!1,G,O,H,J;m&&(b=m.getSpacedPoints(h),D=!0,d=!1,G=m.computeFrenetFrames(h,!1),O=new F,H=new F,J=new F),d||(x=0,g=0,v=0,M=0);let R=o.extractPoints(c),N=R.shape,Y=R.holes;if(!is.isClockWise(N)){N=N.reverse();for(let k=0,Ce=Y.length;k<Ce;k++){let oe=Y[k];is.isClockWise(oe)&&(Y[k]=oe.reverse())}}let be=is.triangulateShape(N,Y),X=N;for(let k=0,Ce=Y.length;k<Ce;k++){let oe=Y[k];N=N.concat(oe)}function K(k,Ce,oe){return Ce||console.error("THREE.ExtrudeGeometry: vec does not exist"),k.clone().addScaledVector(Ce,oe)}let se=N.length,de=be.length;function re(k,Ce,oe){let Ae,ae,je,He=k.x-Ce.x,P=k.y-Ce.y,E=oe.x-k.x,$=oe.y-k.y,_e=He*He+P*P,ue=He*$-P*E;if(Math.abs(ue)>Number.EPSILON){let me=Math.sqrt(_e),We=Math.sqrt(E*E+$*$),Ue=Ce.x-P/me,Ve=Ce.y+He/me,rt=oe.x-$/We,Ke=oe.y+E/We,ye=((rt-Ue)*$-(Ke-Ve)*E)/(He*$-P*E);Ae=Ue+He*ye-k.x,ae=Ve+P*ye-k.y;let Pt=Ae*Ae+ae*ae;if(Pt<=2)return new Me(Ae,ae);je=Math.sqrt(Pt/2)}else{let me=!1;He>Number.EPSILON?E>Number.EPSILON&&(me=!0):He<-Number.EPSILON?E<-Number.EPSILON&&(me=!0):Math.sign(P)===Math.sign($)&&(me=!0),me?(Ae=-P,ae=He,je=Math.sqrt(_e)):(Ae=He,ae=P,je=Math.sqrt(_e/2))}return new Me(Ae/je,ae/je)}let j=[];for(let k=0,Ce=X.length,oe=Ce-1,Ae=k+1;k<Ce;k++,oe++,Ae++)oe===Ce&&(oe=0),Ae===Ce&&(Ae=0),j[k]=re(X[k],X[oe],X[Ae]);let ve=[],he,Ee=j.concat();for(let k=0,Ce=Y.length;k<Ce;k++){let oe=Y[k];he=[];for(let Ae=0,ae=oe.length,je=ae-1,He=Ae+1;Ae<ae;Ae++,je++,He++)je===ae&&(je=0),He===ae&&(He=0),he[Ae]=re(oe[Ae],oe[je],oe[He]);ve.push(he),Ee=Ee.concat(he)}for(let k=0;k<x;k++){let Ce=k/x,oe=g*Math.cos(Ce*Math.PI/2),Ae=v*Math.sin(Ce*Math.PI/2)+M;for(let ae=0,je=X.length;ae<je;ae++){let He=K(X[ae],j[ae],Ae);ke(He.x,He.y,-oe)}for(let ae=0,je=Y.length;ae<je;ae++){let He=Y[ae];he=ve[ae];for(let P=0,E=He.length;P<E;P++){let $=K(He[P],he[P],Ae);ke($.x,$.y,-oe)}}}let ee=v+M;for(let k=0;k<se;k++){let Ce=d?K(N[k],Ee[k],ee):N[k];D?(H.copy(G.normals[0]).multiplyScalar(Ce.x),O.copy(G.binormals[0]).multiplyScalar(Ce.y),J.copy(b[0]).add(H).add(O),ke(J.x,J.y,J.z)):ke(Ce.x,Ce.y,0)}for(let k=1;k<=h;k++)for(let Ce=0;Ce<se;Ce++){let oe=d?K(N[Ce],Ee[Ce],ee):N[Ce];D?(H.copy(G.normals[k]).multiplyScalar(oe.x),O.copy(G.binormals[k]).multiplyScalar(oe.y),J.copy(b[k]).add(H).add(O),ke(J.x,J.y,J.z)):ke(oe.x,oe.y,f/h*k)}for(let k=x-1;k>=0;k--){let Ce=k/x,oe=g*Math.cos(Ce*Math.PI/2),Ae=v*Math.sin(Ce*Math.PI/2)+M;for(let ae=0,je=X.length;ae<je;ae++){let He=K(X[ae],j[ae],Ae);ke(He.x,He.y,f+oe)}for(let ae=0,je=Y.length;ae<je;ae++){let He=Y[ae];he=ve[ae];for(let P=0,E=He.length;P<E;P++){let $=K(He[P],he[P],Ae);D?ke($.x,$.y+b[h-1].y,b[h-1].x+oe):ke($.x,$.y,f+oe)}}}ge(),Ne();function ge(){let k=s.length/3;if(d){let Ce=0,oe=se*Ce;for(let Ae=0;Ae<de;Ae++){let ae=be[Ae];$e(ae[2]+oe,ae[1]+oe,ae[0]+oe)}Ce=h+x*2,oe=se*Ce;for(let Ae=0;Ae<de;Ae++){let ae=be[Ae];$e(ae[0]+oe,ae[1]+oe,ae[2]+oe)}}else{for(let Ce=0;Ce<de;Ce++){let oe=be[Ce];$e(oe[2],oe[1],oe[0])}for(let Ce=0;Ce<de;Ce++){let oe=be[Ce];$e(oe[0]+se*h,oe[1]+se*h,oe[2]+se*h)}}n.addGroup(k,s.length/3-k,0)}function Ne(){let k=s.length/3,Ce=0;Be(X,Ce),Ce+=X.length;for(let oe=0,Ae=Y.length;oe<Ae;oe++){let ae=Y[oe];Be(ae,Ce),Ce+=ae.length}n.addGroup(k,s.length/3-k,1)}function Be(k,Ce){let oe=k.length;for(;--oe>=0;){let Ae=oe,ae=oe-1;ae<0&&(ae=k.length-1);for(let je=0,He=h+x*2;je<He;je++){let P=se*je,E=se*(je+1),$=Ce+Ae+P,_e=Ce+ae+P,ue=Ce+ae+E,me=Ce+Ae+E;ut($,_e,ue,me)}}}function ke(k,Ce,oe){l.push(k),l.push(Ce),l.push(oe)}function $e(k,Ce,oe){Je(k),Je(Ce),Je(oe);let Ae=s.length/3,ae=w.generateTopUV(n,s,Ae-3,Ae-2,Ae-1);nt(ae[0]),nt(ae[1]),nt(ae[2])}function ut(k,Ce,oe,Ae){Je(k),Je(Ce),Je(Ae),Je(Ce),Je(oe),Je(Ae);let ae=s.length/3,je=w.generateSideWallUV(n,s,ae-6,ae-3,ae-2,ae-1);nt(je[0]),nt(je[1]),nt(je[3]),nt(je[1]),nt(je[2]),nt(je[3])}function Je(k){s.push(l[k*3+0]),s.push(l[k*3+1]),s.push(l[k*3+2])}function nt(k){r.push(k.x),r.push(k.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,n=this.parameters.options;return v_(t,n,e)}static fromJSON(e,t){let n=[];for(let r=0,a=e.shapes.length;r<a;r++){let o=t[e.shapes[r]];n.push(o)}let s=e.options.extrudePath;return s!==void 0&&(e.options.extrudePath=new Cc[s.type]().fromJSON(s)),new i(n,e.options)}},x_={generateTopUV:function(i,e,t,n,s){let r=e[t*3],a=e[t*3+1],o=e[n*3],l=e[n*3+1],c=e[s*3],h=e[s*3+1];return[new Me(r,a),new Me(o,l),new Me(c,h)]},generateSideWallUV:function(i,e,t,n,s,r){let a=e[t*3],o=e[t*3+1],l=e[t*3+2],c=e[n*3],h=e[n*3+1],f=e[n*3+2],d=e[s*3],g=e[s*3+1],v=e[s*3+2],M=e[r*3],x=e[r*3+1],m=e[r*3+2];return Math.abs(o-h)<Math.abs(a-c)?[new Me(a,1-l),new Me(c,1-f),new Me(d,1-v),new Me(M,1-m)]:[new Me(o,1-l),new Me(h,1-f),new Me(g,1-v),new Me(x,1-m)]}};function v_(i,e,t){if(t.shapes=[],Array.isArray(i))for(let n=0,s=i.length;n<s;n++){let r=i[n];t.shapes.push(r.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var Na=class i extends Da{constructor(e=1,t=0){let n=[1,0,0,-1,0,0,0,1,0,0,-1,0,0,0,1,0,0,-1],s=[0,2,4,0,4,3,0,3,5,0,5,2,1,2,5,1,5,3,1,3,4,1,4,2];super(n,s,e,t),this.type="OctahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new i(e.radius,e.detail)}};var Fa=class i extends Xt{constructor(e=new ii([new Me(0,.5),new Me(-.5,-.5),new Me(.5,-.5)]),t=12){super(),this.type="ShapeGeometry",this.parameters={shapes:e,curveSegments:t};let n=[],s=[],r=[],a=[],o=0,l=0;if(Array.isArray(e)===!1)c(e);else for(let h=0;h<e.length;h++)c(e[h]),this.addGroup(o,l,h),o+=l,l=0;this.setIndex(n),this.setAttribute("position",new gt(s,3)),this.setAttribute("normal",new gt(r,3)),this.setAttribute("uv",new gt(a,2));function c(h){let f=s.length/3,d=h.extractPoints(t),g=d.shape,v=d.holes;is.isClockWise(g)===!1&&(g=g.reverse());for(let x=0,m=v.length;x<m;x++){let w=v[x];is.isClockWise(w)===!0&&(v[x]=w.reverse())}let M=is.triangulateShape(g,v);for(let x=0,m=v.length;x<m;x++){let w=v[x];g=g.concat(w)}for(let x=0,m=g.length;x<m;x++){let w=g[x];s.push(w.x,w.y,0),r.push(0,0,1),a.push(w.x,w.y)}for(let x=0,m=M.length;x<m;x++){let w=M[x],b=w[0]+f,D=w[1]+f,G=w[2]+f;n.push(b,D,G),l+=3}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes;return __(t,e)}static fromJSON(e,t){let n=[];for(let s=0,r=e.shapes.length;s<r;s++){let a=t[e.shapes[s]];n.push(a)}return new i(n,e.curveSegments)}};function __(i,e){if(e.shapes=[],Array.isArray(i))for(let t=0,n=i.length;t<n;t++){let s=i[t];e.shapes.push(s.uuid)}else e.shapes.push(i.uuid);return e}var Pn=class i extends Xt{constructor(e=1,t=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let l=Math.min(a+o,Math.PI),c=0,h=[],f=new F,d=new F,g=[],v=[],M=[],x=[];for(let m=0;m<=n;m++){let w=[],b=m/n,D=0;m===0&&a===0?D=.5/t:m===n&&l===Math.PI&&(D=-.5/t);for(let G=0;G<=t;G++){let O=G/t;f.x=-e*Math.cos(s+O*r)*Math.sin(a+b*o),f.y=e*Math.cos(a+b*o),f.z=e*Math.sin(s+O*r)*Math.sin(a+b*o),v.push(f.x,f.y,f.z),d.copy(f).normalize(),M.push(d.x,d.y,d.z),x.push(O+D,1-b),w.push(c++)}h.push(w)}for(let m=0;m<n;m++)for(let w=0;w<t;w++){let b=h[m][w+1],D=h[m][w],G=h[m+1][w],O=h[m+1][w+1];(m!==0||a>0)&&g.push(b,D,O),(m!==n-1||l<Math.PI)&&g.push(D,G,O)}this.setIndex(g),this.setAttribute("position",new gt(v,3)),this.setAttribute("normal",new gt(M,3)),this.setAttribute("uv",new gt(x,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};var Mr=class i extends Xt{constructor(e=1,t=.4,n=12,s=48,r=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:n,tubularSegments:s,arc:r},n=Math.floor(n),s=Math.floor(s);let a=[],o=[],l=[],c=[],h=new F,f=new F,d=new F;for(let g=0;g<=n;g++)for(let v=0;v<=s;v++){let M=v/s*r,x=g/n*Math.PI*2;f.x=(e+t*Math.cos(x))*Math.cos(M),f.y=(e+t*Math.cos(x))*Math.sin(M),f.z=t*Math.sin(x),o.push(f.x,f.y,f.z),h.x=e*Math.cos(M),h.y=e*Math.sin(M),d.subVectors(f,h).normalize(),l.push(d.x,d.y,d.z),c.push(v/s),c.push(g/n)}for(let g=1;g<=n;g++)for(let v=1;v<=s;v++){let M=(s+1)*g+v-1,x=(s+1)*(g-1)+v-1,m=(s+1)*(g-1)+v,w=(s+1)*g+v;a.push(M,x,w),a.push(x,m,w)}this.setIndex(a),this.setAttribute("position",new gt(o,3)),this.setAttribute("normal",new gt(l,3)),this.setAttribute("uv",new gt(c,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc)}};var kn=class extends mi{constructor(e){super(),this.isMeshStandardMaterial=!0,this.defines={STANDARD:""},this.type="MeshStandardMaterial",this.color=new at(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new at(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Jc,this.normalScale=new Me(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}};var mo=class extends mi{constructor(e){super(),this.isMeshPhongMaterial=!0,this.type="MeshPhongMaterial",this.color=new at(16777215),this.specular=new at(1118481),this.shininess=30,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new at(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Jc,this.normalScale=new Me(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.combine=Yc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.specular.copy(e.specular),this.shininess=e.shininess,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}};function ca(i,e,t){return!i||!t&&i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function y_(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}var br=class{constructor(e,t,n,s){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,s=t[n],r=t[n-1];n:{e:{let a;t:{i:if(!(e<s)){for(let o=n+2;;){if(s===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=t[++n],e<s)break e}a=t.length;break t}if(!(e>=r)){let o=t[1];e<o&&(n=2,r=o);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(s=r,r=t[--n-1],e>=r)break e}a=n,n=0;break t}break n}for(;n<a;){let o=n+a>>>1;e<t[o]?a=o:n=o+1}if(s=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,e,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s;for(let a=0;a!==s;++a)t[a]=n[r+a];return t}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},Uc=class extends br{constructor(e,t,n,s){super(e,t,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Ru,endingEnd:Ru}}intervalChanged_(e,t,n){let s=this.parameterPositions,r=e-2,a=e+1,o=s[r],l=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case Cu:r=e,o=2*t-n;break;case Pu:r=s.length-2,o=t+s[r]-s[r+1];break;default:r=e,o=n}if(l===void 0)switch(this.getSettings_().endingEnd){case Cu:a=e,l=2*n-t;break;case Pu:a=1,l=n+s[1]-s[0];break;default:a=e-1,l=t}let c=(n-t)*.5,h=this.valueSize;this._weightPrev=c/(t-o),this._weightNext=c/(l-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,h=this._offsetPrev,f=this._offsetNext,d=this._weightPrev,g=this._weightNext,v=(n-t)/(s-t),M=v*v,x=M*v,m=-d*x+2*d*M-d*v,w=(1+d)*x+(-1.5-2*d)*M+(-.5+d)*v+1,b=(-1-g)*x+(1.5+g)*M+.5*v,D=g*x-g*M;for(let G=0;G!==o;++G)r[G]=m*a[h+G]+w*a[c+G]+b*a[l+G]+D*a[f+G];return r}},Dc=class extends br{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,h=(n-t)/(s-t),f=1-h;for(let d=0;d!==o;++d)r[d]=a[c+d]*f+a[l+d]*h;return r}},Nc=class extends br{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e){return this.copySampleValue_(e-1)}},gi=class{constructor(e,t,n,s){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=ca(t,this.TimeBufferType),this.values=ca(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:ca(e.times,Array),values:ca(e.values,Array)};let s=e.getInterpolation();s!==e.DefaultInterpolation&&(n.interpolation=s)}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Nc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new Dc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Uc(this.times,this.values,this.getValueSize(),e)}setInterpolation(e){let t;switch(e){case ua:t=this.InterpolantFactoryMethodDiscrete;break;case fa:t=this.InterpolantFactoryMethodLinear;break;case Al:t=this.InterpolantFactoryMethodSmooth;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return ua;case this.InterpolantFactoryMethodLinear:return fa;case this.InterpolantFactoryMethodSmooth:return Al}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]+=e}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]*=e}return this}trim(e,t){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<e;)++r;for(;a!==-1&&n[a]>t;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,s=this.values,r=n.length;r===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),e=!1);let a=null;for(let o=0;o!==r;o++){let l=n[o];if(typeof l=="number"&&isNaN(l)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,o,l),e=!1;break}if(a!==null&&a>l){console.error("THREE.KeyframeTrack: Out of order keys.",this,o,l,a),e=!1;break}a=l}if(s!==void 0&&y_(s))for(let o=0,l=s.length;o!==l;++o){let c=s[o];if(isNaN(c)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,o,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===Al,r=e.length-1,a=1;for(let o=1;o<r;++o){let l=!1,c=e[o],h=e[o+1];if(c!==h&&(o!==1||c!==e[0]))if(s)l=!0;else{let f=o*n,d=f-n,g=f+n;for(let v=0;v!==n;++v){let M=t[f+v];if(M!==t[d+v]||M!==t[g+v]){l=!0;break}}}if(l){if(o!==a){e[a]=e[o];let f=o*n,d=a*n;for(let g=0;g!==n;++g)t[d+g]=t[f+g]}++a}}if(r>0){e[a]=e[r];for(let o=r*n,l=a*n,c=0;c!==n;++c)t[l+c]=t[o+c];++a}return a!==e.length?(this.times=e.slice(0,a),this.values=t.slice(0,a*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,s=new n(this.name,e,t);return s.createInterpolant=this.createInterpolant,s}};gi.prototype.TimeBufferType=Float32Array;gi.prototype.ValueBufferType=Float32Array;gi.prototype.DefaultInterpolation=fa;var Ls=class extends gi{};Ls.prototype.ValueTypeName="bool";Ls.prototype.ValueBufferType=Array;Ls.prototype.DefaultInterpolation=ua;Ls.prototype.InterpolantFactoryMethodLinear=void 0;Ls.prototype.InterpolantFactoryMethodSmooth=void 0;var Fc=class extends gi{};Fc.prototype.ValueTypeName="color";var Oc=class extends gi{};Oc.prototype.ValueTypeName="number";var Bc=class extends br{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(n-t)/(s-t),c=e*o;for(let h=c+o;c!==h;c+=4)Ft.slerpFlat(r,0,a,c-o,a,c,l);return r}},go=class extends gi{InterpolantFactoryMethodLinear(e){return new Bc(this.times,this.values,this.getValueSize(),e)}};go.prototype.ValueTypeName="quaternion";go.prototype.DefaultInterpolation=fa;go.prototype.InterpolantFactoryMethodSmooth=void 0;var Us=class extends gi{};Us.prototype.ValueTypeName="string";Us.prototype.ValueBufferType=Array;Us.prototype.DefaultInterpolation=ua;Us.prototype.InterpolantFactoryMethodLinear=void 0;Us.prototype.InterpolantFactoryMethodSmooth=void 0;var zc=class extends gi{};zc.prototype.ValueTypeName="vector";var Af={enabled:!1,files:{},add:function(i,e){this.enabled!==!1&&(this.files[i]=e)},get:function(i){if(this.enabled!==!1)return this.files[i]},remove:function(i){delete this.files[i]},clear:function(){this.files={}}},Hc=class{constructor(e,t,n){let s=this,r=!1,a=0,o=0,l,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this.itemStart=function(h){o++,r===!1&&s.onStart!==void 0&&s.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,s.onProgress!==void 0&&s.onProgress(h,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return l?l(h):h},this.setURLModifier=function(h){return l=h,this},this.addHandler=function(h,f){return c.push(h,f),this},this.removeHandler=function(h){let f=c.indexOf(h);return f!==-1&&c.splice(f,2),this},this.getHandler=function(h){for(let f=0,d=c.length;f<d;f+=2){let g=c[f],v=c[f+1];if(g.global&&(g.lastIndex=0),g.test(h))return v}return null}}},M_=new Hc,xo=class{constructor(e){this.manager=e!==void 0?e:M_,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(e,t){let n=this;return new Promise(function(s,r){n.load(e,s,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}};xo.DEFAULT_MATERIAL_NAME="__DEFAULT";var kc=class extends xo{constructor(e){super(e)}load(e,t,n,s){this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,a=Af.get(e);if(a!==void 0)return r.manager.itemStart(e),setTimeout(function(){t&&t(a),r.manager.itemEnd(e)},0),a;let o=no("img");function l(){h(),Af.add(e,this),t&&t(this),r.manager.itemEnd(e)}function c(f){h(),s&&s(f),r.manager.itemError(e),r.manager.itemEnd(e)}function h(){o.removeEventListener("load",l,!1),o.removeEventListener("error",c,!1)}return o.addEventListener("load",l,!1),o.addEventListener("error",c,!1),e.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),r.manager.itemStart(e),o.src=e,o}};var Oa=class extends xo{constructor(e){super(e)}load(e,t,n,s){let r=new Zn,a=new kc(this.manager);return a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(e,function(o){r.image=o,r.needsUpdate=!0,t!==void 0&&t(r)},n,s),r}},vo=class extends Cn{constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new at(e),this.intensity=t}dispose(){}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,this.groundColor!==void 0&&(t.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(t.object.distance=this.distance),this.angle!==void 0&&(t.object.angle=this.angle),this.decay!==void 0&&(t.object.decay=this.decay),this.penumbra!==void 0&&(t.object.penumbra=this.penumbra),this.shadow!==void 0&&(t.object.shadow=this.shadow.toJSON()),t}},Ba=class extends vo{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Cn.DEFAULT_UP),this.updateMatrix(),this.groundColor=new at(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}},jl=new Nt,Rf=new F,Cf=new F,za=class{constructor(e){this.camera=e,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Me(512,512),this.map=null,this.mapPass=null,this.matrix=new Nt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new ro,this._frameExtents=new Me(1,1),this._viewportCount=1,this._viewports=[new Kt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera,n=this.matrix;Rf.setFromMatrixPosition(e.matrixWorld),t.position.copy(Rf),Cf.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Cf),t.updateMatrixWorld(),jl.multiplyMatrices(t.projectionMatrix,t.matrixWorldInverse),this._frustum.setFromProjectionMatrix(jl),n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(jl)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.bias=e.bias,this.radius=e.radius,this.mapSize.copy(e.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return this.bias!==0&&(e.bias=this.bias),this.normalBias!==0&&(e.normalBias=this.normalBias),this.radius!==1&&(e.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(e.mapSize=this.mapSize.toArray()),e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}};var Pf=new Nt,qr=new F,ec=new F,Vc=class extends za{constructor(){super(new An(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new Me(4,2),this._viewportCount=6,this._viewports=[new Kt(2,1,1,1),new Kt(0,1,1,1),new Kt(3,1,1,1),new Kt(1,1,1,1),new Kt(3,0,1,1),new Kt(1,0,1,1)],this._cubeDirections=[new F(1,0,0),new F(-1,0,0),new F(0,0,1),new F(0,0,-1),new F(0,1,0),new F(0,-1,0)],this._cubeUps=[new F(0,1,0),new F(0,1,0),new F(0,1,0),new F(0,1,0),new F(0,0,1),new F(0,0,-1)]}updateMatrices(e,t=0){let n=this.camera,s=this.matrix,r=e.distance||n.far;r!==n.far&&(n.far=r,n.updateProjectionMatrix()),qr.setFromMatrixPosition(e.matrixWorld),n.position.copy(qr),ec.copy(n.position),ec.add(this._cubeDirections[t]),n.up.copy(this._cubeUps[t]),n.lookAt(ec),n.updateMatrixWorld(),s.makeTranslation(-qr.x,-qr.y,-qr.z),Pf.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse),this._frustum.setFromProjectionMatrix(Pf)}},as=class extends vo{constructor(e,t,n=0,s=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=s,this.shadow=new Vc}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}},Gc=class extends za{constructor(){super(new wa(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Ha=class extends vo{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Cn.DEFAULT_UP),this.updateMatrix(),this.target=new Cn,this.shadow=new Gc}dispose(){this.shadow.dispose()}copy(e){return super.copy(e),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}};var _o=class extends Xt{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}};var ih="\\[\\]\\.:\\/",b_=new RegExp("["+ih+"]","g"),sh="[^"+ih+"]",S_="[^"+ih.replace("\\.","")+"]",E_=/((?:WC+[\/:])*)/.source.replace("WC",sh),w_=/(WCOD+)?/.source.replace("WCOD",S_),T_=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",sh),A_=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",sh),R_=new RegExp("^"+E_+w_+T_+A_+"$"),C_=["material","materials","bones","map"],Wc=class{constructor(e,t,n){let s=n||Jt.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,s)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Jt=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(b_,"")}static parseTrackName(e){let t=R_.exec(e);if(t===null)throw new Error("PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);C_.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===t||o.uuid===t)return o;let l=n(o.children);if(l)return l}return null},s=n(e.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)e[t++]=n[s]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,s=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let h=0;h<e.length;h++)if(e[h].name===c){c=h;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let a=e[s];if(a===void 0){let c=t.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+c+"."+s+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.needsUpdate!==void 0?o=this.Versioning.NeedsUpdate:e.matrixWorldNeedsUpdate!==void 0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!e.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Jt.Composite=Wc;Jt.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Jt.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Jt.prototype.GetterByBindingType=[Jt.prototype._getValue_direct,Jt.prototype._getValue_array,Jt.prototype._getValue_arrayElement,Jt.prototype._getValue_toArray];Jt.prototype.SetterByBindingTypeAndVersioning=[[Jt.prototype._setValue_direct,Jt.prototype._setValue_direct_setNeedsUpdate,Jt.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Jt.prototype._setValue_array,Jt.prototype._setValue_array_setNeedsUpdate,Jt.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Jt.prototype._setValue_arrayElement,Jt.prototype._setValue_arrayElement_setNeedsUpdate,Jt.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Jt.prototype._setValue_fromArray,Jt.prototype._setValue_fromArray_setNeedsUpdate,Jt.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var J_=new Float32Array(1);var ka=class{constructor(e,t,n=0,s=1/0){this.ray=new io(e,t),this.near=n,this.far=s,this.camera=null,this.layers=new so,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(e,t){this.ray.set(e,t)}setFromCamera(e,t){t.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(t.matrixWorld),this.ray.direction.set(e.x,e.y,.5).unproject(t).sub(this.ray.origin).normalize(),this.camera=t):t.isOrthographicCamera?(this.ray.origin.set(e.x,e.y,(t.near+t.far)/(t.near-t.far)).unproject(t),this.ray.direction.set(0,0,-1).transformDirection(t.matrixWorld),this.camera=t):console.error("THREE.Raycaster: Unsupported camera type: "+t.type)}intersectObject(e,t=!0,n=[]){return Xc(e,this,n,t),n.sort(If),n}intersectObjects(e,t=!0,n=[]){for(let s=0,r=e.length;s<r;s++)Xc(e[s],this,n,t);return n.sort(If),n}};function If(i,e){return i.distance-e.distance}function Xc(i,e,t,n){if(i.layers.test(e.layers)&&i.raycast(e,t),n===!0){let s=i.children;for(let r=0,a=s.length;r<a;r++)Xc(s[r],e,t,!0)}}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"160"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="160");function Er(i,e=!1){let t=i[0].index!==null,n=new Set(Object.keys(i[0].attributes)),s=new Set(Object.keys(i[0].morphAttributes)),r={},a={},o=i[0].morphTargetsRelative,l=new Xt,c=0;for(let h=0;h<i.length;++h){let f=i[h],d=0;if(t!==(f.index!==null))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". All geometries must have compatible attributes; make sure index attribute exists among all geometries, or in none of them."),null;for(let g in f.attributes){if(!n.has(g))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+'. All geometries must have compatible attributes; make sure "'+g+'" attribute exists among all geometries, or in none of them.'),null;r[g]===void 0&&(r[g]=[]),r[g].push(f.attributes[g]),d++}if(d!==n.size)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". Make sure all geometries have the same number of attributes."),null;if(o!==f.morphTargetsRelative)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". .morphTargetsRelative must be consistent throughout all geometries."),null;for(let g in f.morphAttributes){if(!s.has(g))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+".  .morphAttributes must be consistent throughout all geometries."),null;a[g]===void 0&&(a[g]=[]),a[g].push(f.morphAttributes[g])}if(e){let g;if(t)g=f.index.count;else if(f.attributes.position!==void 0)g=f.attributes.position.count;else return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". The geometry must have either an index or a position attribute"),null;l.addGroup(c,g,h),c+=g}}if(t){let h=0,f=[];for(let d=0;d<i.length;++d){let g=i[d].index;for(let v=0;v<g.count;++v)f.push(g.getX(v)+h);h+=i[d].attributes.position.count}l.setIndex(f)}for(let h in r){let f=td(r[h]);if(!f)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+h+" attribute."),null;l.setAttribute(h,f)}for(let h in a){let f=a[h][0].length;if(f===0)break;l.morphAttributes=l.morphAttributes||{},l.morphAttributes[h]=[];for(let d=0;d<f;++d){let g=[];for(let M=0;M<a[h].length;++M)g.push(a[h][M][d]);let v=td(g);if(!v)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+h+" morphAttribute."),null;l.morphAttributes[h].push(v)}}return l}function td(i){let e,t,n,s=-1,r=0;for(let c=0;c<i.length;++c){let h=i[c];if(h.isInterleavedBufferAttribute)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. InterleavedBufferAttributes are not supported."),null;if(e===void 0&&(e=h.array.constructor),e!==h.array.constructor)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.array must be of consistent array types across matching attributes."),null;if(t===void 0&&(t=h.itemSize),t!==h.itemSize)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.itemSize must be consistent across matching attributes."),null;if(n===void 0&&(n=h.normalized),n!==h.normalized)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.normalized must be consistent across matching attributes."),null;if(s===-1&&(s=h.gpuType),s!==h.gpuType)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.gpuType must be consistent across matching attributes."),null;r+=h.array.length}let a=new e(r),o=0;for(let c=0;c<i.length;++c)a.set(i[c].array,o),o+=i[c].array.length;let l=new tn(a,t,n);return s!==void 0&&(l.gpuType=s),l}var wr=class i extends Ct{constructor(){let e=i.SkyShader,t=new En({name:e.name,uniforms:eh.clone(e.uniforms),vertexShader:e.vertexShader,fragmentShader:e.fragmentShader,side:Rn,depthWrite:!1});super(new It(1,1,1),t),this.isSky=!0}};wr.SkyShader={name:"SkyShader",uniforms:{turbidity:{value:2},rayleigh:{value:1},mieCoefficient:{value:.005},mieDirectionalG:{value:.8},sunPosition:{value:new F},up:{value:new F(0,1,0)}},vertexShader:`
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

		}`};var yo=class{constructor(e){qi(this,"m_w",123456789);qi(this,"m_z",987654321);qi(this,"mask",4294967295);this.m_w=123456789+e&this.mask,this.m_z=987654321-e&this.mask}random(e=1,t=0){this.m_z=36969*(this.m_z&65535)+(this.m_z>>16)&this.mask,this.m_w=18e3*(this.m_w&65535)+(this.m_w>>16)&this.mask;let n=(this.m_z<<16)+(this.m_w&65535)>>>0;return n/=4294967296,(e-t)*n+t}};var Tr=class{constructor(e=new F,t=new Sn,n=0,s=0,r=0,a=0,o=0){this.origin=e.clone(),this.orientation=t.clone(),this.length=n,this.radius=s,this.level=r,this.sectionCount=a,this.segmentCount=o}};var nd={Birch:"birch",Oak:"oak",Pine:"pine",Willow:"willow"},Ya={Single:"single",Double:"double"},id={Ash:"ash",Aspen:"aspen",Pine:"pine",Oak:"oak"},Ar={Deciduous:"deciduous",Evergreen:"evergreen"};var Ns=class{constructor(){this.seed=0,this.type=Ar.Deciduous,this.bark={type:nd.Oak,tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},this.branch={levels:3,angle:{1:70,2:60,3:60},children:{0:7,1:7,2:5},force:{direction:{x:0,y:1,z:0},strength:.01},gnarliness:{0:.15,1:.2,2:.3,3:.02},length:{0:20,1:20,2:10,3:1},radius:{0:1.5,1:.7,2:.7,3:.7},sections:{0:12,1:10,2:8,3:6},segments:{0:8,1:6,2:4,3:3},start:{1:.4,2:.3,3:.3},taper:{0:.7,1:.7,2:.7,3:.7},twist:{0:0,1:0,2:0,3:0}},this.leaves={type:id.Oak,billboard:Ya.Double,angle:10,count:1,start:0,size:2.5,sizeVariance:.7,tint:16777215,alphaTest:.5},this.trellis={enabled:!1,position:{x:0,y:0,z:-2},width:10,height:20,spacing:2,force:{strength:.02,maxDistance:3,falloff:1},cylinderRadius:.05,visible:!0,color:9127187}}copy(e,t=this){for(let n in e)e.hasOwnProperty(n)&&t.hasOwnProperty(n)&&(typeof e[n]=="object"&&e[n]!==null?this.copy(e[n],t[n]):t[n]=e[n])}};var sd={seed:26867,type:"deciduous",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:2,angle:{"1":48,"2":75,"3":60},children:{"0":10,"1":3,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.02},gnarliness:{"0":.11,"1":.09,"2":.05,"3":.09},length:{"0":23.87,"1":18,"2":5.59,"3":4.6},radius:{"0":.81,"1":.56,"2":.76,"3":.7},sections:{"0":12,"1":10,"2":10,"3":10},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.53,"2":.33,"3":0},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":.3,"1":-.07,"2":0,"3":0}},leaves:{type:"ash",billboard:"double",angle:55,count:30,start:0,size:2.05,sizeVariance:.717,tint:16777215,alphaTest:.5},trellis:{enabled:!1}};var rd={seed:36330,type:"deciduous",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:3,angle:{"1":48,"2":75,"3":60},children:{"0":7,"1":4,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.06},gnarliness:{"0":.03,"1":.25,"2":.2,"3":.09},length:{"0":43.47,"1":27.14,"2":9.51,"3":4.6},radius:{"0":2,"1":.63,"2":.76,"3":.7},sections:{"0":12,"1":8,"2":6,"3":4},segments:{"0":12,"1":6,"2":4,"3":3},start:{"1":.23,"2":.33,"3":0},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":.09,"1":-.07,"2":0,"3":0}},leaves:{type:"ash",billboard:"double",angle:55,count:16,start:0,size:2.67,sizeVariance:.72,tint:16777215,alphaTest:.5},trellis:{enabled:!1}};var od={seed:29919,type:"deciduous",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:3,angle:{"1":39,"2":39,"3":51},children:{"0":10,"1":4,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.010869565217391311},gnarliness:{"0":-.05,"1":.2,"2":.16,"3":.049999999999999996},length:{"0":45,"1":29.42,"2":15.3,"3":4.6},radius:{"0":3.03,"1":.53,"2":.79,"3":1.11},sections:{"0":12,"1":8,"2":6,"3":4},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.32,"2":.34,"3":0},taper:{"0":.7,"1":.6199999999999999,"2":.7599999999999999,"3":0},twist:{"0":.09,"1":-.07,"2":0,"3":0}},leaves:{type:"ash",billboard:"double",angle:30,count:10,start:.01,size:4.62,sizeVariance:.72,tint:16777215,alphaTest:.5},trellis:{enabled:!1}};var ad={seed:36330,type:"deciduous",bark:{type:"birch",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:2,angle:{"1":70,"2":35,"3":7},children:{"0":4,"1":3,"2":3},force:{direction:{x:0,y:1,z:0},strength:.010869565217391311},gnarliness:{"0":.04,"1":-.010000000000000007,"2":.12,"3":.02},length:{"0":23.99,"1":3.36,"2":7.699999999999999,"3":1},radius:{"0":.36999999999999994,"1":.41,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.44999999999999996,"2":.32999999999999996,"3":0},taper:{"0":.37,"1":.13,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"aspen",billboard:"double",angle:30,count:13,start:.2,size:2.5,sizeVariance:.7,tint:16775778,alphaTest:.5},trellis:{enabled:!1}};var ld={seed:18020,type:"deciduous",bark:{type:"birch",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:2,angle:{"1":75,"2":32,"3":7},children:{"0":10,"1":3,"2":3},force:{direction:{x:0,y:1,z:0},strength:.0148},gnarliness:{"0":.05,"1":.12,"2":.12,"3":.02},length:{"0":50,"1":6.07,"2":11.19,"3":1},radius:{"0":.72,"1":.41,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.59,"2":.35,"3":0},taper:{"0":.37,"1":.13,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"aspen",billboard:"double",angle:30,count:11,start:.124,size:2.5,sizeVariance:.7,tint:16775778,alphaTest:.5},trellis:{enabled:!1}};var cd={seed:30631,type:"deciduous",bark:{type:"birch",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:2,angle:{"1":47,"2":63,"3":7},children:{"0":10,"1":6,"2":0},force:{direction:{x:0,y:1,z:0},strength:.021739130434782622},gnarliness:{"0":.05,"1":-.030000000000000006,"2":.12,"3":.02},length:{"0":69.60000000000001,"1":18.56,"2":11.19,"3":1},radius:{"0":1.11,"1":.5800000000000001,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.62,"2":.049999999999999975,"3":0},taper:{"0":.7000000000000001,"1":.13,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"aspen",billboard:"double",angle:36,count:20,start:.15217391304347827,size:3.4782608695652173,sizeVariance:.7,tint:16580390,alphaTest:.5},trellis:{enabled:!1}};var hd={seed:45590,type:"deciduous",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:3,angle:{"1":21.521739130434785,"2":62.608695652173914,"3":60},children:{"0":7,"1":3,"2":2},force:{direction:{x:0,y:1,z:0},strength:-.02},gnarliness:{"0":.11,"1":.09,"2":.05,"3":.09},length:{"0":.1,"1":15.302173913043479,"2":5.59,"3":4.6},radius:{"0":.5793478260869566,"1":.9521739130434783,"2":.76,"3":.7},sections:{"0":6,"1":6,"2":10,"3":10},segments:{"0":4,"1":4,"2":4,"3":3},start:{"1":.53,"2":.33,"3":0},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":.3,"1":-.07,"2":0,"3":0}},leaves:{type:"ash",billboard:"double",angle:55,count:12,start:0,size:2.4456521739130435,sizeVariance:.717,tint:14745557,alphaTest:.5},trellis:{enabled:!1}};var ud={seed:45590,type:"deciduous",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:2,angle:{"1":19.565217391304348,"2":27.39130434782609,"3":60},children:{"0":10,"1":3,"2":2},force:{direction:{x:0,y:1,z:0},strength:-.02},gnarliness:{"0":.021739130434782594,"1":.10869565217391308,"2":.05,"3":.09},length:{"0":.1,"1":19.645652173913046,"2":7.701086956521739,"3":4.6},radius:{"0":.5793478260869566,"1":.9521739130434783,"2":.76,"3":.7},sections:{"0":3,"1":4,"2":10,"3":10},segments:{"0":4,"1":4,"2":4,"3":3},start:{"1":.6413043478260869,"2":.7065217391304348,"3":0},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":.3586956521739131,"1":-.043478260869565244,"2":0,"3":0}},leaves:{type:"aspen",billboard:"double",angle:55,count:7,start:0,size:2.4456521739130435,sizeVariance:.717,tint:14745557,alphaTest:.5},trellis:{enabled:!1}};var fd={seed:31343,type:"evergreen",bark:{type:"oak",tint:13552830,flatShading:!1,textured:!0,textureScale:{x:.5,y:5}},branch:{levels:3,angle:{"1":66.52173913043478,"2":52.82608695652174,"3":0},children:{"0":13,"1":4,"2":4},force:{direction:{x:0,y:1,z:0},strength:-.007},gnarliness:{"0":.05434782608695654,"1":.06521739130434778,"2":.05,"3":.09},length:{"0":10.958695652173914,"1":21.81739130434783,"2":13.130434782608695,"3":5.529347826086957},radius:{"0":.5793478260869566,"1":.9521739130434783,"2":.6858695652173914,"3":.7391304347826086},sections:{"0":4,"1":3,"2":3,"3":10},segments:{"0":3,"1":3,"2":3,"3":3},start:{"1":.14130434782608695,"2":.29347826086956524,"3":0},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":.3,"1":-.03260869565217389,"2":0,"3":0}},leaves:{type:"pine",billboard:"double",angle:54,count:3,start:.15217391304347827,size:3.0434782608695654,sizeVariance:.45652173913043476,tint:10339327,alphaTest:.5},trellis:{enabled:!1}};var dd={seed:30895,type:"deciduous",bark:{type:"oak",tint:16774097,flatShading:!1,textured:!0,textureScale:{x:1,y:10}},branch:{levels:3,angle:{"1":54,"2":58,"3":32},children:{"0":4,"1":2,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.01},gnarliness:{"0":.07,"1":-.08,"2":.11,"3":.09},length:{"0":28.08,"1":4.55,"2":9.78,"3":7.16},radius:{"0":1,"1":1.02,"2":.69,"3":1.19},sections:{"0":16,"1":9,"2":8,"3":1},segments:{"0":7,"1":5,"2":3,"3":3},start:{"1":.49,"2":.06,"3":.12},taper:{"0":.73,"1":.42,"2":.69,"3":.75},twist:{"0":-.23,"1":.42,"2":0,"3":0}},leaves:{type:"oak",billboard:"double",angle:42,count:14,start:.16,size:1.38,sizeVariance:.7,tint:14013901,alphaTest:.5},trellis:{enabled:!1}};var pd={seed:35729,type:"deciduous",bark:{type:"oak",tint:16774097,flatShading:!1,textured:!0,textureScale:{x:1,y:10}},branch:{levels:3,angle:{"1":54,"2":58,"3":32},children:{"0":6,"1":4,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.01},gnarliness:{"0":0,"1":-.1,"2":-.15,"3":.09},length:{"0":37.24,"1":11.08,"2":12.39,"3":7.16},radius:{"0":1.41,"1":.9,"2":.69,"3":1.19},sections:{"0":8,"1":6,"2":3,"3":1},segments:{"0":7,"1":5,"2":3,"3":3},start:{"1":.49,"2":.06,"3":.12},taper:{"0":.73,"1":.42,"2":.69,"3":.75},twist:{"0":-.23,"1":.42,"2":0,"3":0}},leaves:{type:"oak",billboard:"double",angle:42,count:18,start:.16,size:2.5,sizeVariance:.7,tint:14013901,alphaTest:.5},trellis:{enabled:!1}};var md={seed:23399,type:"deciduous",bark:{type:"oak",tint:16774097,flatShading:!1,textured:!0,textureScale:{x:1,y:10}},branch:{levels:3,angle:{"1":54,"2":43,"3":32},children:{"0":9,"1":5,"2":3},force:{direction:{x:0,y:1,z:0},strength:-.025},gnarliness:{"0":-.04,"1":.16,"2":-.06,"3":.09},length:{"0":47.7,"1":29.39,"2":17.62,"3":7.16},radius:{"0":3,"1":.69,"2":.69,"3":1.19},sections:{"0":16,"1":9,"2":8,"3":3},segments:{"0":12,"1":5,"2":3,"3":3},start:{"1":.35,"2":.1,"3":0},taper:{"0":.73,"1":.42,"2":.69,"3":.75},twist:{"0":-.23,"1":.42,"2":0,"3":0}},leaves:{type:"oak",billboard:"double",angle:36,count:10,start:.16,size:4.5,sizeVariance:.7,tint:14013901,alphaTest:.5},trellis:{enabled:!1}};var gd={seed:11744,type:"evergreen",bark:{type:"pine",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:1,angle:{"1":117,"2":60,"3":60},children:{"0":91,"1":7,"2":5},force:{direction:{x:0,y:1,z:0},strength:0},gnarliness:{"0":.05,"1":.08,"2":0,"3":0},length:{"0":39.55,"1":12.12,"2":10,"3":1},radius:{"0":.55,"1":.41,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.16,"2":.3,"3":.3},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"pine",billboard:"double",angle:10,count:21,start:0,size:.965,sizeVariance:.7,tint:16777215,alphaTest:.3},trellis:{enabled:!1}};var xd={seed:13977,type:"evergreen",bark:{type:"pine",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:1,angle:{"1":110,"2":16,"3":60},children:{"0":82,"1":3,"2":5},force:{direction:{x:0,y:1,z:0},strength:-.003},gnarliness:{"0":.05,"1":.08,"2":0,"3":0},length:{"0":50,"1":23.87,"2":14.08,"3":1},radius:{"0":1.05,"1":.36,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.27,"2":.14,"3":.3},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"pine",billboard:"double",angle:39,count:30,start:.09,size:1.435,sizeVariance:.201,tint:16777215,alphaTest:.3},trellis:{enabled:!1}};var vd={seed:44166,type:"evergreen",bark:{type:"pine",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:1}},branch:{levels:1,angle:{"1":129.1304347826087,"2":16,"3":60},children:{"0":100,"1":3,"2":0},force:{direction:{x:0,y:1,z:0},strength:.009000000000000001},gnarliness:{"0":.05,"1":.08,"2":0,"3":0},length:{"0":65.25217391304348,"1":34.84782608695652,"2":27.246739130434783,"3":1},radius:{"0":1.271739130434783,"1":.366304347826087,"2":.7,"3":.7},sections:{"0":12,"1":10,"2":8,"3":6},segments:{"0":8,"1":6,"2":4,"3":3},start:{"1":.29347826086956524,"2":.14,"3":.3},taper:{"0":.7,"1":.7,"2":.7,"3":.7},twist:{"0":0,"1":0,"2":0,"3":0}},leaves:{type:"pine",billboard:"double",angle:17,count:18,start:.07608695652173914,size:2.608695652173913,sizeVariance:.201,tint:16777215,alphaTest:.3},trellis:{enabled:!1}};var _d={seed:41563,type:"deciduous",bark:{type:"oak",tint:16777215,flatShading:!1,textured:!0,textureScale:{x:1,y:8}},branch:{levels:3,angle:{"1":26,"2":79,"3":0},children:{"0":7,"1":5,"2":1},force:{direction:{x:0,y:1,z:0},strength:.026},gnarliness:{"0":0,"1":.02,"2":-.41,"3":.09},length:{"0":4.8,"1":16.9,"2":11.3,"3":11.1},radius:{"0":.27,"1":.71,"2":.84,"3":.48},sections:{"0":6,"1":12,"2":10,"3":4},segments:{"0":3,"1":3,"2":3,"3":3},start:{"1":.19,"2":.1,"3":.06},taper:{"0":.6,"1":.5,"2":.5,"3":.5},twist:{"0":-.02,"1":-.01,"2":.09,"3":0}},leaves:{type:"ash",billboard:"single",angle:30,count:13,start:0,size:1.7,sizeVariance:.5,tint:15204310,alphaTest:.5},trellis:{enabled:!0,position:{x:0,y:0,z:1.3},width:20,height:32,spacing:4,force:{strength:.014,maxDistance:18.2,falloff:1.3},cylinderRadius:.08,visible:!0,color:5519173}};var q_={"Ash Small":sd,"Ash Medium":rd,"Ash Large":od,"Aspen Small":ad,"Aspen Medium":ld,"Aspen Large":cd,"Bush 1":hd,"Bush 2":ud,"Bush 3":fd,"Oak Small":dd,"Oak Medium":pd,"Oak Large":md,"Pine Small":gd,"Pine Medium":xd,"Pine Large":vd,Trellis:_d};function yd(i){let e=q_[i];return e?structuredClone(e):new Ns}function Mo(){return null}function Md(){return null}var Za=class extends Yn{constructor(e){super(),this.name="Trellis",this.options=e,this.material=null,this.hCylinderGeo=null,this.vCylinderGeo=null}generate(){let e=this.options;this.dispose(),this.material=new kn({color:e.color,roughness:.8}),this.hCylinderGeo=new Qt(e.cylinderRadius,e.cylinderRadius,e.width,8),this.hCylinderGeo.rotateZ(Math.PI/2),this.vCylinderGeo=new Qt(e.cylinderRadius,e.cylinderRadius,e.height,8);let t=Math.floor(e.height/e.spacing)+1;for(let s=0;s<t;s++){let r=s*e.spacing,a=new Ct(this.hCylinderGeo,this.material);a.position.set(e.position.x,e.position.y+r,e.position.z),this.add(a)}let n=Math.floor(e.width/e.spacing)+1;for(let s=0;s<n;s++){let r=-e.width/2+s*e.spacing,a=new Ct(this.vCylinderGeo,this.material);a.position.set(e.position.x+r,e.position.y+e.height/2,e.position.z),this.add(a)}}getNearestPoint(e){let t=this.options,n=t.position.x,s=t.position.y,r=t.position.z,a=n-t.width/2,o=n+t.width/2,l=s,c=s+t.height,h=Math.max(a,Math.min(o,e.x)),f=Math.max(l,Math.min(c,e.y)),d=Math.round((f-l)/t.spacing)*t.spacing+l,g=Math.max(l,Math.min(c,d)),v=Math.round((h-a)/t.spacing)*t.spacing+a,M=Math.max(a,Math.min(o,v)),x=new F(h,g,r),m=new F(M,f,r),w=e.distanceTo(x),b=e.distanceTo(m);return w<b?x:m}dispose(){this.children.forEach(e=>{e.geometry&&(e.geometry=null)}),this.clear(),this.hCylinderGeo&&(this.hCylinderGeo.dispose(),this.hCylinderGeo=null),this.vCylinderGeo&&(this.vCylinderGeo.dispose(),this.vCylinderGeo=null),this.material&&(this.material.dispose(),this.material=null)}};var $a=class extends Yn{constructor(t=new Ns){super();qi(this,"rng");qi(this,"options");qi(this,"branchQueue",[]);this.name="Tree",this.branchesMesh=new Ct,this.leavesMesh=new Ct,this.trellisMesh=null,this.add(this.branchesMesh),this.add(this.leavesMesh),this.options=t}update(t){let n=this.leavesMesh.material.userData.shader;n&&(n.uniforms.uTime.value=t)}loadPreset(t){let n=yd(t);this.loadFromJson(n)}loadFromJson(t){this.options.copy(t),this.generate()}generate(){for(this.branches={verts:[],normals:[],indices:[],uvs:[],windFactor:[]},this.leaves={verts:[],normals:[],indices:[],uvs:[]},this.rng=new yo(this.options.seed),this.branchQueue.push(new Tr(new F,new Sn,this.options.branch.length[0],this.options.branch.radius[0],0,this.options.branch.sections[0],this.options.branch.segments[0]));this.branchQueue.length>0;){let t=this.branchQueue.shift();this.generateBranch(t)}this.createBranchesGeometry(),this.createLeavesGeometry(),this.createTrellis()}generateBranch(t){let n=this.branches.verts.length/3,s=t.orientation.clone(),r=t.origin.clone(),a=t.length/t.sectionCount/(this.options.type==="Deciduous"?this.options.branch.levels-1:1),o=[];for(let l=0;l<=t.sectionCount;l++){let c=t.radius;l===t.sectionCount&&t.level===this.options.branch.levels?c=.001:this.options.type===Ar.Deciduous?c*=1-this.options.branch.taper[t.level]*(l/t.sectionCount):this.options.type===Ar.Evergreen&&(c*=1-l/t.sectionCount);let h;for(let M=0;M<t.segmentCount;M++){let x=2*Math.PI*M/t.segmentCount,m=new F(Math.cos(x),0,Math.sin(x)).multiplyScalar(c).applyEuler(s).add(r),w=new F(Math.cos(x),0,Math.sin(x)).applyEuler(s).normalize(),b=new Me(M/t.segmentCount,l%2===0?0:1);this.branches.verts.push(...Object.values(m)),this.branches.normals.push(...Object.values(w)),this.branches.uvs.push(...Object.values(b)),M===0&&(h={vertex:m,normal:w,uv:b})}this.branches.verts.push(...Object.values(h.vertex)),this.branches.normals.push(...Object.values(h.normal)),this.branches.uvs.push(1,h.uv.y),o.push({origin:r.clone(),orientation:s.clone(),radius:c}),r.add(new F(0,a,0).applyEuler(s));let f=Math.max(1,1/Math.sqrt(c))*this.options.branch.gnarliness[t.level];s.x+=this.rng.random(f,-f),s.z+=this.rng.random(f,-f);let d=new Ft().setFromEuler(s),g=new Ft().setFromAxisAngle(new F(0,1,0),this.options.branch.twist[t.level]),v=new Ft().setFromUnitVectors(new F(0,1,0),new F().copy(this.options.branch.force.direction));if(d.multiply(g),d.rotateTowards(v,this.options.branch.force.strength/c),this.options.trellis.enabled){let M=this.calculateTrellisForce(r,c);if(M){let x=new Ft().setFromUnitVectors(new F(0,1,0),M.direction);d.rotateTowards(x,M.strength)}}s.setFromQuaternion(d)}if(this.generateBranchIndices(n,t),this.options.type==="deciduous"){let l=o[o.length-1];t.level<this.options.branch.levels?this.branchQueue.push(new Tr(l.origin,l.orientation,this.options.branch.length[t.level+1],l.radius,t.level+1,t.sectionCount,t.segmentCount)):this.generateLeaf(l.origin,l.orientation)}t.level===this.options.branch.levels?this.generateLeaves(o):t.level<this.options.branch.levels&&this.generateChildBranches(this.options.branch.children[t.level],t.level+1,o)}generateChildBranches(t,n,s){let r=this.rng.random();for(let a=0;a<t;a++){let o=this.rng.random(1,this.options.branch.start[n]),l=Math.floor(o*(s.length-1)),c,h;c=s[l],l===s.length-1?h=c:h=s[l+1];let f=(o-l/(s.length-1))/(1/(s.length-1)),d=new F().lerpVectors(c.origin,h.origin,f),g=this.options.branch.radius[n]*((1-f)*c.radius+f*h.radius),v=new Ft().setFromEuler(c.orientation),M=new Ft().setFromEuler(h.orientation),x=new Sn().setFromQuaternion(M.slerp(v,f)),m=2*Math.PI*(r+a/t),w=new Ft().setFromAxisAngle(new F(1,0,0),this.options.branch.angle[n]/(180/Math.PI)),b=new Ft().setFromAxisAngle(new F(0,1,0),m),D=new Ft().setFromEuler(x),G=new Sn().setFromQuaternion(D.multiply(b.multiply(w))),O=this.options.branch.length[n]*(this.options.type===Ar.Evergreen?1-o:1);this.branchQueue.push(new Tr(d,G,O,g,n,this.options.branch.sections[n],this.options.branch.segments[n]))}}generateLeaves(t){let n=this.rng.random();for(let s=0;s<this.options.leaves.count;s++){let r=this.rng.random(1,this.options.leaves.start),a=Math.floor(r*(t.length-1)),o,l;o=t[a],a===t.length-1?l=o:l=t[a+1];let c=(r-a/(t.length-1))/(1/(t.length-1)),h=new F().lerpVectors(o.origin,l.origin,c),f=new Ft().setFromEuler(o.orientation),d=new Ft().setFromEuler(l.orientation),g=new Sn().setFromQuaternion(d.slerp(f,c)),v=2*Math.PI*(n+s/this.options.leaves.count),M=new Ft().setFromAxisAngle(new F(1,0,0),this.options.leaves.angle/(180/Math.PI)),x=new Ft().setFromAxisAngle(new F(0,1,0),v),m=new Ft().setFromEuler(g),w=new Sn().setFromQuaternion(m.multiply(x.multiply(M)));this.generateLeaf(h,w)}}generateLeaf(t,n){let s=this.leaves.verts.length/3,r=this.options.leaves.size*(1+this.rng.random(this.options.leaves.sizeVariance,-this.options.leaves.sizeVariance)),a=r,o=r,l=c=>{let h=[new F(-a/2,o,0),new F(-a/2,0,0),new F(a/2,0,0),new F(a/2,o,0)].map(d=>d.applyEuler(new Sn(0,c,0)).applyEuler(n).add(t));this.leaves.verts.push(h[0].x,h[0].y,h[0].z,h[1].x,h[1].y,h[1].z,h[2].x,h[2].y,h[2].z,h[3].x,h[3].y,h[3].z);let f=new F(0,0,1).applyEuler(n);this.leaves.normals.push(f.x,f.y,f.z,f.x,f.y,f.z,f.x,f.y,f.z,f.x,f.y,f.z),this.leaves.uvs.push(0,1,0,0,1,0,1,1),this.leaves.indices.push(s,s+1,s+2,s,s+2,s+3),s+=4};l(0),this.options.leaves.billboard===Ya.Double&&l(Math.PI/2)}generateBranchIndices(t,n){let s,r,a,o,l=n.segmentCount+1;for(let c=0;c<n.sectionCount;c++)for(let h=0;h<n.segmentCount;h++)s=t+c*l+h,r=t+c*l+(h+1),a=s+l,o=r+l,this.branches.indices.push(s,a,r,r,a,o)}createBranchesGeometry(){let t=new Xt;t.setAttribute("position",new tn(new Float32Array(this.branches.verts),3)),t.setAttribute("normal",new tn(new Float32Array(this.branches.normals),3)),t.setAttribute("uv",new tn(new Float32Array(this.branches.uvs),2)),t.setIndex(new tn(new Uint16Array(this.branches.indices),1)),t.computeBoundingSphere();let n=new mo({name:"branches",flatShading:this.options.bark.flatShading,color:new at(this.options.bark.tint)});this.options.bark.textured&&(n.aoMap=Mo(this.options.bark.type,"ao",this.options.bark.textureScale),n.map=Mo(this.options.bark.type,"color",this.options.bark.textureScale),n.normalMap=Mo(this.options.bark.type,"normal",this.options.bark.textureScale),n.roughnessMap=Mo(this.options.bark.type,"roughness",this.options.bark.textureScale)),this.branchesMesh.geometry.dispose(),this.branchesMesh.geometry=t,this.branchesMesh.material.dispose(),this.branchesMesh.material=n,this.branchesMesh.castShadow=!0,this.branchesMesh.receiveShadow=!0}createLeavesGeometry(){let t=new Xt;t.setAttribute("position",new tn(new Float32Array(this.leaves.verts),3)),t.setAttribute("uv",new tn(new Float32Array(this.leaves.uvs),2)),t.setIndex(new tn(new Uint16Array(this.leaves.indices),1)),t.computeVertexNormals(),t.computeBoundingSphere();let n=new mo({name:"leaves",map:Md(this.options.leaves.type),color:new at(this.options.leaves.tint),side:an,alphaTest:this.options.leaves.alphaTest,dithering:!0});n.onBeforeCompile=s=>{s.uniforms.uTime={value:0},s.uniforms.uWindStrength={value:new F(.5,0,.5)},s.uniforms.uWindFrequency={value:.5},s.uniforms.uWindScale={value:70},s.vertexShader=`
        uniform float uTime;
        uniform vec3 uWindStrength;
        uniform float uWindFrequency;
        uniform float uWindScale;
        `+s.vertexShader,s.vertexShader=s.vertexShader.replace("void main() {",`
        // GLSL Simplex Noise 3D
        // Source: https://github.com/ashima/webgl-noise

        vec3 mod289(vec3 x) {
            return x - floor(x * (1.0 / 289.0)) * 289.0;
        }

        vec4 mod289(vec4 x) {
            return x - floor(x * (1.0 / 289.0)) * 289.0;
        }

        vec4 permute(vec4 x) {
            return mod289(((x*34.0)+1.0)*x);
        }

        vec4 taylorInvSqrt(vec4 r) {
            return 1.79284291400159 - 0.85373472095314 * r;
        }

        vec3 fade(vec3 t) {
            return t*t*t*(t*(t*6.0-15.0)+10.0);
        }

        // Classic Simplex Noise 3D
        float simplex3(vec3 v) {
            const vec2  C = vec2(1.0/6.0, 1.0/3.0);
            const vec4  D = vec4(0.0, 0.5, 1.0, 2.0);

            // First corner
            vec3 i  = floor(v + dot(v, C.yyy) );
            vec3 x0 = v - i + dot(i, C.xxx);

            // Other corners
            vec3 g = step(x0.yzx, x0.xyz);
            vec3 l = 1.0 - g;
            vec3 i1 = min( g.xyz, l.zxy );
            vec3 i2 = max( g.xyz, l.zxy );

            //  x0 = x0 - 0. + 0.0 * C 
            vec3 x1 = x0 - i1 + C.xxx;
            vec3 x2 = x0 - i2 + C.yyy; // 2.0 * C.x = 1/3 = C.y
            vec3 x3 = x0 - D.yyy;      // -1.0 + 3.0 * C.x = -0.5

            // Permutations
            i = mod289(i);
            vec4 p = permute( permute( permute( 
                        i.z + vec4(0.0, i1.z, i2.z, 1.0 ))
                      + i.y + vec4(0.0, i1.y, i2.y, 1.0 )) 
                      + i.x + vec4(0.0, i1.x, i2.x, 1.0 ));

            // Gradients: 7x7 points over a square, mapped onto an octahedron.
            // The ring size 17*17 = 289 is close to the mapping's singularity.
            float n_ = 0.142857142857; // 1.0/7.0
            vec3  ns = n_ * D.wyz - D.xzx;

            vec4 j = p - 49.0 * floor(p * ns.z * ns.z);  //  mod(p,7*7)

            vec4 x_ = floor(j * ns.z);
            vec4 y_ = floor(j - 7.0 * x_ );    // mod(j,N)

            vec4 x = x_ *ns.x + ns.yyyy;
            vec4 y = y_ *ns.x + ns.yyyy;
            vec4 h = 1.0 - abs(x) - abs(y);

            vec4 b0 = vec4( x.xy, y.xy );
            vec4 b1 = vec4( x.zw, y.zw );

            vec4 s0 = floor(b0)*2.0 + 1.0;
            vec4 s1 = floor(b1)*2.0 + 1.0;
            vec4 sh = -step(h, vec4(0.0));

            vec4 a0 = b0.xzyw + s0.xzyw*sh.xxyy ;
            vec4 a1 = b1.xzyw + s1.xzyw*sh.zzww ;

            vec3 g0 = vec3(a0.xy,h.x);
            vec3 g1 = vec3(a0.zw,h.y);
            vec3 g2 = vec3(a1.xy,h.z);
            vec3 g3 = vec3(a1.zw,h.w);

            // Normalise gradients
            vec4 norm = taylorInvSqrt(vec4(dot(g0,g0), dot(g1,g1), dot(g2,g2), dot(g3,g3)));
            g0 *= norm.x;
            g1 *= norm.y;
            g2 *= norm.z;
            g3 *= norm.w;

            // Mix contributions from the four corners
            vec4 m = max(0.6 - vec4(dot(x0,x0), dot(x1,x1), dot(x2,x2), dot(x3,x3)), 0.0);
            m = m * m;
            return 42.0 * dot( m*m, vec4( dot(g0,x0), dot(g1,x1), 
                                          dot(g2,x2), dot(g3,x3) ) );
        }
          
        void main() {`),s.vertexShader=s.vertexShader.replace("#include <project_vertex>",`
        vec4 mvPosition = vec4(transformed, 1.0);

        float windOffset = 2.0 * 3.14 * simplex3(mvPosition.xyz / uWindScale);
        vec3 windSway = uv.y * uWindStrength * (
          0.5 * sin(uTime * uWindFrequency + windOffset) +
          0.3 * sin(2.0 * uTime * uWindFrequency + 1.3 * windOffset) +
          0.2 * sin(5.0 * uTime * uWindFrequency + 1.5 * windOffset)
        );
        mvPosition.xyz += windSway;

        mvPosition = modelViewMatrix * mvPosition;
        gl_Position = projectionMatrix * mvPosition;
        `),n.userData.shader=s},this.leavesMesh.geometry.dispose(),this.leavesMesh.geometry=t,this.leavesMesh.material.dispose(),this.leavesMesh.material=n,this.leavesMesh.castShadow=!0,this.leavesMesh.receiveShadow=!0}createTrellis(){this.trellisMesh&&(this.remove(this.trellisMesh),this.trellisMesh.dispose(),this.trellisMesh=null),this.options.trellis.enabled&&this.options.trellis.visible&&(this.trellisMesh=new Za(this.options.trellis),this.trellisMesh.generate(),this.add(this.trellisMesh))}getNearestTrellisPoint(t){let n=this.options.trellis,s=n.position.x,r=n.position.y,a=n.position.z,o=s-n.width/2,l=s+n.width/2,c=r,h=r+n.height,f=Math.max(o,Math.min(l,t.x)),d=Math.max(c,Math.min(h,t.y)),g=Math.round((d-c)/n.spacing)*n.spacing+c,v=Math.max(c,Math.min(h,g)),M=Math.round((f-o)/n.spacing)*n.spacing+o,x=Math.max(o,Math.min(l,M)),m=new F(f,v,a),w=new F(x,d,a),b=t.distanceTo(m),D=t.distanceTo(w);return b<D?m:w}calculateTrellisForce(t,n){let s=this.options.trellis,r=this.getNearestTrellisPoint(t),a=t.distanceTo(r);if(a>s.force.maxDistance||a<.001)return null;let o=new F().subVectors(r,t).normalize(),l=1-Math.pow(a/s.force.maxDistance,s.force.falloff),c=s.force.strength*l/n;return{direction:o,strength:c}}get vertexCount(){return(this.branches.verts.length+this.leaves.verts.length)/3}get triangleCount(){return(this.branches.indices.length+this.leaves.indices.length)/3}};var Rr={gate:[[55,4],[10,2.5,-4]],hall:[[-13.4,-11.2],[-28,2.3,-12]],hearth:[[-16.4,-14.6],[-19.6,.5,-12]],seat:[[-23.2,-12],[-28,2.1,-12]],chamber:[[-4.6,-18.2],[3.2,.9,-21.6]],kitchen:[[-20.6,14.6],[-27,1.1,13.6]],stables:[[10,12.5],[6,1.6,23]],wall:[[60,-44],[19300,950,10400]],sands:[[-50,44],[-2600,-52,3600]]},Fs=[228,17],Ja=48.9,Gi=32e3;function Y_(i){return function(){i|=0,i=i+1831565813|0;let e=Math.imul(i^i>>>15,1|i);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296}}var Os=(i,e,t)=>{let n=Math.max(0,Math.min(1,(t-i)/(e-i)));return n*n*(3-2*n)},Vn=(i,e,t)=>Math.max(e,Math.min(t,i));async function oy(i,e){let t=!!e.cy,n=u=>t?u[1]:u[0],s=Math.min(screen.width,screen.height)<=600,r=matchMedia("(pointer: coarse)").matches,a=matchMedia("(prefers-reduced-motion: reduce)").matches,o=Y_(1237),l=u=>new URL(u,document.baseURI).href,c=document.createElement("canvas");c.className="ll-canvas",c.tabIndex=0,c.setAttribute("role","img"),c.setAttribute("aria-label",n(e.ui.canvas)),i.appendChild(c);let h;try{h=new oo({canvas:c,antialias:!s,powerPreference:"high-performance",logarithmicDepthBuffer:!0})}catch{i.classList.add("fail"),c.remove();return}let f=Math.min(devicePixelRatio||1,s?1.6:2),d=s?Math.min(f,1.25):f;h.setPixelRatio(d),h.outputColorSpace=on,h.toneMapping=Zc,h.toneMappingExposure=.62,h.shadowMap.enabled=!0,h.shadowMap.type=qc;let g=Math.min(8,h.capabilities.getMaxAnisotropy()),v={grass:s?2600:9e3,fireShadow:!s,shadow:s?1024:2048},M=s?"-m":"",x=new Oa,m=(u,p)=>new Promise((y,_)=>x.load(l(u),S=>{p&&(S.colorSpace=on),S.anisotropy=g,y(S)},void 0,_)),w=u=>new Promise((p,y)=>{let _=new Image;_.onload=()=>p(_),_.onerror=y,_.src=l(u)}),b;try{b=await Promise.all([w("llys-h.png"),m(`llys-n${M}.webp`),m(`llys-c${M}.webp`,!0),m(`stone${M}.webp`,!0),m(`stone-n${M}.webp`)])}catch{i.classList.add("fail"),c.remove();return}let[D,G,O,H,J]=b,R=s?"-s":"",N=await Promise.all([["treebark",1],["treebark_n",0],["leaf-oak",1],["leaf-ash",1]].map(([u,p])=>m(`court/tex/${u}${R}.webp`,p).catch(()=>null))),Y=D.width,le=document.createElement("canvas");le.width=le.height=Y;let be=le.getContext("2d",{willReadFrequently:!0});be.drawImage(D,0,0);let X=be.getImageData(0,0,Y,Y).data,K=new Float32Array(Y*Y);for(let u=0;u<Y*Y;u++)K[u]=(X[u*4]*256+X[u*4+1])/20-50;function se(u,p){let y=Vn((u+Gi)/(2*Gi)*Y-.5,0,Y-1.001),_=Vn((p+Gi)/(2*Gi)*Y-.5,0,Y-1.001),S=Math.floor(y),T=Math.floor(_),I=y-S,U=_-T,C=T*Y+S;return K[C]*(1-I)*(1-U)+K[C+1]*I*(1-U)+K[C+Y]*(1-I)*U+K[C+Y+1]*I*U}let de=u=>u*u/(2*6371e3*1.15);function re(u,p){let y=Math.hypot(u,p),S=(.6*Math.sin(u*.031+1.3)*Math.cos(p*.027)+.35*Math.sin(u*.07+p*.05)+.15*Math.sin(u*.19-p*.13))*Os(48,110,Math.max(Math.abs(u)*1.25,Math.abs(p)*1.6)),T=Os(220,760,y);return S*(1-T)+(se(u,p)-Ja)*T-de(y)}let j=new ao,ve=new at(9676733);j.fog=new Aa(ve,21e-6);let he=new An(s?68:60,1,.1,8e4);he.rotation.order="YXZ";let Ee=u=>{let p=document.createElement("canvas");return p.width=p.height=u,[p,p.getContext("2d")]};function ee(u,p,y=!0){let _=new Ca(u);return _.wrapS=_.wrapT=Oi,_.anisotropy=g,y&&(_.colorSpace=on),p&&_.repeat.set(p[0],p[1]),_}function ge(u,p=2){let y=u.width,_=u.getContext("2d").getImageData(0,0,y,y).data,[S,T]=Ee(y),I=T.createImageData(y,y),U=I.data,C=(B,z)=>_[((z+y)%y*y+(B+y)%y)*4]/255;for(let B=0;B<y;B++)for(let z=0;z<y;z++){let W=(C(z+1,B)-C(z-1,B))*p,Z=(C(z,B+1)-C(z,B-1))*p,fe=Math.hypot(W,Z,1),we=(B*y+z)*4;U[we]=(-W/fe*.5+.5)*255,U[we+1]=(Z/fe*.5+.5)*255,U[we+2]=(1/fe*.5+.5)*255,U[we+3]=255}return T.putImageData(I,0,0),ee(S,null,!1)}let Ne=(u,p,y,_,S,T,I,U)=>{for(let C=0;C<y;C++){u.fillStyle=`rgba(${_},${S+o()*(T-S)})`;let B=I+o()*(U-I);u.fillRect(o()*p,o()*p,B,B)}},Be=(u,p,y,_,S,T,I)=>{for(let U=0;U<y;U++){let C=o()*p,B=o()*p,z=T+o()*(I-T);for(let W of[-p,0,p])for(let Z of[-p,0,p]){let fe=u.createRadialGradient(C+W,B+Z,0,C+W,B+Z,z);fe.addColorStop(0,`rgba(${_},${S})`),fe.addColorStop(1,`rgba(${_},0)`),u.fillStyle=fe,u.fillRect(C+W-z,B+Z-z,2*z,2*z)}}},[ke,$e]=Ee(512);$e.fillStyle="#e8e2d4",$e.fillRect(0,0,512,512),Be($e,512,60,"214,205,186",.35,30,120),Be($e,512,40,"246,243,236",.5,20,90),Be($e,512,14,"180,178,160",.12,40,140),Ne($e,512,5e3,"120,110,95",.02,.1,1,3);for(let u=0;u<70;u++){$e.strokeStyle=`rgba(150,140,120,${.03+o()*.05})`,$e.lineWidth=1+o()*3;let p=o()*512,y=o()*512;$e.beginPath(),$e.moveTo(p,y),$e.lineTo(p+(o()-.5)*6,y+40+o()*90),$e.stroke()}let ut=ee(ke),[Je,nt]=Ee(256);nt.drawImage(ke,0,0,256,256),nt.strokeStyle="rgba(150,48,30,.85)",nt.lineWidth=2.2;for(let u=0;u<4;u++){nt.beginPath(),nt.moveTo(0,u*64+1),nt.lineTo(256,u*64+1),nt.stroke();for(let p=0;p<3;p++){let y=p*96+u%2*48;nt.beginPath(),nt.moveTo(y,u*64),nt.lineTo(y,u*64+64),nt.stroke()}}let k=ee(Je),[Ce,oe]=Ee(512),[Ae,ae]=Ee(512);oe.fillStyle="#6d5a3e",oe.fillRect(0,0,512,512),ae.fillStyle="#555",ae.fillRect(0,0,512,512);for(let u=0;u<9e3;u++){let p=o()*512,y=o()*512,_=18+o()*34,S=.6+o()*1.6,T=o(),I=T<.45?[118+o()*40,100+o()*30,70+o()*20]:T<.85?[150+o()*50,122+o()*35,72+o()*25]:[110,108,100];for(let U of[-512,0,512])for(let C of[-512,0,512]){oe.strokeStyle=`rgba(${I[0]|0},${I[1]|0},${I[2]|0},.75)`,oe.lineWidth=S,oe.beginPath(),oe.moveTo(p+U,y+C),oe.lineTo(p+U+(o()-.5)*3,y+C+_),oe.stroke();let B=110+T*120;ae.strokeStyle=`rgba(${B},${B},${B},.7)`,ae.lineWidth=S,ae.beginPath(),ae.moveTo(p+U,y+C),ae.lineTo(p+U+(o()-.5)*3,y+C+_),ae.stroke()}}for(let u=0;u<512;u+=64){let p=oe.createLinearGradient(0,u,0,u+64);p.addColorStop(0,"rgba(30,22,12,.0)"),p.addColorStop(.85,"rgba(30,22,12,.12)"),p.addColorStop(1,"rgba(30,22,12,.4)"),oe.fillStyle=p,oe.fillRect(0,u,512,64);let y=ae.createLinearGradient(0,u,0,u+64);y.addColorStop(0,"rgba(255,255,255,.15)"),y.addColorStop(1,"rgba(0,0,0,.45)"),ae.fillStyle=y,ae.fillRect(0,u,512,64)}Be(oe,512,16,"70,72,60",.25,30,90);let je=ee(Ce),He=ge(Ae,3),[P,E]=Ee(256);E.fillStyle="#2a2119",E.fillRect(0,0,256,256);for(let u=0;u<2500;u++){let p=30+o()*45;E.strokeStyle=`rgba(${p+10},${p},${p-8},.6)`,E.lineWidth=.5+o();let y=o()*256,_=o()*256;E.beginPath(),E.moveTo(y,_),E.lineTo(y+(o()-.5)*2,_+10+o()*16),E.stroke()}let $=ee(P),[_e,ue]=Ee(512),[me,We]=Ee(512);ue.fillStyle="#6a5440",ue.fillRect(0,0,512,512),We.fillStyle="#808080",We.fillRect(0,0,512,512);for(let u=0;u<700;u++){let p=o()*512,y=o()<.2?50:25,_=.08+o()*.25,S=.5+o()*2.5,T=(o()-.5)*16;ue.strokeStyle=`rgba(${y+20},${y+8},${y-5},${_})`,We.strokeStyle=`rgba(40,40,40,${_})`,ue.lineWidth=We.lineWidth=S;for(let I of[ue,We])for(let U of[-512,0,512])I.beginPath(),I.moveTo(0,p+U),I.bezierCurveTo(170,p+U+T,340,p+U-T,512,p+U),I.stroke()}Be(ue,512,20,"140,118,92",.18,20,80),Be(ue,512,12,"40,30,22",.2,10,50);for(let u=0;u<26;u++){let p=o()*512,y=o()*512;ue.fillStyle="rgba(35,25,15,.5)",ue.beginPath(),ue.ellipse(p,y,5+o()*6,2+o()*3,0,0,7),ue.fill()}let Ue=ee(_e),Ve=ge(me,1.5),[rt,Ke]=Ee(256);Ke.fillStyle="#e6dfcf",Ke.fillRect(0,0,256,256),Ke.fillStyle="#93331f";for(let u=-1;u<5;u++){let p=u*64;Ke.beginPath(),Ke.moveTo(0,p),Ke.lineTo(128,p+40),Ke.lineTo(256,p),Ke.lineTo(256,p+32),Ke.lineTo(128,p+72),Ke.lineTo(0,p+32),Ke.closePath(),Ke.fill()}Ke.globalAlpha=.25,Ke.drawImage(_e,0,0,256,256),Ke.globalAlpha=1,Ne(Ke,256,900,"60,40,30",.03,.12,1,3);let ye=ee(rt),[Pt,ct]=Ee(512);ct.fillStyle="#4e3f2e",ct.fillRect(0,0,512,512),Be(ct,512,50,"70,58,42",.5,20,70),Be(ct,512,30,"38,30,22",.45,15,60);for(let u=0;u<2600;u++){let p=o()*512,y=o()*512,_=o()*Math.PI,S=14+o()*30,T=o();ct.strokeStyle=T<.6?`rgba(${150+o()*40},${140+o()*30},${70+o()*20},.75)`:`rgba(${90+o()*30},${110+o()*30},50,.7)`,ct.lineWidth=.8+o()*1.4,ct.beginPath(),ct.moveTo(p,y),ct.lineTo(p+Math.cos(_)*S,y+Math.sin(_)*S),ct.stroke()}let ft=ee(Pt),[st,ze]=Ee(512);ze.fillStyle="#58693c",ze.fillRect(0,0,512,512),Be(ze,512,40,"90,104,58",.45,20,80),Be(ze,512,30,"66,80,42",.4,20,70),Be(ze,512,10,"120,120,60",.25,30,90);for(let u=0;u<16e3;u++){let p=o()*512,y=o()*512,_=o();ze.strokeStyle=_<.5?`rgba(${76+o()*44},${96+o()*40},${42+o()*20},.55)`:_<.9?`rgba(${40+o()*30},${60+o()*30},20,.5)`:`rgba(${150+o()*40},${150+o()*30},90,.5)`,ze.lineWidth=.7+o(),ze.beginPath(),ze.moveTo(p,y),ze.lineTo(p+(o()-.5)*5,y-4-o()*8),ze.stroke()}let xt=ee(st),[Lt,Ot]=Ee(256);Ot.fillStyle="#6b5a44",Ot.fillRect(0,0,256,256),Be(Ot,256,40,"92,78,58",.5,10,40),Be(Ot,256,20,"60,50,38",.5,10,30),Ne(Ot,256,3e3,"150,140,120",.1,.4,1,3),Ne(Ot,256,1500,"40,32,24",.1,.4,1,2);let Et=ee(Lt),[Pe,V]=Ee(512),Ie=160,Re=u=>(u+Ie/2)/Ie*512;V.fillStyle="#000",V.fillRect(0,0,512,512),V.lineCap="round",V.lineJoin="round",V.strokeStyle="rgba(255,255,255,.9)";let it=(u,p)=>{V.lineWidth=p/Ie*512,V.beginPath(),u.forEach(([y,_],S)=>S?V.lineTo(Re(y),Re(_)):V.moveTo(Re(y),Re(_))),V.stroke()};it([[75,6],[44,1],[20,2],[0,-2],[-14.5,-5.5]],4.2),it([[0,-2],[-4,-15.5]],2.6),it([[20,2],[10,14],[8,19.5]],3.2),it([[0,-2],[-12,8],[-18.5,13.5]],2.8),it([[20,2],[22,-15.5]],3),it([[20,2],[30,11]],2),it([[8,2.5],[8,2.5]],7);for(let[u,p,y]of[[42,1,7],[-14.5,-5,4],[-14.5,-18.5,3.5],[8,19,6],[-18,14,4],[22,-15,5]]){let _=V.createRadialGradient(Re(u),Re(p),0,Re(u),Re(p),y/Ie*512);_.addColorStop(0,"rgba(255,255,255,.85)"),_.addColorStop(1,"rgba(255,255,255,0)"),V.fillStyle=_,V.fillRect(0,0,512,512)}let ot=V.getImageData(0,0,512,512).data,zt=(u,p)=>{let y=Vn(Math.round(Re(u)),0,511),_=Vn(Math.round(Re(p)),0,511);return ot[(_*512+y)*4]/255},Ut=ee(Pe,null,!1);Ut.wrapS=Ut.wrapT=On,Ut.flipY=!1;function rn(u,p,y,_){let[S,T]=Ee(256);T.fillStyle=u,T.fillRect(0,0,256,256);for(let I=0;I<4;I++)for(let U=0;U<4;U++){let C=32+U*64,B=32+I*64;T.fillStyle=p,T.beginPath(),T.moveTo(C,B-26),T.lineTo(C+26,B),T.lineTo(C,B+26),T.lineTo(C-26,B),T.closePath(),T.fill(),T.fillStyle=u,T.beginPath(),T.moveTo(C,B-20),T.lineTo(C+20,B),T.lineTo(C,B+20),T.lineTo(C-20,B),T.closePath(),T.fill(),T.fillStyle=y,_==="cross"?(T.fillRect(C-3,B-12,6,24),T.fillRect(C-12,B-3,24,6)):(T.beginPath(),T.arc(C,B,8,0,7),T.fill(),T.fillStyle=p,T.beginPath(),T.arc(C,B,3.5,0,7),T.fill())}for(let I=0;I<2600;I++)T.fillStyle=`rgba(0,0,0,${o()*.08})`,T.fillRect(o()*256,o()*256,1,3);return ee(S)}let vn=rn("#7d1d1a","#c9962e","#2f5a3a","cross"),Ht=rn("#2c4a35","#c9962e","#8e2a20","ring"),[_n,yn]=Ee(128);yn.fillStyle="#d8d1c0",yn.fillRect(0,0,128,128);for(let u=0;u<128;u+=2)yn.fillStyle="rgba(160,150,130,.12)",yn.fillRect(u,0,1,128),yn.fillRect(0,u,128,1);Be(yn,128,6,"200,190,170",.25,10,30);let Cr=ee(_n),[Ka,wi]=Ee(512);function bo(u,p,y,_,S,T){u.save(),u.translate(p,y),u.scale(_,_),u.fillStyle=S,u.strokeStyle=S,u.lineCap="round",u.lineJoin="round";let I=(z,W,Z)=>{for(let fe=0;fe<z.length-1;fe++){let we=fe/(z.length-1);u.lineWidth=W+(Z-W)*we,u.beginPath(),u.moveTo(...z[fe]),u.lineTo(...z[fe+1]),u.stroke()}},U=(z,W,Z)=>{u.lineWidth=1.6;for(let fe=-1;fe<=1;fe++){let we=Z+fe*.45;u.beginPath(),u.moveTo(z,W),u.quadraticCurveTo(z+Math.cos(we)*6,W+Math.sin(we)*6,z+Math.cos(we+.5)*8,W+Math.sin(we+.5)*8),u.stroke()}};u.lineWidth=4,u.beginPath(),u.moveTo(34,-4),u.bezierCurveTo(50,-12,48,-34,30,-34),u.bezierCurveTo(18,-34,14,-26,8,-30),u.stroke(),u.beginPath(),u.moveTo(10,-30),u.quadraticCurveTo(-2,-42,-6,-34),u.quadraticCurveTo(0,-34,-4,-26),u.quadraticCurveTo(4,-30,8,-24),u.closePath(),u.fill(),u.beginPath(),u.moveTo(-34,-12),u.bezierCurveTo(-30,-20,-10,-14,10,-12),u.bezierCurveTo(26,-12,38,-12,38,0),u.bezierCurveTo(38,10,28,12,16,10),u.bezierCurveTo(4,8,-8,12,-22,14),u.bezierCurveTo(-34,14,-38,2,-34,-12),u.fill(),I([[28,4],[36,18],[30,34],[22,36]],12,5.5),U(20,36,Math.PI*.95),I([[18,6],[12,20],[16,34],[8,36]],11,5.5),U(6,36,Math.PI*.95),I([[-22,6],[-24,22],[-26,34],[-34,36]],10,5.5),U(-36,36,Math.PI*.95),I([[-30,2],[-44,4],[-48,-6],[-56,-8]],10,5.5),U(-57,-8,Math.PI*1.05),u.beginPath();let C=-34,B=-18;for(let z=0;z<=24;z++){let W=z/24*Math.PI*2,Z=z%2?15:21;u.lineTo(C+Math.cos(W)*Z,B+Math.sin(W)*Z)}u.closePath(),u.fill(),u.fillStyle=T,u.beginPath(),u.arc(C,B,12.5,0,7),u.fill(),u.fillStyle=S,u.beginPath(),u.arc(C,B,11,0,7),u.fill();for(let z of[-1,1])u.beginPath(),u.moveTo(C+z*7,B-10),u.lineTo(C+z*12,B-18),u.lineTo(C+z*13,B-8),u.closePath(),u.fill();u.fillStyle=T;for(let z of[-1,1])u.beginPath(),u.ellipse(C+z*4.5,B-3,2.2,1.6,0,0,7),u.fill();u.lineWidth=1.6,u.strokeStyle=T,u.beginPath(),u.moveTo(C,B),u.lineTo(C,B+4),u.moveTo(C-4,B+6),u.quadraticCurveTo(C,B+8.5,C+4,B+6),u.stroke(),u.beginPath(),u.moveTo(4,-6),u.quadraticCurveTo(14,0,24,-2),u.stroke(),u.restore()}let Bs=(u,p,y,_,S,T)=>bo(u,p+8,y-12,_*.66,S,T),cs="#d4a22a",hs="#a51f1b";[[0,0,cs,hs],[256,0,hs,cs],[0,256,hs,cs],[256,256,cs,hs]].forEach(([u,p,y,_])=>{wi.fillStyle=y,wi.fillRect(u,p,256,256),Bs(wi,u+128,p+140,2.9,_,y)}),Ne(wi,512,4e3,"0,0,0",.02,.08,1,3);let Qa=ee(Ka),Wi=1800,[ja,A]=Ee(1024),q=u=>(u+Wi/2)/Wi*1024,ne=[];{let p=Wi/14,y=[];for(let S=0;S<15;S++){y.push([]);for(let T=0;T<15;T++)y[S].push([-Wi/2+S*p+(S&&S<14?(o()-.5)*p*.5:0),-Wi/2+T*p+(T&&T<14?(o()-.5)*p*.5:0)])}A.fillStyle="#5b7a36",A.fillRect(0,0,1024,1024);let _=[["#587a34",0],["#62843a",0],["#4f6f2e",0],["#a39a52",1],["#b4a65c",1],["#8c9248",1],["#7b8a44",2],["#7a6648",3]];for(let S=0;S<14;S++)for(let T=0;T<14;T++){let I=[y[S][T],y[S+1][T],y[S+1][T+1],y[S][T+1]],U=I.reduce((W,Z)=>W+Z[0],0)/4,C=I.reduce((W,Z)=>W+Z[1],0)/4;if(Math.hypot(U,C)<110)continue;let[B,z]=_[Math.floor(o()*_.length)];if(A.save(),A.beginPath(),I.forEach(([W,Z],fe)=>fe?A.lineTo(q(W),q(Z)):A.moveTo(q(W),q(Z))),A.closePath(),A.clip(),A.fillStyle=B,A.fillRect(0,0,1024,1024),z===1||z===3){let W=Math.atan2(I[1][1]-I[0][1],I[1][0]-I[0][0])+(o()<.5?0:Math.PI/2);A.translate(q(U),q(C)),A.rotate(W);for(let Z=-40;Z<40;Z++)A.fillStyle=`rgba(${o()<.5?"255,240,200":"40,50,20"},${.04+o()*.1})`,A.fillRect(-200,Z*5.7,400,5.7*(.5+o()*.5))}A.restore(),A.strokeStyle="rgba(48,58,30,.9)",A.lineWidth=2.2,A.beginPath(),I.forEach(([W,Z],fe)=>fe?A.lineTo(q(W),q(Z)):A.moveTo(q(W),q(Z))),A.closePath(),A.stroke(),ne.push(I)}Be(A,1024,70,"120,110,70",.08,20,80),Be(A,1024,60,"30,50,20",.08,20,70)}let ie=ee(ja,null);ie.wrapS=ie.wrapT=On,ie.flipY=!1;let[te,Fe]=Ee(128);Fe.fillStyle="#cfc6b2",Fe.fillRect(0,0,128,128);for(let u=0;u<900;u++){let p=o()*128,y=o()*128,_=1.5+o()*3,S=o();Fe.strokeStyle=S<.5?"rgba(255,250,236,.55)":"rgba(120,108,88,.45)",Fe.lineWidth=.8+o(),Fe.beginPath(),Fe.arc(p,y,_,o()*6,o()*6+3.5),Fe.stroke()}let et=ee(te),De=u=>new kn(Object.assign({roughness:.9,vertexColors:!0},u)),L={stone:De({map:H,normalMap:J,normalScale:new Me(1.1,1.1),roughness:.95}),lime:De({map:ut,normalMap:J,normalScale:new Me(.45,.45),roughness:.93}),ash:De({map:k,normalMap:J,normalScale:new Me(.25,.25)}),thatch:De({map:je,normalMap:He,normalScale:new Me(1.4,1.4),roughness:1}),soot:De({map:$,roughness:1}),oak:De({map:Ue,normalMap:Ve,roughness:.8}),chev:De({map:ye,normalMap:Ve,normalScale:new Me(.4,.4),roughness:.75}),floor:De({map:ft,roughness:1}),linen:De({map:Cr,roughness:.95}),hangR:De({map:vn,roughness:.95,side:an}),hangG:De({map:Ht,roughness:.95,side:an}),arms:De({map:Qa,roughness:.9,side:an}),red:De({color:9052186,roughness:.9}),green:De({color:3034419,roughness:.9}),iron:De({color:2828840,roughness:.55,metalness:.7}),gold:De({color:13146666,roughness:.35,metalness:.85}),clay:De({color:10185285,roughness:.8}),glaze:De({color:7305781,roughness:.35}),horn:De({color:10519631,roughness:.45}),straw:De({map:je,color:14205066,roughness:1}),wattle:De({map:Ue,color:10127986,roughness:1}),daub:De({map:ut,color:13352870,normalMap:J,normalScale:new Me(.3,.3)}),bread:De({color:11039802,roughness:.9}),turf:De({map:xt,color:12108954,roughness:1}),cloth:De({map:Cr,roughness:.95,side:an}),skin:De({roughness:.6}),coat:De({roughness:.72}),wool:De({map:et,roughness:1})},bt=Object.values(L);L.stone.map.wrapS=L.stone.map.wrapT=Oi,J.wrapS=J.wrapT=Oi;let ht=new Map,dt=[],Yt=(u,p,y=0)=>dt.find(_=>u>_[0]-y&&u<_[2]+y&&p>_[1]-y&&p<_[3]+y),In=(u,p,y)=>{let _=u[2]-u[0]>=u[3]-u[1],S=_?(u[3]-u[1])/2:(u[2]-u[0])/2,T=Math.abs(_?y-(u[1]+u[3])/2:p-(u[0]+u[2])/2);return u[4]+(u[5]-u[4])*(1-T/S)};function ln(u,p,y,_,S,T){let I=1,U=u+_*.3,C=p+S*.3,B=y+T*.3,z=Yt(U,B);if(z&&C<In(z,U,B)-.2){I*=1-.62*Os(1.6,z[5],p);let W=Math.min(u-z[0],z[2]-u,y-z[1],z[3]-y);I*=.78+.22*Os(0,1.6,W),I*=.86+.14*Os(0,.8,p)}else S<.5&&(I*=.74+.26*Os(0,1.1,p));return I}let Mn=null;function xe(u,p,y,_,S){Mn&&(_=!0),y&&u.applyMatrix4(y),u.index&&(u=u.toNonIndexed()),u.attributes.normal||u.computeVertexNormals(),u.attributes.uv||u.setAttribute("uv",new gt(new Float32Array(u.attributes.position.count*2),2));let T=u.attributes.position,I=u.attributes.normal,U=new Float32Array(T.count*3);for(let B=0;B<T.count;B++){let z=_?1:ln(T.getX(B),T.getY(B),T.getZ(B),I.getX(B),I.getY(B),I.getZ(B));U[B*3]=z*(S?S.r:1),U[B*3+1]=z*(S?S.g:1),U[B*3+2]=z*(S?S.b:1)}u.setAttribute("color",new gt(U,3));for(let B of Object.keys(u.attributes))["position","normal","uv","color"].includes(B)||u.deleteAttribute(B);u.clearGroups();let C=Mn||ht;C.has(p)||C.set(p,[]),C.get(p).push(u)}let Se=(u,p,y,_=0,S=0,T=0,I=1)=>new Nt().compose(new F(u,p,y),new Ft().setFromEuler(new Sn(S,_,T,"YXZ")),new F(I,I,I));function lt(u,p,y,_,S,T,I,U=0,C=2,B=1){let z=new It(u,p,y,1,B,1),W=z.attributes.uv,Z=[[y,p],[y,p],[u,y],[u,y],[u,p],[u,p]],fe=W.count/6;for(let we=0;we<6;we++)for(let qe=0;qe<fe;qe++){let Xe=we*fe+qe;W.setXY(Xe,W.getX(Xe)*Z[we][0]/C,W.getY(Xe)*Z[we][1]/C)}xe(z,_,Se(S,T,I,U))}function Rt(u,p,y,_,S,T,I,U=8,C=0,B=0,z=0,W=1){let Z=new Qt(u,p,y,U,1),fe=Z.attributes.uv;for(let we=0;we<fe.count;we++)fe.setXY(we,fe.getX(we)*Math.PI*(u+p)/W,fe.getY(we)*y/W);xe(Z,_,Se(S,T,I,B,C,z))}function xi(u){let p=u.index?u.toNonIndexed():u,y=[],_=u.groups.length?u.groups:[{start:0,count:p.attributes.position.count,materialIndex:0}];for(let S of _){let T=new Xt;for(let I of["position","normal","uv"]){let U=p.attributes[I];U&&T.setAttribute(I,new gt(U.array.slice(S.start*U.itemSize,(S.start+S.count)*U.itemSize),U.itemSize))}y[S.materialIndex]=y[S.materialIndex]?Er([y[S.materialIndex],T]):T}return y}let si=[],cn=[],ri=(u,p,y,_,S=0)=>{let T=Math.cos(S),I=Math.sin(S),U=[[-y/2,-_/2],[y/2,-_/2],[y/2,_/2],[-y/2,_/2]].map(([C,B])=>[u+C*T+B*I,p-C*I+B*T]);for(let C=0;C<4;C++)si.push([...U[C],...U[(C+1)%4],.05])};function un(u,p,y){let _=new ii;u.forEach(([U,C],B)=>B?_.lineTo(U,C):_.moveTo(U,C)),_.closePath();for(let U of p){let C=new Rs,B=U.at-U.w/2,z=U.at+U.w/2,W=U.y+U.h;C.moveTo(B,U.y),C.lineTo(z,U.y),U.arch?(C.lineTo(z,W-U.w/2),C.absarc(U.at,W-U.w/2,U.w/2,0,Math.PI,!1)):(C.lineTo(z,W),C.lineTo(B,W)),C.closePath(),_.holes.push(C)}let S=new Vi(_,{depth:y,bevelEnabled:!1,curveSegments:12});S.translate(0,0,-y/2);let[T,I]=xi(S);for(let U of[T,I])if(U){let C=U.attributes.uv;for(let B=0;B<C.count;B++)C.setXY(B,C.getX(B)/2.2,C.getY(B)/2.2)}return[T,I]}function Gn(u,p,y,_,S,T,I,U=[],C=null,B=L.ash){let z=Math.hypot(y-u,_-p),W=-Math.atan2(_-p,y-u),Z=Se(u,0,p,W),fe=(Q,pe,Oe=0,Ye=0,Ze=0)=>{Q&&xe(Q,pe,Z.clone().multiply(Se(Oe,Ye,Ze)))},we=U.filter(Q=>!Q.y).sort((Q,pe)=>Q.at-pe.at),qe=U.filter(Q=>Q.y),Xe=qe.filter(Q=>Q.y+Q.h<=S-.15),tt=qe.filter(Q=>Q.y+Q.h>S-.15),Ge=0,ce=[];for(let Q of we)ce.push([Ge,Q.at-Q.w/2]),Ge=Q.at+Q.w/2;ce.push([Ge,z]);for(let[Q,pe]of ce){if(pe-Q<.02)continue;let[Oe,Ye]=un([[0,0],[pe-Q,0],[pe-Q,S],[0,S]],Xe.filter(Ze=>Ze.at>Q&&Ze.at<pe).map(Ze=>Object.assign({},Ze,{at:Ze.at-Q})),T);if(fe(Oe,I,Q),fe(Ye,B,Q),si.push([u+(y-u)*Q/z,p+(_-p)*Q/z,u+(y-u)*pe/z,p+(_-p)*pe/z,T/2]),I!==L.stone){let Ze=new It(pe-Q,.42,T+.14);Ze.translate((Q+pe)/2,.21,0);let Qe=Ze.attributes.uv,mt=Math.max(pe-Q,T)/2.2;for(let Dt=0;Dt<Qe.count;Dt++)Qe.setXY(Dt,Qe.getX(Dt)*mt,Qe.getY(Dt)*.2);xe(Ze,L.stone,Z.clone())}}for(let Q of we){let pe=Q.at-Q.w/2,Oe=Q.at+Q.w/2,Ye=Q.w/2;if(Q.arch){let Ze=new ii;Ze.moveTo(pe,Q.h-Ye),Ze.absarc(Q.at,Q.h-Ye,Ye,Math.PI,0,!0),Ze.lineTo(Oe,S),Ze.lineTo(pe,S),Ze.closePath();let Qe=new Vi(Ze,{depth:T,bevelEnabled:!1,curveSegments:12});Qe.translate(0,0,-T/2);let[mt,Dt]=xi(Qe);for(let Gt of[mt,Dt]){let sn=Gt.attributes.uv;for(let Wn=0;Wn<sn.count;Wn++)sn.setXY(Wn,sn.getX(Wn)/2.2,sn.getY(Wn)/2.2)}fe(mt,I),fe(Dt,B);let qt=new ii;qt.moveTo(pe-.3,Q.h-Ye),qt.absarc(Q.at,Q.h-Ye,Ye+.3,Math.PI,0,!0),qt.lineTo(Oe,Q.h-Ye),qt.absarc(Q.at,Q.h-Ye,Ye,0,Math.PI,!1),qt.closePath();let $t=new Vi(qt,{depth:T+.04,bevelEnabled:!1,curveSegments:12});$t.translate(0,0,-T/2-.02);let wt=$t.attributes.uv;for(let Gt=0;Gt<wt.count;Gt++)wt.setXY(Gt,wt.getX(Gt)/1.2,wt.getY(Gt)/1.2);xe($t,I===L.lime?L.ash:L.stone,Z.clone())}else{let Ze=new It(Q.w+.02,S-Q.h,T);Ze.translate(Q.at,Q.h+(S-Q.h)/2,0),xe(Ze,I,Z.clone());let Qe=new It(Q.w+.5,.2,T+.06);Qe.translate(Q.at,Q.h+.1,0),xe(Qe,L.oak,Z.clone())}if(Q.leaf!==!1){let Ze=Q.w-.04,Qe=Q.arch?Q.h-Ye*.25:Q.h,mt=-1,Dt=mt*-1.3,qt=Z.clone().multiply(Se(pe+.03,0,mt*(T/2-.06),Dt)),$t=new It(Ze,Qe,.07);$t.translate(Ze/2,Qe/2,0),xe($t,L.oak,qt.clone());for(let wt of[.45,Qe-.5]){let Gt=new It(Ze*.8,.06,.09);Gt.translate(Ze*.4,wt,0),xe(Gt,L.iron,qt.clone())}}}for(let Q of Xe.concat(tt)){for(let pe of[-1,1]){let Oe=new It(Q.w/2,Q.h-Q.w/2,.05);Oe.translate(-pe*Q.w/4,0,0),xe(Oe,L.oak,Z.clone().multiply(Se(Q.at+pe*Q.w/2,Q.y+(Q.h-Q.w/2)/2,-T/2-.04,-pe*1.35)))}us.push({x:u+(y-u)*Q.at/z,z:p+(_-p)*Q.at/z,y:Q.y+Q.h/2,w:Q.w,h:Q.h,nx:-(_-p)/z,nz:(y-u)/z})}for(let Q of we)us.push({x:u+(y-u)*Q.at/z,z:p+(_-p)*Q.at/z,y:Q.h/2,w:Q.w,h:Q.h,nx:-(_-p)/z,nz:(y-u)/z,door:!0});if(C){let[Q,pe]=C,[Oe,Ye]=un([[0,S],[z,S],[z/2+pe,Q],[z/2-pe,Q]],tt,T);fe(Oe,I),fe(Ye,B)}return{L:z,ry:W}}let us=[];function Ln(u,p,y,_,S,T,I,U=!1,C=null){let z=_/2+.55,W=y/2+(U?.55:.35),Z=.42,fe=S-.55*(T-S)/(_/2),we=T-fe,qe=Math.hypot(z,we),Xe=U?Math.max(.4,W-z*.95):W,tt=I?Se(u,0,p,Math.PI/2):Se(u,0,p),Ge=(pe,Oe,Ye,Ze,Qe,mt)=>{let Dt=new Xt,qt=[pe,Oe,Ye],$t=Qe;new F().subVectors(new F(...Oe),new F(...pe)).cross(new F().subVectors(new F(...Ye),new F(...pe))).dot(mt)<0&&(qt=[pe,Ye,Oe],$t=[Qe[0],Qe[2],Qe[1]]),Dt.setAttribute("position",new gt(qt.flat(),3)),Dt.setAttribute("uv",new gt($t.flat(),2)),Dt.computeVertexNormals(),xe(Dt,Ze,tt.clone())};for(let pe of[1,-1]){let Oe=new xn(2,1,10,6),Ye=Oe.attributes.position,Ze=Oe.attributes.uv;for(let wt=0;wt<Ye.count;wt++){let Gt=Ye.getX(wt),sn=Ye.getY(wt)+.5,Wn=W+(Xe-W)*sn,fn=Gt*Wn,Vd=Math.sin(sn*Math.PI)*.09*(1-Math.abs(Gt)*.5)+(o()-.5)*.035;Ye.setXYZ(wt,fn,fe+we*sn-Vd+Z/2,pe*z*(1-sn)),Ze.setXY(wt,fn/1.6,sn*qe/1.6)}pe<0&&Oe.index.array.reverse(),Oe.computeVertexNormals(),xe(Oe,L.thatch,tt.clone());let Qe=new xn(2,1,1,4),mt=Qe.attributes.position,Dt=Qe.attributes.uv;for(let wt=0;wt<mt.count;wt++){let Gt=mt.getX(wt),sn=mt.getY(wt)+.5,Wn=Gt*(W-.1+(Xe-W)*sn);mt.setXYZ(wt,Wn,fe+we*sn-Z/2,pe*(z-.05)*(1-sn)),Dt.setXY(wt,Wn,sn*qe)}pe>0&&Qe.index.array.reverse(),Qe.computeVertexNormals(),xe(Qe,L.soot,tt.clone());let qt=new It(2*W,Z*1.15,.32,6,1,1);qt.translate(0,fe,pe*(z-.12));let $t=qt.attributes.uv;for(let wt=0;wt<$t.count;wt++)$t.setXY(wt,$t.getX(wt)*W,$t.getY(wt)*.3);xe(qt,L.thatch,tt.clone());for(let wt=-W+.5;wt<W-.3;wt+=.6){let Gt=Math.max(0,(Math.abs(wt)-Xe)/(W-Xe||1));if(U&&Gt>.98)continue;let sn=new It(.11,.14,qe*(1-Gt)-.2);sn.rotateX(pe*Math.atan2(we,z)),sn.translate(wt,fe+we*(1-Gt)/2-Z/2-.09,pe*z*(1-(1-Gt)/2)),xe(sn,L.oak,tt.clone())}for(let wt of[.33,.66]){let Gt=new It(2*(W+(Xe-W)*wt)-.4,.2,.2);Gt.translate(0,fe+we*wt-Z/2-.26,pe*z*(1-wt)),xe(Gt,L.oak,tt.clone())}}if(U)for(let pe of[-1,1]){let Oe=[pe*W,fe+Z/2,-z],Ye=[pe*W,fe+Z/2,z],Ze=[pe*Xe,T+Z/2,0],Qe=new F(pe,1,0);Ge(Oe,Ye,Ze,L.thatch,[[-z/1.6,0],[z/1.6,0],[0,qe/1.6]],Qe),Ge([Oe[0]-pe*.1,fe-Z/2,Oe[2]+.05],[Ye[0]-pe*.1,fe-Z/2,Ye[2]-.05],[Ze[0],T-Z/2,0],L.soot,[[0,0],[z,0],[z/2,qe]],new F(-pe,-1,0));let mt=new It(.32,Z*1.15,2*z);mt.translate(pe*(W-.12),fe,0),xe(mt,L.thatch,tt.clone())}let ce=new Qt(.3,.3,2*Xe+.3,10,1);ce.rotateZ(Math.PI/2),ce.translate(0,T+Z/2-.12,0);let Q=ce.attributes.uv;for(let pe=0;pe<Q.count;pe++)Q.setXY(pe,Q.getX(pe)*1.3,Q.getY(pe)*Xe/.8);if(xe(ce,L.thatch,tt.clone()),!U)for(let pe of[-1,1]){let Oe=new ii;Oe.moveTo(-z,fe-Z*.6),Oe.lineTo(0,T-Z*.6+.2),Oe.lineTo(z,fe-Z*.6),Oe.lineTo(z,fe+Z*.6),Oe.lineTo(0,T+Z*.6+.2),Oe.lineTo(-z,fe+Z*.6),Oe.closePath();let Ye=new Vi(Oe,{depth:.3,bevelEnabled:!1});Ye.rotateY(Math.PI/2),Ye.translate(pe*W-(pe>0?.3:0),0,0);let Ze=Ye.attributes.uv;for(let Qe=0;Qe<Ze.count;Qe++)Ze.setXY(Qe,Ze.getX(Qe)/1.6,Ze.getY(Qe)/1.6);xe(Ye,L.thatch,tt.clone())}if(C!=null){let pe=C,Oe=I?[u,p+pe]:[u+pe,p];lt(1.3,1,1.3,L.oak,Oe[0],T+.45,Oe[1],0,1);for(let Ze=-1;Ze<=1;Ze+=2)lt(1.34,.08,.04,L.soot,Oe[0],T+.3+Ze*.2,Oe[1]+.66,0,1);let Ye=new yr(1.2,.85,4,1);Ye.rotateY(Math.PI/4),Ye.translate(Oe[0],T+1.35,Oe[1]),xe(Ye,L.thatch)}return{ey:fe,hw:z,hl:W}}function oi(u){let{cx:p,cz:y,w:_,d:S,h:T,ridge:I,t:U=.9,mat:C=L.lime}=u,B=p-_/2,z=p+_/2,W=y-S/2,Z=y+S/2,fe=(Q,pe)=>(u.open||[]).filter(Oe=>Oe.side===Q).map(Oe=>Object.assign({arch:!0,y:0},Oe,{at:pe/2+(Q==="n"||Q==="e"?-Oe.at:Oe.at)}));u.noRoom||dt.push([B,W,z,Z,T,I]);let we=C===L.lime?L.ash:C,qe=I-.5,Xe=.25;Gn(B+U/2,Z-U/2,z-U/2,Z-U/2,T,U,C,fe("s",_-U),null,we),Gn(z-U/2,W+U/2,B+U/2,W+U/2,T,U,C,fe("n",_-U),null,we),Gn(B+U/2,W+U/2,B+U/2,Z-U/2,T,U,C,fe("w",S-U),u.hips?null:[qe,Xe],we),Gn(z-U/2,Z-U/2,z-U/2,W+U/2,T,U,C,fe("e",S-U),u.hips?null:[qe,Xe],we);let tt=new xn(_-U*2+.1,S-U*2+.1);tt.rotateX(-Math.PI/2),tt.translate(p,.025,y);let Ge=tt.attributes.uv;for(let Q=0;Q<Ge.count;Q++)Ge.setXY(Q,Ge.getX(Q)*(_-2*U)/3,Ge.getY(Q)*(S-2*U)/3);xe(tt,u.floor||L.floor);let ce=Ln(p,y,_,S,T,I,!1,u.hips,u.louvre);return{x0:B,x1:z,z0:W,z1:Z,t:U,h:T,ridge:I,ix0:B+U,ix1:z-U,iz0:W+U,iz1:Z-U,ey:ce.ey}}let Pr=[[-44,-31],[41,-33],[43,32],[-42,34]];for(let u=0;u<4;u++){let[p,y]=[Pr[u],Pr[(u+1)%4]],_=Math.hypot(y[0]-p[0],y[1]-p[1]),S=u===1?[{at:Math.hypot(42.03-41,.45+33),w:3.6,h:2.2,y:0,arch:!1,leaf:!1}]:[];Gn(p[0],p[1],y[0],y[1],2.2,1.3,L.stone,S);let T=new It(_,.14,1.45);T.translate(_/2,2.27,0);let I=T.attributes.uv;for(let U=0;U<I.count;U++)I.setXY(U,I.getX(U)*_/2.2,I.getY(U)*.66);S.length||xe(T,L.stone,Se(p[0],0,p[1],-Math.atan2(y[1]-p[1],y[0]-p[0]))),lt(1.8,2.5,1.8,L.stone,p[0],1.25,p[1],-Math.atan2(y[1]-p[1],y[0]-p[0]),2.2)}let fs=42.03,So=.45;lt(1.6,3.8,1.6,L.stone,fs,1.9,So-2.7),lt(1.6,3.8,1.6,L.stone,fs,1.9,So+2.7),Ln(fs,So,7.2,3.6,3.8,5.6,!0);for(let u of[-1,1]){let p=new It(.08,2.9,1.75);p.translate(0,1.45,u*.88),xe(p,L.oak,Se(fs-.6,0,So+u*1.75,u*-1.2))}let jt=oi({cx:-20,cz:-12,w:17,d:11,h:3.6,ridge:9.4,louvre:.5,open:[{side:"s",at:5.5,w:1.7,h:3},{side:"n",at:5.5,w:1.7,h:3},{side:"s",at:-4.5,w:.62,h:1.3,y:1.55},{side:"s",at:.5,w:.62,h:1.3,y:1.55},{side:"n",at:-2,w:.62,h:1.3,y:1.55},{side:"w",at:0,w:.7,h:1.6,y:4.3},{side:"e",at:0,w:.62,h:1.4,y:4}]}),Ti=oi({cx:-1,cz:-20,w:13,d:7.5,h:3.3,ridge:7.8,open:[{side:"s",at:-3.4,w:1.3,h:2.5},{side:"s",at:1.8,w:.6,h:1.2,y:1.4},{side:"s",at:4.6,w:.6,h:1.2,y:1.4},{side:"w",at:0,w:.55,h:1.2,y:1.5}]}),Ir=oi({cx:-24,cz:14,w:10,d:6.5,h:2.9,ridge:6.6,mat:L.stone,louvre:-1.5,open:[{side:"e",at:-.4,w:1.4,h:2.3},{side:"s",at:1.5,w:.55,h:.9,y:1.4}]}),Bn=oi({cx:8,cz:24,w:22,d:6.5,h:2.6,ridge:6.2,mat:L.daub,hips:!0,open:[{side:"n",at:-6,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:2,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:7.5,w:.55,h:.8,y:1.3,arch:!1}]}),el=oi({cx:24,cz:-20,w:16,d:8,h:3,ridge:7.6,mat:L.daub,hips:!0,open:[{side:"s",at:0,w:3.2,h:2.9,arch:!1,leaf:!1},{side:"n",at:0,w:3.2,h:2.9,arch:!1,leaf:!1}]});oi({cx:33,cz:16,w:5.5,d:4,h:2,ridge:4.2,mat:L.daub,hips:!0,open:[{side:"w",at:0,w:1,h:1.5,arch:!1,leaf:!1}]}),oi({cx:-37.5,cz:-25.5,w:3,d:2.6,h:2.1,ridge:3.8,mat:L.daub,hips:!0,open:[{side:"s",at:0,w:.9,h:1.8,arch:!1}]});for(let u of[Bn,el]){for(let p=u.x0+.3;p<=u.x1-.2;p+=2.2)for(let y of[u.z0-.02,u.z1+.02])lt(.22,u.h,.08,L.oak,p,u.h/2,y,0,1);for(let p of[u.z0-.02,u.z1+.02])lt(u.x1-u.x0,.22,.08,L.oak,(u.x0+u.x1)/2,u.h-.15,p,0,1)}let yt=-12,$n=-19.6,vi=[yt-2.7,yt+2.7],zn=[-26,-22.4,-18.8,-15.2],Ai=5;for(let u of zn)for(let p of vi)Rt(.19,.21,Ai,L.chev,u,Ai/2,p,8,0,0,0,.62),cn.push([u,p,.3]);for(let u of vi)lt(zn[3]-zn[0]+1.2,.3,.3,L.oak,(zn[0]+zn[3])/2,Ai+.15,u,0,2);function rh(u,p,y,_,S,T=.22,I=.26){let U=Math.hypot(y-u,_-p),C=U/2,B=new ii;B.moveTo(-C,S-C-.2),B.lineTo(-C,S-C),B.absarc(0,S-C,C,Math.PI,0,!0),B.lineTo(C,S-C-.2),B.lineTo(C-I,S-C-.2),B.lineTo(C-I,S-C),B.absarc(0,S-C,C-I,0,Math.PI,!1),B.lineTo(-C+I,S-C-.2),B.closePath();let z=new Vi(B,{depth:T,bevelEnabled:!1,curveSegments:18});z.translate(0,0,-T/2);let W=z.attributes.uv;for(let Z=0;Z<W.count;Z++)W.setXY(Z,W.getX(Z)/1.4,W.getY(Z)/1.4);xe(z,L.ash,Se((u+y)/2,0,(p+_)/2,-Math.atan2(_-p,y-u)))}for(let u=0;u<3;u++)for(let p of vi)rh(zn[u],p,zn[u+1],p,Ai);for(let u of zn){rh(u,vi[0],u,vi[1],Ai+1.35,.26,.3),lt(.28,.3,jt.iz1-jt.iz0,L.oak,u,Ai+1.5,yt,0,2);for(let p of[-1,1]){let y=new It(.2,.2,1.9);y.rotateX(p*.55),y.translate(u,Ai-.75,yt+p*3.7),xe(y,L.oak)}lt(.18,jt.ridge-Ai-2,.18,L.oak,u,(jt.ridge+Ai+1.4)/2-.5,yt,0,1)}let Z_=[$n,yt];for(let u=0;u<22;u++){let p=u/22*Math.PI*2,y=new ho(.2+o()*.07,0);y.scale(1.3,.7,1);let _=y.attributes.uv;for(let S=0;S<_.count;S++)_.setXY(S,_.getX(S)*.4,_.getY(S)*.4);xe(y,L.stone,Se($n+Math.cos(p)*1.15*1.25,.09,yt+Math.sin(p)*1.15,p+o(),o()*.3,o()*.3))}cn.push([$n,yt,1.25]);let Jn=jt.ix0,Eo=3.4;lt(Eo,.32,jt.iz1-jt.iz0,L.oak,Jn+Eo/2,.16,yt,0,1.6),lt(.08,.32,jt.iz1-jt.iz0,L.oak,Jn+Eo,.16,yt,0,1);let ds=Jn+.9;lt(.75,.5,.7,L.oak,ds,.57,yt,0,1),lt(.12,1.9,.82,L.oak,ds-.38,1.27,yt,0,1);for(let u of[-1,1])lt(.7,.1,.1,L.oak,ds+.02,1.1,yt+u*.38,0,1),Rt(.06,.06,.9,L.oak,ds+.35,.77,yt+u*.38,6);lt(.6,.14,.62,L.red,ds+.04,.88,yt),lt(.06,.9,.6,L.red,ds-.3,1.45,yt);for(let u of[-1,1]){let p=new Pn(.09,10,8);xe(p,L.gold,Se(ds-.38,2.27,yt+u*.34))}{let u=new xn(jt.iz1-jt.iz0-.2,2.6);u.rotateY(Math.PI/2);let p=u.attributes.uv;for(let y=0;y<p.count;y++)p.setXY(y,p.getX(y)*3.6,p.getY(y));xe(u,L.hangR,Se(Jn+.04,1.65,yt))}{let u=new xn(1.7,2.1,6,6),p=u.attributes.position;for(let y=0;y<p.count;y++)p.setZ(y,Math.sin(p.getX(y)*3.4)*.04);u.computeVertexNormals(),u.rotateY(Math.PI/2),xe(u,L.arms,Se(Jn+.1,3.95,yt),!0)}Rt(.03,.03,1.9,L.oak,Jn+.14,5,yt,6,Math.PI/2);for(let u of[jt.iz0+.03,jt.iz1-.03])for(let[p,y]of[[-25.4,L.hangG],[-21.6,L.hangR]]){let _=new xn(2.6,1.9),S=_.attributes.uv;for(let T=0;T<S.count;T++)S.setXY(T,S.getX(T)*2.6,S.getY(T)*1.9);xe(_,y,Se(p,2.35,u,u<yt?0:Math.PI))}let oh=(()=>{let u=new ii;return u.moveTo(-.3,.32),u.lineTo(.3,.32),u.quadraticCurveTo(.32,-.1,0,-.42),u.quadraticCurveTo(-.32,-.1,-.3,.32),new Vi(u,{depth:.04,bevelEnabled:!0,bevelSize:.015,bevelThickness:.015,bevelSegments:1})})(),ah=[L.arms,L.red,L.green,L.arms,L.red,L.green,L.arms,L.red],bd=0;for(let u of zn)for(let p of vi){let y=p<yt?1:-1,_=oh.clone(),S=_.attributes.uv;for(let T=0;T<S.count;T++)S.setXY(T,S.getX(T)*1.4+.5,S.getY(T)*1.4+.5);xe(_,ah[bd++%ah.length],Se(u,3.1,p+y*.23,y>0?0:Math.PI,-.12))}function lh(u,p,y,_,S){let[T,I]=_?[y,.85]:[.85,y];if(lt(T,.07,I,L.oak,u,.78,p,0,1.4),S){lt(T+.02,.01,I+.2,L.linen,u,.82,p,0,1.2);for(let U of[-1,1])lt(_?T+.02:.01,.32,_?.01:I+.02,L.linen,_?u:u+U*.52,.66,_?p+U*.52:p,0,1.2)}for(let U of[-.38,.38])lt(_?.08:.7,.74,_?.7:.08,L.oak,_?u+U*y:u,.37,_?p:p+U*y,0,1);ri(u,p,T,I)}lh(Jn+2.35,yt,6.6,!1,!0);for(let u of[-1,1])lt(.36,.44,2,L.oak,Jn+1.55,.54,yt+u*2.15,0,1);for(let u of[-1,1]){let p=yt+u*4.1;lh(-19.9,p,6.4,!0,u<0),lt(6.4,.42,.32,L.oak,-19.9,.21,p-u*.75,0,1.4),ri(-19.9,p-u*.75,6.4,.32)}let ch=new Qt(.045,.035,.12,10),tl=new Pn(.12,12,6,0,Math.PI*2,Math.PI/2,Math.PI/2),hh=new Cs([[0,0],[.08,0],[.11,.08],[.1,.2],[.06,.28],[.065,.33],[0,.33]].map(([u,p])=>new Me(u,p)),12),wo=new Pn(.1,10,6);wo.scale(1.3,.55,1),tl.rotateX(Math.PI);let nl=(u,p,y,_)=>{for(let S=0;S<y;S++){let T=(S+.5)/y-.5,I=_?u+T*5.8:u+(o()-.5)*.3,U=_?p+(o()-.5)*.3:p+T*6.2,C=o();C<.4?xe(ch.clone(),o()<.5?L.horn:L.clay,Se(I,.88,U)):C<.65?xe(tl.clone(),L.oak,Se(I,.94,U)):C<.85?xe(wo.clone(),L.bread,Se(I,.86,U,o()*3)):xe(hh.clone(),L.glaze,Se(I,.82,U))}};nl(Jn+2.35,yt,10,!1),nl(-19.9,yt-4.1,9,!0),nl(-19.9,yt+4.1,7,!0);for(let u=0;u<5;u++)xe(ch.clone(),L.gold,Se(Jn+2.2,.88,yt-1.6+u*.8));{let u=Se(-17.3,0,-13.6,-.6),p=new Qt(.2,.22,.45,8);p.translate(0,.225,0),xe(p,L.oak,u.clone());let y=(_,S,T,I,U)=>{let C=Math.hypot(S[0]-_[0],S[1]-_[1]),B=new It(C,T,I);B.rotateZ(Math.atan2(S[1]-_[1],S[0]-_[0])),B.translate((_[0]+S[0])/2,(_[1]+S[1])/2,0),xe(B,U,u.clone())};y([0,.47],[.16,1.4],.13,.12,L.oak),y([.16,1.4],[.36,1.36],.07,.05,L.oak),y([.36,1.36],[.6,1.2],.07,.05,L.oak),y([.6,1.2],[.1,.5],.05,.05,L.oak);for(let _=0;_<10;_++){let S=(_+1)/11,T=.02+S*.14,I=.55+S*.82,U=.16+S*.44,C=1.39-S*.19,B=new Qt(.003,.003,1,3),z=Math.hypot(U-T,C-I);B.scale(1,z,1),B.rotateZ(-Math.atan2(U-T,C-I)),B.translate((T+U)/2,(I+C)/2,0),xe(B,L.gold,u.clone(),!0)}lt(.5,.04,.5,L.oak,-13.4,.55,-12.4,.3,.5),lt(.3,.55,.3,L.oak,-13.4,.27,-12.4,.3,.5),cn.push([-13.4,-12.4,.4]);for(let _=0;_<7;_++)for(let S=0;S<7;S++)(_+S)%2&&lt(.06,.006,.06,L.soot,-13.4+(_-3)*.062,.573,-12.4+(S-3)*.062,0,.5);for(let _=0;_<9;_++)Rt(.014,.014,.05,_?L.oak:L.gold,-13.4+(o()-.5)*.38,.6,-12.4+(o()-.5)*.38,6)}let uh=[[zn[0],vi[0]+.25],[zn[0],vi[1]-.25],[zn[2],vi[0]+.25],[zn[2],vi[1]-.25]];for(let[u,p]of uh)Rt(.025,.02,.5,L.iron,u,2.75,p,5),Rt(.04,.03,.45,L.oak,u,3.05,p,6);{lt(2.2,.5,1.7,L.oak,3,.3,-21.4,0,1),lt(2.15,.22,1.65,L.red,3,.62,-21.4,0,1),lt(.5,.14,1.5,L.linen,3+.8,.78,-21.4,0,1);for(let[S,T]of[[-1.1,-.85],[1.1,-.85],[-1.1,.85],[1.1,.85]])Rt(.05,.05,2.4,L.oak,3+S,1.2,-21.4+T,6);lt(2.3,.06,1.8,L.oak,3,2.4,-21.4,0,1);for(let[S,T,I,U]of[[2.3,.02,0,-.88],[.02,1.8,1.12,0]])lt(S,1.6,T,L.green,3+I,1.6,-21.4+U,0,1);for(let S of[-1,1]){let T=new xn(.6,1.9,4,1),I=T.attributes.position;for(let U=0;U<I.count;U++)I.setZ(U,Math.sin(I.getX(U)*18)*.04);T.computeVertexNormals(),xe(T,L.green,Se(3-1.12+.3,1.42,-21.4+S*.87))}ri(3,-21.4,2.3,1.8),lt(1.1,.6,.6,L.oak,-1.8,.3,Ti.iz0+.4,0,.8),lt(1.12,.06,.62,L.iron,-1.8,.58,Ti.iz0+.4,0,.8),ri(-1.8,Ti.iz0+.4,1.1,.6),lt(.9,.5,.5,L.oak,-6,.25,Ti.iz1-.35,0,.8),ri(-6,Ti.iz1-.35,.9,.5),lt(.55,.45,.5,L.oak,0,.45,-19.5,0,.8),lt(.08,1.1,.5,L.oak,-.24,.9,-19.5,0,.8),lt(.5,.1,.5,L.red,.02,.73,-19.5);let y=new xn(3,1.8);xe(y,L.hangG,Se(-1.2,1.9,Ti.iz0+.03));let _=new Qt(.35,.2,.3,10,1,!0);xe(_,L.iron,Se(-2.4,.55,-19.4)),Rt(.03,.03,.45,L.iron,-2.4,.2,-19.4,4)}let _i=-26.8,yi=14;for(let u=0;u<12;u++){let p=u/12*Math.PI*2,y=new ho(.17,0);xe(y,L.stone,Se(_i+Math.cos(p)*.7,.08,yi+Math.sin(p)*.7,o()*3))}cn.push([_i,yi,.9]);{let u=new Pn(.38,14,8,0,Math.PI*2,Math.PI*.35,Math.PI*.65);xe(u,L.iron,Se(_i,.95,yi)),Rt(.012,.012,1.6,L.iron,_i,2.1,yi,3);for(let p of[0,2.1,4.2]){let y=new Qt(.04,.05,3.2,5);y.rotateZ(.32),y.translate(.5,1.5,0),xe(y,L.oak,Se(_i,0,yi,p))}}lt(2.4,.08,.9,L.oak,-23.4,.82,12.1,0,1.2);for(let u of[-1,1])lt(.08,.78,.7,L.oak,-23.4+u*1,.39,12.1,0,1);ri(-23.4,12.1,2.4,.9),xe(wo.clone(),L.bread,Se(-23,.9,12.1)),xe(wo.clone(),L.bread,Se(-23.4,.9,12.2,1)),xe(tl.clone(),L.oak,Se(-24,.97,12));let Sd=new Cs([[0,0],[.27,0],[.32,.2],[.34,.4],[.32,.6],[.27,.8],[0,.8]].map(([u,p])=>new Me(u,p)),14);for(let u=0;u<3;u++)xe(Sd.clone(),L.oak,Se(-20.4+u*.1,0,15.9-u*.75-0,o())),cn.push([-20.4+u*.1,15.9-u*.75,.35]);for(let u=0;u<4;u++){let p=new Pn(.3,10,8);p.scale(1,1.25,.9),xe(p,L.straw,Se(-27.5+u*.55,.35,15.9,o()*3))}lt(.9,.5,.7,L.stone,-20.6,.25,19.4,0,1);{let u=new Pn(1.3,18,10,0,Math.PI*2,0,Math.PI/2),p=u.attributes.uv;for(let y=0;y<p.count;y++)p.setXY(y,p.getX(y)*4,p.getY(y)*1.2);xe(u,L.daub,Se(-17,0,19.5)),cn.push([-17,19.5,1.4])}for(let u=Bn.ix0+2.2;u<Bn.ix1-1;u+=2.2)lt(.1,1.3,2.4,L.oak,u,.65,Bn.iz1-1.2,0,1);lt(Bn.ix1-Bn.ix0-.4,.5,.4,L.oak,(Bn.ix0+Bn.ix1)/2,1.5,Bn.iz1-.3,0,1.2),lt(Bn.ix1-Bn.ix0-.4,.2,.3,L.straw,(Bn.ix0+Bn.ix1)/2,1.85,Bn.iz1-.3,0,1);for(let u=0;u<26;u++){let p=new Qt(.16,.2,.9,7);xe(p,L.straw,Se(el.ix0+.6+u%13*.5,.45+Math.floor(u/13)*0,el.iz0+.4+Math.floor(u/13)*.45,0,.1*(o()-.5)))}{let u=new Qt(.95,1,.8,16,1,!0),p=u.attributes.uv;for(let _=0;_<p.count;_++)p.setXY(_,p.getX(_)*3,p.getY(_)*.4);xe(u,L.stone,Se(8,.4,2.5)),xe(new _r(.95,16).rotateX(-Math.PI/2),L.iron,Se(8,.5,2.5),!0);for(let _ of[-1,1])lt(.14,1.7,.14,L.oak,8+_*1.05,.85,2.5,0,1);Rt(.08,.08,2.3,L.oak,8,1.55,2.5,8,0,0,Math.PI/2),cn.push([8,2.5,1.2]);let y=new Qt(.16,.13,.3,10);xe(y,L.oak,Se(8.6,.65,3.3))}for(let u=0;u<30;u++){let p=new Qt(.09+o()*.05,.1+o()*.05,1.1,7);xe(p,L.oak,Se(-9+u%8*.24,.12+Math.floor(u/8)*.2,5+(o()-.5)*.1,0,Math.PI/2))}ri(-8.2,5,2.2,1.2);{let u=new Qt(.2,2.1,1.8,14),p=u.attributes.uv;for(let S=0;S<p.count;S++)p.setXY(S,p.getX(S)*5,p.getY(S));xe(u,L.straw,Se(33,3.2,-6));let y=new Qt(2.1,2.2,2.3,14),_=y.attributes.uv;for(let S=0;S<_.count;S++)_.setXY(S,_.getX(S)*5,_.getY(S)*1.2);xe(y,L.straw,Se(33,1.15,-6)),cn.push([33,-6,2.3])}{let u=Se(20,0,6,.5),p=new It(2.6,.1,1.4);p.translate(0,.78,0),xe(p,L.oak,u.clone());for(let S of[-1,1]){let T=new It(2.6,.4,.06);T.translate(0,1,S*.7),xe(T,L.oak,u.clone());let I=new Mr(.55,.06,6,18);I.translate(-.3,.58,S*.82),xe(I,L.oak,u.clone())}let y=new It(2.2,.08,.08);y.translate(2.3,.55,.35),xe(y,L.oak,u.clone());let _=y.clone();_.translate(0,0,-.7),xe(_,L.oak,u.clone()),cn.push([20,6,1.5])}lt(1,.7,1,L.stone,37.5,.35,4.5,.1,1);function fh(u,p=1.1){for(let y=0;y<u.length-1;y++){let[_,S]=[u[y],u[y+1]],T=Math.hypot(S[0]-_[0],S[1]-_[1]),I=new It(T,p,.08);I.translate(T/2,p/2,0);let U=I.attributes.uv;for(let C=0;C<U.count;C++)U.setXY(C,U.getX(C)*T*2,U.getY(C)*p);xe(I,L.wattle,Se(_[0],0,_[1],-Math.atan2(S[1]-_[1],S[0]-_[0]))),si.push([_[0],_[1],S[0],S[1],.06]);for(let C=0;C<=T;C+=.6)Rt(.035,.035,p+.15,L.oak,_[0]+(S[0]-_[0])*C/T,(p+.15)/2,_[1]+(S[1]-_[1])*C/T,5)}}fh([[30.2,18],[30.2,22.5],[36,22.5],[36,18.2]]),fh([[-36,18],[-36,26],[-30,26]],.95);let dh=[[-120,-60,.3],[-150,-20,1.1],[-128,82,-.4],[-160,60,.7],[110,-95,.2],[-60,-120,1.4]];for(let[u,p,y]of dh){let _=re(u,p),S=Se(u,_,p,y),T=new It(7,2,4.2);T.translate(0,1,0);let I=T.attributes.uv;for(let B=0;B<I.count;B++)I.setXY(B,I.getX(B)*3,I.getY(B));xe(T,L.daub,S.clone(),!0);let U=new yr(4.4,3,4,1);U.rotateY(Math.PI/4),U.scale(1.25,1,.78),U.translate(0,3.4,0);let C=U.attributes.uv;for(let B=0;B<C.count;B++)C.setXY(B,C.getX(B)*6,C.getY(B)*3);xe(U,L.thatch,S.clone(),!0),si.push([u-4,p,u+4,p,2.4])}let Bt=u=>new at(u),Mt=(u,p,y,_,S=7)=>{let T=new F(...u),I=new F(...p),U=T.distanceTo(I),C=new Qt(_,y,U,S);return C.applyQuaternion(new Ft().setFromUnitVectors(new F(0,1,0),I.clone().sub(T).normalize())),C.translate((u[0]+p[0])/2,(u[1]+p[1])/2,(u[2]+p[2])/2),C},kt=(u,p,y,_,S=1,T=1,I=1,U=10)=>{let C=new Pn(u,U,Math.max(6,U*.7|0));return C.scale(S,T,I),C.translate(p,y,_),C},Lr=(u,p,y,_,S,T)=>{let I=new It(u,p,y);return I.translate(_,S,T),I},To=(u,p=12)=>new Cs(u.map(([y,_])=>new Me(y,_)),p),pt={madder:10108716,woad:4875920,weld:10261584,fawn:10916719,grey:8814711,brown:6967352,green:5072448,black:3486254,linen:14867661,rust:9065778,plum:6175306},ph=[2826006,4008475,5913634,7232064,9075304,2300436,8014374],zs=Bt(4008734),mh=[14198924,13145978,12159596,14726298,12750964];function gh(u,p,y,_,S){u(Mt([p,y+.93,0],[p*1.02,y+.5,.018],.086,.058,12),L.cloth,_),u(kt(.058,p*1.02,y+.5,.018,1,1,1,12),L.cloth,_),u(Mt([p*1.02,y+.5,.018],[p,y+.12,-.008],.057,.04,12),L.cloth,_),u(kt(.058,p*1.01,y+.34,-.018,.95,1.9,1,10),L.cloth,_),u(Mt([p,y+.2,-.006],[p,y+.05,0],.046,.054,12),L.coat,S),u(kt(.056,p,y+.048,.055,.92,.72,2.05,12),L.coat,S)}function Kn(u,p,y,_={}){let S=_.y!=null?_.y:re(u,p),T=Se(u,S,p,y,0,0,_.h||1),I=(ce,Q,pe)=>xe(ce,Q,T.clone(),!1,pe),U=Bt(_.tunic||pt.fawn),C=Bt(_.hose||pt.brown),B=Bt(_.hair||ph[o()*ph.length|0]),z=Bt(mh[o()*mh.length|0]),W=Bt(1840402),Z=Bt(15130320),fe=Bt(9062974),we=_.sit||0,qe=we?we+.08-.92:0;if(_.woman&&!we){I(To([[0,.02],[.27,.02],[.25,.2],[.215,.55],[.185,.85],[.155,1],[.165,1.1],[.19,1.22],[.205,1.32],[.19,1.4],[.14,1.46],[.065,1.5],[0,1.5]],18),L.cloth,U);{let ce=new Mr(.158,.012,5,20);ce.rotateX(Math.PI/2),ce.scale(1,1,.74),ce.translate(0,1,0),I(ce,L.coat,Bt(_.girdle||6965802))}}else if(we)for(let ce of[-.095,.095])I(Mt([ce,we+.08,-.02],[ce*1.05,we+.08,.42],.09,.065,12),L.cloth,_.woman?U:C),I(kt(.064,ce*1.05,we+.07,.42,1,1,1,12),L.cloth,_.woman?U:C),I(Mt([ce*1.05,we+.06,.43],[ce*1.05,.1,.46],.058,.042,12),L.cloth,_.woman?U:C),I(Mt([ce*1.05,.18,.46],[ce*1.05,.05,.46],.046,.054,12),L.coat,zs),I(kt(.056,ce*1.05,.048,.52,.92,.72,2.05,12),L.coat,zs),I(Mt([ce*.95,we+.1,-.02],[ce*1.15,we+.02,.5],.1,.12,12),L.cloth,U);else if(!_.noLegs)for(let ce of[-.095,.095])gh(I,ce,0,C,zs);if(!(_.woman&&!we)){let Q=To((we?[[0,.9],[.21,.9],[.2,.95],[.17,1.02],[.19,1.12],[.215,1.25],[.22,1.36],[.2,1.42],[.15,1.47],[.065,1.5],[0,1.5]]:[[0,.5],[.25,.5],[.24,.58],[.215,.78],[.195,.93],[.172,1.02],[.19,1.12],[.215,1.25],[.22,1.36],[.2,1.42],[.15,1.47],[.065,1.5],[0,1.5]]).map(([pe,Oe])=>[pe,Oe+(we?qe:0)]),18);if(Q.scale(1,1,.72),I(Q,L.cloth,U),!_.woman){let pe=new Mr(.175,.02,6,20);pe.rotateX(Math.PI/2),pe.scale(1,1,.74),pe.translate(0,1.02+qe,0),I(pe,L.coat,zs),I(Lr(.05,.045,.02,0,1.02+qe,.13),L.gold||L.iron)}}if(_.woman&&we){let ce=To([[0,.9],[.2,.9],[.165,1],[.17,1.1],[.19,1.22],[.205,1.32],[.19,1.4],[.14,1.46],[.065,1.5],[0,1.5]].map(([Q,pe])=>[Q,pe+qe]),18);ce.scale(1,1,.72),I(ce,L.cloth,U)}let Xe=(ce,Q,pe)=>{let Oe=[ce*.205,1.385+qe,0];I(kt(.072,Oe[0]*1.02,Oe[1]+.005,Oe[2],1,.92,.95,12),L.cloth,U),I(Mt(Oe,Q,.062,.05,12),L.cloth,U),I(kt(.05,...Q,1,1,1,10),L.cloth,U);let Ye=[pe[0]-Q[0],pe[1]-Q[1],pe[2]-Q[2]],Ze=Math.hypot(...Ye),Qe=Ye.map(qt=>qt/Ze),mt=Q.map((qt,$t)=>qt+Qe[$t]*(Ze-.055));I(Mt(Q,mt,.047,.038,12),L.cloth,U);let Dt=new Pn(.036,10,8);Dt.scale(.78,1.45,.55),Dt.applyQuaternion(new Ft().setFromUnitVectors(new F(0,-1,0),new F(...Qe))),Dt.translate(mt[0]+Qe[0]*.045,mt[1]+Qe[1]*.045,mt[2]+Qe[2]*.045),I(Dt,L.skin,z),I(kt(.016,mt[0]+Qe[0]*.03-ce*.012,mt[1]+Qe[1]*.03,mt[2]+Qe[2]*.03+.022,1,1.6,1,6),L.skin,z)},tt=_.arms||(we?"table":"down");for(let ce of[-1,1])tt==="table"?Xe(ce,[ce*.25,.86,.18],[ce*.14,.87,.44]):tt==="work"?Xe(ce,[ce*.25,1.12+qe,.16],[ce*.1,1+qe,.4]):tt==="spear"?Xe(ce,ce>0?[.27,1.1,.1]:[-.27,1.1,.08],ce>0?[.3,1.2,.24]:[-.24,1.02,.26]):tt==="hold"&&ce>0?Xe(ce,[.26,1.1+qe,.14],[.24,1.18+qe,.36]):Xe(ce,[ce*.245,1.1+qe,-.01],[ce*.25,.84+qe,.03]);let Ge=1.675+qe;I(Mt([0,1.45+qe,-.005],[0,1.6+qe,.005],.056,.05,12),L.skin,z),I(kt(.104,0,Ge+.012,-.004,.9,1.04,1,18),L.skin,z),I(kt(.079,0,Ge-.058,.022,.98,.82,1.02,16),L.skin,z);{let ce=new yr(.02,.05,8);ce.rotateX(Math.PI/2+.35),ce.scale(1,1,.9),ce.translate(0,Ge-.012,.1),I(ce,L.skin,z)}for(let ce of[-1,1]){I(kt(.024,ce*.093,Ge-.005,-.004,.45,1,.8,8),L.skin,z),I(kt(.0155,ce*.034,Ge+.012,.082,1,.72,.55,10),L.coat,Z),I(kt(.0085,ce*.034,Ge+.012,.089,1,1,.6,8),L.coat,W);{let Q=new It(.04,.009,.012);Q.rotateZ(-ce*.12),Q.translate(ce*.035,Ge+.036,.091),I(Q,L.coat,_.woman||_.hood?W:B)}}if(I(Lr(.034,.007,.01,0,Ge-.052,.093),L.coat,fe),_.woman){let ce=new Pn(.12,16,10,Math.PI/2+1.05,Math.PI*2-2.1,0,2.3);ce.scale(.95,1.1,1),ce.translate(0,Ge+.015,-.008),I(ce,L.cloth,Bt(_.veil||pt.linen)),I(Mt([0,Ge-.05,-.055],[0,1.4+qe,-.1],.1,.17,14),L.cloth,Bt(_.veil||pt.linen))}else if(_.hood){let ce=new Pn(.127,16,10,Math.PI/2+.95,Math.PI*2-1.9,0,2.2);ce.scale(.95,1.1,1),ce.translate(0,Ge+.015,-.012),I(ce,L.cloth,Bt(_.hood)),I(To([[.25,1.33],[.21,1.42],[.12,1.52],[0,1.55]].map(([Q,pe])=>[Q,pe+qe]),16),L.cloth,Bt(_.hood))}else{I(new Pn(.108,16,7,0,Math.PI*2,0,1.05).scale(.93,1.06,1.02).translate(0,Ge+.014,-.004),L.coat,B);let ce=new Pn(.11,16,9,Math.PI/2+.95,Math.PI*2-1.9,0,2.05);ce.scale(.94,1.08,1),ce.translate(0,Ge+.01,-.006),I(ce,L.coat,B),_.beard&&(I(kt(.074,0,Ge-.07,.045,1.05,1.05,.82,14),L.coat,B),I(Lr(.06,.012,.014,0,Ge-.038,.094),L.coat,B))}if(_.cloak){let ce=we?.72:1.02,Q=new Qt(.215,we?.28:.34,ce,20,1,!0,Math.PI*.36,Math.PI*1.28);Q.scale(1,1,.82),Q.translate(0,1.45+qe-ce/2,-.02),I(Q,L.cloth,Bt(_.cloak)),I(kt(.026,.165,1.43+qe,.1),L.gold)}if(tt==="spear"){I(Mt([.3,.02,.27],[.3,2.35,.27],.02,.018),L.oak),I(Mt([.3,2.35,.27],[.3,2.58,.27],.03,.002,5),L.iron);let ce=oh.clone();ce.scale(1.15,1.15,1),ce.translate(-.29,1,.2),I(ce,_.shield||L.red)}tt==="hold"&&_.jug&&I(hh.clone().translate(.24,1.02+qe,.38),L.glaze),_.free||cn.push([u,p,we?.26:.3])}let xh=[];function vh(u,p={},y=1.1){let _=new Yn,S=(C,B)=>C.forEach((z,W)=>{let Z=Er(z);if(!Z)return;let fe=new Ct(Z,W);fe.castShadow=!0,B.add(fe)});Mn=new Map,Kn(0,0,0,Object.assign({},p,{y:0,free:!0,noLegs:!0})),S(Mn,_);let T=[];if(!p.woman)for(let C of[-.095,.095]){Mn=new Map,gh((z,W,Z)=>xe(z,W,null,!0,Z),0,-.92,Bt(p.hose||pt.brown),zs);let B=new Yn;B.position.set(C,.92,0),S(Mn,B),_.add(B),T.push(B)}Mn=null;let I=[],U=0;for(let C=0;C<u.length-1;C++){let B=Math.hypot(u[C+1][0]-u[C][0],u[C+1][1]-u[C][1]);I.push(B),U+=B}j.add(_),xh.push({grp:_,legs:T,path:u,segL:I,L:U,speed:y,s:o()*U,dir:1,wait:0,ph:o()*6,ry:0})}function Ed(u){for(let p of xh){if(p.wait>0){p.wait-=u,p.legs.forEach(fe=>{fe.rotation.x*=.85});continue}p.s+=p.dir*p.speed*u,(p.s>p.L||p.s<0)&&(p.s=Math.max(0,Math.min(p.L,p.s)),p.dir=-p.dir,p.wait=1.5+o()*4);let y=p.s,_=0;for(;_<p.segL.length-1&&y>p.segL[_];)y-=p.segL[_],_++;let[S,T]=p.path[_],[I,U]=p.path[_+1],C=p.segL[_]?y/p.segL[_]:0,B=S+(I-S)*C,z=T+(U-T)*C,Z=Math.atan2((I-S)*p.dir,(U-T)*p.dir)-p.ry;for(;Z>Math.PI;)Z-=2*Math.PI;for(;Z<-Math.PI;)Z+=2*Math.PI;p.ry+=Z*Math.min(1,u*6),p.ph+=u*p.speed*5.2,p.grp.position.set(B,re(B,z)+Math.abs(Math.sin(p.ph))*.035,z),p.grp.rotation.y=p.ry,p.legs.forEach((fe,we)=>{fe.rotation.x=Math.sin(p.ph+we*Math.PI)*.42})}}function Ao(u,p,y,_,S){let T=Se(u,re(u,p),p,y),I=Bt(_),U=Bt(1972501),C=(z,W,Z)=>xe(z,W,T.clone(),!1,Z),B=new Ps(.3,.85,4,12);B.rotateX(Math.PI/2),B.scale(1,1.12,1),B.translate(0,1.04,0),C(B,L.coat,I),C(kt(.3,0,1.08,.45,.95,1.05,1),L.coat,I),C(kt(.31,0,1.07,-.45,1,1.02,1),L.coat,I),C(Mt([0,1.15,.55],[0,1.58,.88],.21,.13,9),L.coat,I),C(Mt([0,1.66,.86],[0,1.36,1.13],.1,.07,9),L.coat,I),C(kt(.075,0,1.36,1.13,1,.9,1.1),L.coat,Bt(2761244));for(let z of[-1,1])C(Mt([z*.05,1.7,.84],[z*.06,1.82,.82],.03,.005,5),L.coat,I);C(Mt([0,1.28,.5],[0,1.74,.83],.045,.035,5),L.coat,U);for(let[z,W]of[[-.15,.48],[.15,.48],[-.15,-.5],[.15,-.5]])C(Mt([z,.98,W],[z,.5,W+(W<0?-.04:0)],.085,.055),L.coat,I),C(Mt([z,.5,W+(W<0?-.04:0)],[z,.06,W],.045,.042),L.coat,W>0&&_===7028002?Bt(1840658):I),C(kt(.055,z,.04,W+.01,1,.7,1.1),L.coat,U);C(Mt([0,1.25,-.78],[0,.58,-.9],.07,.03),L.coat,U),S&&(C(Lr(.66,.04,.7,0,1.36,-.02),L.cloth,Bt(pt.madder)),C(Lr(.5,.12,.56,0,1.42,-.02),L.coat,zs)),cn.push([u+Math.sin(y)*.2,p+Math.cos(y)*.2,.65])}function Ur(u,p,y,_,S,T){let I=Se(u,T??re(u,p),p,y),U=Bt(_),C=(z,W)=>xe(z,W,I.clone(),!1,U);if(S){let z=new Ps(.14,.42,4,10);z.rotateX(Math.PI/2),z.scale(1.15,.85,1),z.translate(0,.14,0),C(z,L.coat),C(Mt([-.08,.07,.2],[-.06,.05,.5],.035,.03),L.coat),C(Mt([.08,.07,.2],[.06,.05,.5],.035,.03),L.coat),C(kt(.17,.03,.17,-.24,1.1,.9,1.1),L.coat),C(kt(.16,0,.19,.2,1,1,1),L.coat),C(Mt([0,.22,.3],[0,.2,.46],.08,.07),L.coat),C(kt(.085,0,.17,.5,1,.9,1.1),L.coat),C(Mt([0,.15,.54],[0,.1,.7],.055,.025),L.coat);for(let W of[-1,1])C(Mt([W*.05,.22,.48],[W*.1,.16,.42],.035,.01,4),L.coat);C(Mt([.05,.12,-.34],[.2,.05,-.6],.03,.015),L.coat);return}let B=new Ps(.13,.42,4,10);B.rotateX(Math.PI/2),B.translate(0,.55,0),C(B,L.coat),C(kt(.16,0,.53,.2,.85,1.15,1),L.coat),C(Mt([0,.6,.3],[0,.8,.42],.075,.06),L.coat),C(Mt([0,.82,.4],[0,.74,.62],.07,.028),L.coat);for(let z of[-1,1])C(Mt([z*.04,.86,.41],[z*.07,.84,.34],.03,.01,4),L.coat);for(let[z,W]of[[-.07,.22],[.07,.22],[-.07,-.25],[.07,-.25]])C(Mt([z,.52,W],[z,.02,W+(W<0?-.05:.02)],.04,.022),L.coat);C(Mt([0,.58,-.36],[0,.3,-.58],.025,.012),L.coat),cn.push([u,p,.35])}function wd(u,p,y,_){let S=Se(u,re(u,p),p,y,0,0,.9+o()*.2),T=Bt(_<.12?4864556:_<.2?10853e3:15920351),I=Bt(_<.12?2760986:11838860),U=(B,z,W)=>xe(B,z,S.clone(),!0,W);U(kt(.4,0,.55,0,.82,.78,1.15,12),L.wool,T);let C=o()<.6;U(Mt([0,.62,.3],C?[0,.42,.5]:[0,.72,.5],.16,.12),L.wool,T),U(Mt(C?[0,.42,.5]:[0,.72,.5],C?[0,.2,.64]:[0,.74,.66],.085,.055),L.coat,I),U(kt(.075,0,C?.2:.74,C?.64:.66,.85,.9,1.1),L.coat,I);for(let B of[-1,1])U(Mt([B*.05,C?.4:.78,C?.52:.55],[B*.13,C?.38:.76,C?.5:.52],.022,.01,4),L.coat,I);for(let[B,z]of[[-.13,.22],[.13,.22],[-.13,-.24],[.13,-.24]])U(Mt([B,.35,z],[B,.01,z],.04,.03,5),L.coat,Bt(2761760))}function Td(u,p,y){let _=Se(u,re(u,p),p,y),S=Bt(2038810),T=(C,B,z)=>xe(C,B,_.clone(),!0,z||S),I=new Ps(.4,1,4,12);I.rotateX(Math.PI/2),I.scale(1,1.08,1),I.translate(0,.98,0),T(I,L.coat);let U=o()<.5;T(Mt([0,1.05,.7],U?[0,.45,1.05]:[0,1,1.05],.24,.17,9),L.coat),T(kt(.15,0,U?.35:.92,U?1.12:1.18,.9,1,1.25),L.coat);for(let C of[-1,1])T(Mt([C*.1,U?.52:1.08,U?1.04:1.08],[C*.3,U?.6:1.2,U?1:1.04],.03,.01,5),L.coat,Bt(14076848));for(let[C,B]of[[-.2,.5],[.2,.5],[-.2,-.52],[.2,-.52]])T(Mt([C,.8,B],[C,.02,B],.085,.055),L.coat);T(Mt([0,1.2,-.85],[0,.45,-.95],.04,.03,5),L.coat)}function Ad(u,p,y){let _=Se(u,re(u,p),p,y,0,0,.9+o()*.2),S=(I,U,C)=>xe(I,U,_.clone(),!0,C),T=Bt(o()<.7?15921126:10130570);S(kt(.2,0,.3,0,.78,.72,1.25),L.coat,T),S(Mt([0,.36,.18],[0,.62,.25],.05,.04),L.coat,T),S(kt(.055,0,.65,.27),L.coat,T),S(Mt([0,.64,.3],[0,.62,.38],.022,.006,5),L.coat,Bt(14715434));for(let I of[-1,1])S(Mt([I*.06,.16,0],[I*.06,0,.02],.015,.012,4),L.coat,Bt(14715434))}let il=yt;Kn(44.4,-1.75,Math.PI/2,{arms:"spear",tunic:pt.madder,hose:pt.black,cloak:pt.woad,beard:!0,h:1.03}),Kn(44.4,2.65,Math.PI/2,{arms:"spear",tunic:pt.woad,hose:pt.brown,cloak:pt.green,shield:L.red,h:1}),Ao(36.2,6.6,-2.2,5912608,!0);let sl=(u,p,y,_,S)=>Kn(u,p,y,{sit:S?.76:.42,y:0,tunic:[pt.madder,pt.woad,pt.green,pt.weld,pt.rust,pt.plum][_%6],hose:pt.black,cloak:S&&_%2?[pt.woad,pt.madder][_%2]:_%3===0?pt.fawn:0,beard:_%3===1,woman:!S&&_%4===2,veil:_%8===2?pt.linen:14274488});[-21.7,-20.7,-19.7,-17.9,-17].forEach((u,p)=>sl(u,il-4.1+.75,Math.PI,p)),[-21.4,-20.4,-17.6].forEach((u,p)=>sl(u,il+4.1-.75,0,p+5)),[-2.55,-1.75,1.75,2.55].forEach((u,p)=>sl(Jn+1.55,il+u,Math.PI/2,p,!0)),Kn(-16.8,-9.6,-Math.PI/2-.3,{arms:"hold",jug:!0,tunic:pt.fawn,hose:pt.grey}),Kn(-14.6,-13.9,-Math.PI/2+.5,{tunic:pt.green,cloak:pt.madder,beard:!0,hair:9075304}),Ur(-17.4,-11,-2.3,9401428,!0,0),Ur(-21.3,-12.6,1.2,4865846,!0,0),Kn(-25.95,13.35,Math.atan2(-.85,.65),{arms:"work",tunic:pt.brown,hose:pt.grey,hood:pt.fawn}),Kn(-23.4,12.85,Math.PI,{arms:"work",woman:!0,tunic:pt.weld,veil:14274488}),Ao(4.6,18.6,Math.PI/2,7028002),Ao(12.4,18.9,-Math.PI/2+.2,9407104),Ao(15.2,18.7,-Math.PI/2-.15,2827296),Kn(10.6,18.3,Math.PI/2+.3,{tunic:pt.fawn,hose:pt.brown,hood:pt.green}),Kn(9.25,3.55,-2.5,{woman:!0,tunic:pt.woad,veil:14274488}),xe(new Qt(.14,.11,.26,10),L.oak,Se(9.55,.13,3.95)),Kn(-8.2,6.35,Math.PI,{arms:"work",tunic:pt.rust,hose:pt.brown}),Ur(32,20,.6,14208440),Ur(34.2,19.4,-1.9,5917244),Ur(33.4,21.5,2.6,11569760,!0);for(let u=0;u<7;u++)Ad(-34.6+o()*3.6,19.6+o()*5,o()*6.3);for(let u=0;u<46;u++){let p=o()*6.3,y=Math.sqrt(o())*26;wd(-82+Math.cos(p)*y*1.3,58+Math.sin(p)*y,o()*6.3,o())}Kn(-70,46,-.9,{tunic:pt.grey,hose:pt.brown,cloak:pt.fawn,hood:pt.brown,free:!0}),vh([[42,.4],[24,1.5],[12,1]],{tunic:pt.brown,hose:pt.grey,hood:pt.fawn},.9),vh([[-58,40],[-90,58],[-122,70]],{woman:!0,tunic:pt.weld,veil:14274488},.85);for(let u=0;u<9;u++)Td(98+o()*26,-62+o()*16,o()*6.3);{let u=new Set;for(let p of ne)for(let y=0;y<4;y++){let _=p[y],S=p[(y+1)%4],T=[_,S].map(Z=>Z.map(fe=>fe.toFixed(1)).join(",")).sort().join("|");if(u.has(T))continue;u.add(T);let I=(_[0]+S[0])/2,U=(_[1]+S[1])/2;if(Math.hypot(I,U)>480||Math.hypot(I,U)<100)continue;let C=(Math.atan2(I,-U)*180/Math.PI+360)%360;if(o()<.45||C>95&&C<135||C>200&&C<250)continue;let B=Math.hypot(S[0]-_[0],S[1]-_[1]),z=-Math.atan2(S[1]-_[1],S[0]-_[0]),W=Math.ceil(B/8);for(let Z=0;Z<W;Z++){let fe=Z/W,we=(Z+1)/W,qe=_[0]+(S[0]-_[0])*fe,Xe=_[1]+(S[1]-_[1])*fe,tt=_[0]+(S[0]-_[0])*we,Ge=_[1]+(S[1]-_[1])*we,ce=(re(qe,Xe)+re(tt,Ge))/2,Q=B/W+.05,pe=new It(Q,1,1.3),Oe=pe.attributes.uv;for(let Ze=0;Ze<Oe.count;Ze++)Oe.setXY(Ze,Oe.getX(Ze)*Q/2.2,Oe.getY(Ze)*.45);xe(pe,L.stone,Se((qe+tt)/2,ce+.32,(Xe+Ge)/2,z),!0);let Ye=new It(Q,.3,1.2);xe(Ye,L.turf,Se((qe+tt)/2,ce+.92,(Xe+Ge)/2,z),!0)}si.push([_[0],_[1],S[0],S[1],.65])}}for(let[u,p]of ht){let y=Er(p,!1);if(!y)continue;let _=new Ct(y,u);_.castShadow=_.receiveShadow=!0,_.matrixAutoUpdate=!1,j.add(_)}ht.clear();{let u=[],p=s?96:160,y=0,_=.9;for(;y<900;)u.push(y),y+=_,_*=y<60?1:1.045;u.push(900);let S=[],T=[],I=[];for(let W=0;W<u.length;W++)for(let Z=0;Z<(W?p:1);Z++){let fe=Z/p*Math.PI*2,we=Math.cos(fe)*u[W],qe=Math.sin(fe)*u[W];S.push(we,re(we,qe),qe),T.push(we/3,qe/3)}let U=(W,Z)=>W===0?0:1+(W-1)*p+Z%p;for(let W=0;W<u.length-1;W++)for(let Z=0;Z<p;Z++)W===0?I.push(0,U(1,Z+1),U(1,Z)):I.push(U(W,Z),U(W,Z+1),U(W+1,Z),U(W,Z+1),U(W+1,Z+1),U(W+1,Z));let C=new Xt;C.setAttribute("position",new gt(S,3)),C.setAttribute("uv",new gt(T,2)),C.setIndex(I),C.computeVertexNormals();let B=new kn({map:xt,roughness:1});B.onBeforeCompile=W=>{W.uniforms.splat={value:Ut},W.uniforms.earth={value:Et},W.uniforms.landC={value:O},W.uniforms.fields={value:ie},W.vertexShader=W.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <worldpos_vertex>",`#include <worldpos_vertex>
vW = (modelMatrix * vec4(transformed, 1.)).xyz;`),W.fragmentShader=W.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW; uniform sampler2D splat, earth, landC, fields;`).replace("#include <map_fragment>",`
          vec2 suv = vW.xz / ${Ie.toFixed(1)} + .5;
          float wornA = texture2D(splat, suv).r * step(0., suv.x) * step(suv.x, 1.) * step(0., suv.y) * step(suv.y, 1.);
          vec3 g1 = texture2D(map, vMapUv).rgb, g2 = texture2D(map, vMapUv * .21 + .37).rgb, e = texture2D(earth, vMapUv * .8).rgb;
          vec3 gr = mix(g1, g2, .45) * (0.86 + .28 * texture2D(map, vMapUv * .031).g);
          gr = mix(vec3(dot(gr, vec3(.3, .55, .15))), gr, .8);
          float d = length(vW.xz);
          vec3 far = texture2D(landC, vec2(vW.x, -vW.z) / ${(2*Gi).toFixed(1)} + .5).rgb * 1.08;
          vec3 fc = texture2D(fields, vW.xz / ${Wi.toFixed(1)} + .5).rgb;
          float lum = dot(mix(g1, g2, .45), vec3(.3, .55, .15)) / .36;
          vec3 fld = fc * mix(1., lum, .55) * 1.1;
          vec3 c = mix(gr, fld, smoothstep(70., 130., d));
          c = mix(c, e, smoothstep(.15, .7, wornA));
          c = mix(c, far, smoothstep(620., 880., d));
          diffuseColor.rgb *= c;`)};let z=new Ct(C,B);z.receiveShadow=!0,j.add(z)}{let u=s?192:384,p=new xn(2*Gi,2*Gi,u-1,u-1);p.rotateX(-Math.PI/2);let y=p.attributes.position;for(let T=0;T<y.count;T++){let I=y.getX(T),U=y.getZ(T),C=Math.hypot(I,U),B=se(I,U)-Ja-de(C);B-=4*(1-Os(820,1100,C)),y.setY(T,Math.max(B,-Ja-de(C)-25))}p.computeVertexNormals();let _=new kn({map:O,normalMap:G,normalMapType:Kc,roughness:1}),S=new Ct(p,_);j.add(S)}let Mi=new F().setFromSphericalCoords(1,ls.degToRad(90-Fs[1]),Math.PI-ls.degToRad(Fs[0]));Mi.set(Math.sin(ls.degToRad(Fs[0]))*Math.cos(ls.degToRad(Fs[1])),Math.sin(ls.degToRad(Fs[1])),-Math.cos(ls.degToRad(Fs[0]))*Math.cos(ls.degToRad(Fs[1])));let _h={time:{value:0},sunDir:{value:Mi},deep:{value:new at(1520711)},skyC:{value:new at(7310246)},fogC:{value:ve},fogD:{value:j.fog.density}};{let u=new xn(2*Gi*2.5,2*Gi*2.5,200,200);u.rotateX(-Math.PI/2);{let _=u.attributes.position;for(let S=0;S<_.count;S++)_.setY(S,-de(Math.hypot(_.getX(S),_.getZ(S))))}let p=new En({uniforms:_h,transparent:!0,depthWrite:!0,vertexShader:`#include <common>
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
        }`}),y=new Ct(u,p);y.position.y=-Ja+.3,y.renderOrder=-1,j.add(y)}let Dr=new wr;Dr.scale.setScalar(7e4);let Nr=Dr.material.uniforms;Nr.turbidity.value=2.6,Nr.rayleigh.value=1.7,Nr.mieCoefficient.value=.0028,Nr.mieDirectionalG.value=.8,Nr.sunPosition.value.copy(Mi),Dr.renderOrder=-2,Dr.material.depthTest=!1,j.add(Dr);{let u=new vr(h),p=new ao,y=new wr;y.scale.setScalar(60),y.material.uniforms.sunPosition.value.copy(Mi),y.material.uniforms.turbidity.value=2.6,y.material.uniforms.rayleigh.value=1.7,y.material.uniforms.mieCoefficient.value=.0028,p.add(y);let _=new Ct(new _r(50,24).rotateX(-Math.PI/2),new Ts({color:3951148}));_.position.y=-1,p.add(_),j.environment=u.fromScene(p,.04).texture,u.dispose()}let yh={time:{value:0},sunDir:{value:Mi}};{let u=new xn(12e4,12e4);u.rotateX(Math.PI/2);let p=new En({uniforms:yh,transparent:!0,depthWrite:!1,side:an,fog:!1,vertexShader:`#include <common>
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
        }`}),y=new Ct(u,p);y.position.y=1500,y.renderOrder=1,j.add(y)}let Mh=u=>{u.fragmentShader=u.fragmentShader.replace("#include <normal_fragment_begin>",_t.normal_fragment_begin.replace("normal *= faceDirection;",""))},bh={time:{value:0}};{let[u,p]=Ee(128),[y,_]=Ee(128);p.fillStyle="#76844f",p.fillRect(0,0,128,128),_.fillStyle="#000",_.fillRect(0,0,128,128);for(let Xe=0;Xe<70;Xe++){let tt=6+o()*116,Ge=(o()-.5)*34,ce=50+o()*74,Q=130+o()*90;p.strokeStyle=`rgb(${Q*.68|0},${Q*.82|0},${Q*.46|0})`,p.lineWidth=_.lineWidth=1.2+o()*2,_.strokeStyle="#fff";for(let pe of[p,_])pe.beginPath(),pe.moveTo(tt,128),pe.quadraticCurveTo(tt+Ge*.3,128-ce*.6,tt+Ge,128-ce),pe.stroke()}for(let Xe=0;Xe<6;Xe++){p.fillStyle=`rgb(${170+o()*50},${150+o()*40},90)`;let tt=10+o()*108,Ge=10+o()*40;_.fillStyle="#fff";for(let ce of[p,_])ce.beginPath(),ce.ellipse(tt,Ge,2.5,7,o()-.5,0,7),ce.fill()}let S=ee(u),T=ee(y,null,!1);S.wrapS=S.wrapT=T.wrapS=T.wrapT=On;let I=new xn(.6,.42);I.translate(0,.2,0);let U=I.clone().rotateY(Math.PI/2),C=I.clone().rotateY(Math.PI/4),B=Er([I,U,C]);B.setAttribute("normal",new gt(new Float32Array(B.attributes.position.count*3).map((Xe,tt)=>tt%3===1?1:0),3));let z=new kn({map:S,alphaMap:T,alphaTest:.5,side:an,roughness:1});z.onBeforeCompile=Xe=>{Xe.uniforms.time=bh.time,Mh(Xe),Xe.vertexShader=Xe.vertexShader.replace("#include <common>",`#include <common>
uniform float time;`).replace("#include <begin_vertex>",`#include <begin_vertex>
        vec4 ip = instanceMatrix * vec4(0.,0.,0.,1.);
        float sw = sin(time * 1.7 + ip.x * .23 + ip.z * .17) * .5 + sin(time * 3.1 + ip.x * .7) * .25;
        transformed.x += sw * .12 * position.y; transformed.z += sw * .06 * position.y;`)};let W=new As(B,z,v.grass),Z=new Nt,fe=new at,we=0,qe=0;for(;we<v.grass&&qe++<v.grass*6;){let Xe=5+Math.pow(o(),1.6)*70,tt=o()*Math.PI*2,Ge=Math.cos(tt)*Xe,ce=Math.sin(tt)*Xe;if(zt(Ge,ce)>.25||Yt(Ge,ce,1.2)||si.some(([pe,Oe,Ye,Ze,Qe])=>{let mt=Ye-pe,Dt=Ze-Oe,qt=mt*mt+Dt*Dt||1,$t=Vn(((Ge-pe)*mt+(ce-Oe)*Dt)/qt,0,1);return Math.hypot(Ge-pe-mt*$t,ce-Oe-Dt*$t)<Qe+.5}))continue;let Q=.6+o()*.9;Z.compose(new F(Ge,re(Ge,ce)-.02,ce),new Ft().setFromEuler(new Sn(0,o()*6.3,0)),new F(Q,Q*(.7+o()*.6),Q)),W.setMatrixAt(we,Z),W.setColorAt(we,fe.setHSL(.19+o()*.05,.25+o()*.15,.42+o()*.16)),we++}W.count=we,W.receiveShadow=!0,j.add(W)}let Sh={value:0};{let[u,p,y,_]=N,S=[[62,-60],[70,-20],[-75,-55],[-85,20],[-104,72],[40,75],[95,40],[-110,-15],[20,-85],[-30,90],[120,-40],[-140,-70],[150,62],[-60,-95],[85,85],[-96,44],[58,98],[130,70],[-120,100],[10,120]],T=[["Ash Medium",4404,_],["Oak Small",6606,y],["Oak Medium",2202,y]],I=s?.45:.6,U=`#include <begin_vertex>
vec2 wp = instanceMatrix[3].xz; float wph = wp.x * .043 + wp.y * .061, wy = transformed.y * transformed.y;
transformed.x += (sin(treeT * 1.3 + wph) * .5 + sin(treeT * 2.7 + wph * 1.9) * .25) * .03 * wy;
transformed.z += sin(treeT * 1.1 + wph * 1.3) * .02 * wy;`,C=(Ge,ce)=>(Ge.onBeforeCompile=Q=>{ce&&Mh(Q),Q.uniforms.treeT=Sh,Q.vertexShader=`uniform float treeT;
`+Q.vertexShader.replace("#include <begin_vertex>",U+(ce?`
transformed += objectNormal * sin(treeT * 6.5 + dot(position, vec3(91., 73., 57.)) + wph) * .0035;`:""))},Ge.customProgramCacheKey=()=>"tree"+ce,Ge);u&&(u.wrapS=u.wrapT=Oi),p&&(p.wrapS=p.wrapT=Oi,p.colorSpace=Hn);let B=C(new kn({map:u,normalMap:p,color:9076854,roughness:.95}),!1),z=new Map,W=T.map(()=>0),Z=S.map((Ge,ce)=>ce%5===1?2:ce%2?1:0);Z.forEach(Ge=>W[Ge]++);let fe=new Nt,we=new Ft,qe=new at,Xe=T.map(()=>0),tt=T.map(([Ge,ce,Q],pe)=>{if(!W[pe])return null;let Oe=new $a;Oe.loadPreset(Ge);let Ye=Oe.options;Ye.seed=ce,Ye.leaves.count=Math.round(Ye.leaves.count*(s?.6:.85)),Ye.leaves.size*=s?1.3:1.12;for(let fn in Ye.branch.segments)Ye.branch.segments[fn]=Math.max(3,Math.round(Ye.branch.segments[fn]*I));for(let fn in Ye.branch.sections)Ye.branch.sections[fn]=Math.max(1,Math.round(Ye.branch.sections[fn]*I));Ye.branch.force.direction={x:.62,y:.55,z:-.45},Ye.branch.force.strength=.018,Oe.generate();let Ze=Oe.branchesMesh.geometry,Qe=Oe.leavesMesh.geometry;Ze.computeBoundingBox(),Qe.computeBoundingBox();let mt=Qe.boundingBox.clone().union(Ze.boundingBox).max.y;Ze.scale(1/mt,1/mt,1/mt),Qe.scale(1/mt,1/mt,1/mt),Qe.computeBoundingBox();let Dt=Qe.boundingBox.getCenter(new F),qt=Qe.boundingBox.getSize(new F).multiplyScalar(.5),$t=Qe.attributes.position,wt=Qe.attributes.normal,Gt=new F;for(let fn=0;fn<$t.count;fn++)Gt.set(($t.getX(fn)-Dt.x)/qt.x,($t.getY(fn)-Dt.y)/qt.y+.35,($t.getZ(fn)-Dt.z)/qt.z).normalize(),wt.setXYZ(fn,Gt.x,Gt.y,Gt.z);Oe.branchesMesh.material.dispose(),Oe.leavesMesh.material.dispose(),z.has(Q)||z.set(Q,C(new kn({map:Q,alphaTest:.5,side:an,roughness:.8}),!0));let sn=new As(Ze,B,W[pe]),Wn=new As(Qe,z.get(Q),W[pe]);for(let fn of[sn,Wn])fn.castShadow=fn.receiveShadow=!0,j.add(fn);return[sn,Wn]});S.forEach(([Ge,ce],Q)=>{let pe=Z[Q],Oe=2.2+o()*2.2,Ye=Oe*(pe===1?1.7:2.3),Ze=Ye*(pe===1?1.15:.9),Qe=Xe[pe]++;fe.compose(new F(Ge,re(Ge,ce)-.2,ce),we.setFromAxisAngle(new F(0,1,0),o()*6.3),new F(Ze,Ye,Ze)),tt[pe][0].setMatrixAt(Qe,fe),tt[pe][1].setMatrixAt(Qe,fe);let mt=1+o()*.15;tt[pe][1].setColorAt(Qe,pe===1?qe.setRGB(.8*mt,.9*mt,.7*mt):qe.setRGB(mt*.95,mt,mt*.85))});for(let[Ge,ce]of S)cn.push([Ge,ce,.5])}let Eh=s?7:12,Fr=[],wh=[];{let u=new kn({color:15790057,roughness:.7,side:an}),p=new ii;p.moveTo(0,.13),p.lineTo(.3,.11),p.lineTo(.74,-.03),p.lineTo(.6,-.08),p.lineTo(.3,-.1),p.lineTo(0,-.1);let y=new Fa(p);y.rotateX(Math.PI/2);let _=y.clone();_.scale(-1,1,1);let S=new at(3815996),T=new at(1,1,1);for(let C of[y,_]){let B=C.attributes.position,z=new Float32Array(B.count*3);for(let W=0;W<B.count;W++){let Z=Math.abs(B.getX(W))>.58?S:T;z.set([Z.r,Z.g,Z.b],W*3)}C.setAttribute("color",new gt(z,3))}let I=u.clone();I.vertexColors=!0;let U=new Pn(.065,8,6);U.scale(1,.9,3.4);for(let[C,B]of[[U,u],[y,I],[_,I]]){let z=new As(C,B,Eh);z.frustumCulled=!1,j.add(z),Fr.push(z)}for(let C=0;C<Eh;C++)wh.push({c:[(o()-.5)*140,16+o()*34,(o()-.5)*140],r:25+o()*70,w:(o()<.5?-1:1)*(.09+o()*.08),a:o()*6.3,ph:o()*9})}let Ro=new Nt,Th=new Nt,Ah=new Ft,Rd=new Sn,Rh=new F,Cd=new F(1.4,1.4,1.4);function Pd(u){wh.forEach((p,y)=>{let _=p.a+u*p.w,S=Math.sign(p.w);Rh.set(p.c[0]+Math.cos(_)*p.r,p.c[1]+Math.sin(u*.3+p.ph)*3,p.c[2]+Math.sin(_)*p.r),Ah.setFromEuler(Rd.set(0,Math.atan2(-Math.sin(_)*S,Math.cos(_)*S),-S*.32,"YXZ")),Ro.compose(Rh,Ah,Cd),Fr[0].setMatrixAt(y,Ro);let T=Math.sin(u*7.5+p.ph)*.5*(Math.sin(u*.5+p.ph)>.25?1:.12)+.1;Fr[1].setMatrixAt(y,Th.makeRotationZ(T).premultiply(Ro)),Fr[2].setMatrixAt(y,Th.makeRotationZ(-T).premultiply(Ro))});for(let p of Fr)p.instanceMatrix.needsUpdate=!0}let Qn=new Ha(16769723,3.3);Qn.position.copy(Mi).multiplyScalar(120),j.add(Qn,Qn.target),Qn.castShadow=!0,Qn.shadow.mapSize.set(v.shadow,v.shadow),Object.assign(Qn.shadow.camera,{left:-38,right:38,top:38,bottom:-38,near:1,far:300}),Qn.shadow.bias=-5e-4,Qn.shadow.normalBias=.04,Qn.shadow.radius=3;let Ch=new Ba(12374783,4998195,.15);j.add(Ch);let ai=new as(16747068,60,0,2);ai.position.set($n,1,yt),j.add(ai),v.fireShadow&&(ai.castShadow=!0,ai.shadow.mapSize.set(512,512),ai.shadow.bias=-.004,ai.shadow.camera.near=.3,ai.shadow.camera.far=22,ai.shadow.radius=4);let Ph=new as(16754784,9,0,2);Ph.position.set(Jn+2.4,2.4,yt),j.add(Ph);let rl=new as(16751178,6,0,2);rl.position.set(zn[2],3.4,yt),j.add(rl);let ol=new as(16747068,22,0,2);ol.position.set(_i,.9,yi),j.add(ol);let al=new as(16749638,9,0,2);al.position.set(-2.4,1.1,-19.4),j.add(al);let Ih={time:{value:0}},Id=new En({uniforms:Ih,transparent:!0,depthWrite:!1,blending:dr,vertexShader:`#include <common>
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
      }`});function Ld(u,p){let y=new _o,_=new xn(1,1);_.translate(0,.5,0),y.setIndex(_.index),y.setAttribute("position",_.attributes.position),y.setAttribute("uv",_.attributes.uv),y.setAttribute("off",new ki(new Float32Array(u.flat()),4)),y.instanceCount=u.length;let S=new Ct(y,p);return S.frustumCulled=!1,S.renderOrder=3,j.add(S),S}let Or=[];for(let u=0;u<6;u++)Or.push([$n+(o()-.5)*.7,.02,yt+(o()-.5)*.5,.7+o()*.4]);for(let u=0;u<3;u++)Or.push([_i+(o()-.5)*.4,.02,yi+(o()-.5)*.4,.45+o()*.2]);for(let[u,p]of uh)Or.push([u,3.25,p,.3]);Or.push([-2.4,.66,-19.4,.32]),Ld(Or,Id);let Lh=new Ts({color:16734746});{let u=new Ct(new _r(.8,20).rotateX(-Math.PI/2),Lh);u.scale.set(1.2,1,1),u.position.set($n,.04,yt),j.add(u);let p=u.clone();p.scale.set(.55,1,.55),p.position.set(_i,.04,yi),j.add(p);let y=[];for(let S=0;S<6;S++)y.push(new Qt(.07,.09,1.2,6).rotateZ(Math.PI/2-.18).rotateY(S*1.05).translate($n,.14,yt));let _=new Ct(Er(y),new kn({color:2759184,emissive:4198916,roughness:1}));j.add(_)}let ll={time:{value:0},light:{value:1}},Ud=new En({uniforms:ll,transparent:!0,depthWrite:!1,vertexShader:`#include <common>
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
      }`});{let u=new xn(1,1),p=new _o;p.setIndex(u.index),p.setAttribute("position",u.attributes.position),p.setAttribute("uv",u.attributes.uv);let y=[],_=[];for(let T=0;T<26;T++)y.push($n,1.2,yt,T/26),_.push(7.6,.4,9);for(let T=0;T<18;T++)y.push($n+.5,jt.ridge+1.4,yt,T/18),_.push(14,6,14);for(let T=0;T<14;T++)y.push(_i+1.5,Ir.ridge+1.3,yi,T/14),_.push(12,5,12);for(let[T,I]of dh.slice(0,4))for(let U=0;U<6;U++)y.push(T,re(T,I)+4.6,I,U/6),_.push(10,4,10);p.setAttribute("off",new ki(new Float32Array(y),4)),p.setAttribute("rise",new ki(new Float32Array(_),3)),p.instanceCount=y.length/4;let S=new Ct(p,Ud);S.frustumCulled=!1,S.renderOrder=4,j.add(S)}let cl={time:{value:0},k:{value:1}};{let u=new En({uniforms:cl,transparent:!0,depthWrite:!1,blending:dr,side:an,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){vU=uv;vL=position.z;vN=normalMatrix*normal;vec4 mv=modelViewMatrix*vec4(position,1.);vV=mv.xyz;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time,k;varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){
#include <logdepthbuf_fragment>
float a=(1.-smoothstep(0.,1.,vL))*smoothstep(0.,.08,vL);float e=smoothstep(0.,.25,vU.x)*smoothstep(1.,.75,vU.x);a*=smoothstep(.12,.85,abs(dot(normalize(vN),normalize(-vV))))*smoothstep(.6,3.,length(vV));gl_FragColor=vec4(vec3(1.,.86,.62)*a*e*.05*k,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`}),p=[],y=Mi.clone().negate(),_=(S,T,I,U,C,B,z)=>{if(Mi.x*B+Mi.z*z<=.05)return;let W=Math.min(9,(T+C*.5)/Math.max(.15,-y.y))*1.15,Z=new It(U,C,1,1,1,1);Z.translate(0,0,.5);let fe=Z.attributes.position;for(let Xe=0;Xe<fe.count;Xe++){let tt=fe.getZ(Xe);fe.setXYZ(Xe,fe.getX(Xe),fe.getY(Xe),tt)}let we=new Ct(Z,u),qe=new Nt().lookAt(new F(0,0,0),y.clone().multiplyScalar(-1),new F(0,1,0));we.quaternion.setFromRotationMatrix(qe),we.scale.set(1,1,W),we.position.set(S,T,I),we.renderOrder=2,j.add(we),p.push(we)};for(let S of us)S.x<6&&S.z<-4&&S.y<6&&_(S.x-S.nx*.3,S.y,S.z-S.nz*.3,S.w*.9,S.h*.85,S.nx,S.nz);_(jt.x0+.45,4.9,yt,.7,1.2,-1,0),_(-4.4,1.9,Ti.z1-.45,.6,.9,0,1),_(-1.6,1.9,Ti.z1-.45,.6,.9,0,1),_(-4.4,1.9,Ti.z1-.45,.01,.01,0,1)}let Uh=[];for(let u=0;u<160;u++)Uh.push($n-7+o()*14,.3+o()*4.5,yt-4+o()*8);let hl=new Ra(new Xt().setAttribute("position",new gt(Uh,3)),new lo({color:16767392,size:.022,transparent:!0,opacity:.55,depthWrite:!1,blending:dr}));j.add(hl);let jn=e.stops.filter(u=>Rr[u.id]),ul=[],Dd=new kn({color:15909198,emissive:13144090,emissiveIntensity:1.4,roughness:.3,metalness:.4});jn.forEach((u,p)=>{let[[y,_],[S,T,I]]=Rr[u.id],U=S-y,C=I-_,B=Math.hypot(U,C),z=new Ct(new Na(.16),Dd),W=y+U/B*1.8,Z=_+C/B*1.8;z.position.set(W,re(W,Z)+2.05,Z),z.userData.i=p,z.userData.y=z.position.y,j.add(z),ul.push(z)});let Te={x:70,z:6,yaw:Math.PI/2,pitch:0,vx:0,vz:0},bn={yaw:Te.yaw,pitch:0},Nd=(u,p)=>u>jt.ix0-.1&&u<jt.ix0+Eo&&p>jt.iz0&&p<jt.iz1,fl=(u,p)=>1.62+(Nd(u,p)?.32:0)+re(u,p);function Fd(u,p){for(let S=0;S<2;S++){for(let[T,I,U,C,B]of si){let z=U-T,W=C-I,Z=z*z+W*W||1e-6,fe=Vn(((u-T)*z+(p-I)*W)/Z,0,1),we=T+z*fe,qe=I+W*fe,Xe=u-we,tt=p-qe,Ge=Math.hypot(Xe,tt),ce=.32+B;Ge<ce&&Ge>1e-6&&(u=we+Xe/Ge*ce,p=qe+tt/Ge*ce)}for(let[T,I,U]of cn){let C=u-T,B=p-I,z=Math.hypot(C,B),W=.32+U;z<W&&z>1e-6&&(u=T+C/z*W,p=I+B/z*W)}}let _=Math.hypot(u,p);return _>260&&(u*=260/_,p*=260/_),[u,p]}let Od=(u,p,y,_)=>si.some(([S,T,I,U,C])=>{let B=(y-u)*(U-T)-(_-p)*(I-S);if(Math.abs(B)<1e-9)return!1;let z=((S-u)*(U-T)-(T-p)*(I-S))/B,W=((S-u)*(_-p)-(T-p)*(y-u))/B;return z>0&&z<1&&W>=0&&W<=1&&C>.1}),vt=null,St=null,bi=!0;function Br(){if(vt){bi&&vt.state==="suspended"&&vt.resume();return}if(!bi)return;try{vt=new(window.AudioContext||window.webkitAudioContext)}catch{return}let u=vt.sampleRate,p=vt.createBuffer(1,u*4,u),y=p.getChannelData(0),_=0,S=0,T=0;for(let Z=0;Z<y.length;Z++){let fe=Math.random()*2-1;_=.99765*_+fe*.099,S=.963*S+fe*.2965,T=.57*T+fe*1.0527,y[Z]=(_+S+T+fe*.1848)*.2}let I=vt.createGain();I.gain.value=.9,I.connect(vt.destination);let U=(Z,fe,we="bandpass")=>{let qe=vt.createBufferSource();qe.buffer=p,qe.loop=!0,qe.playbackRate.value=.5+Math.random()*.1;let Xe=vt.createBiquadFilter();Xe.type=we,Xe.frequency.value=Z,Xe.Q.value=fe;let tt=vt.createGain();return tt.gain.value=0,qe.connect(Xe),Xe.connect(tt),tt.connect(I),qe.start(),{g:tt,f:Xe}},C=U(500,.6),B=U(260,.4,"lowpass"),z=U(180,.7,"lowpass"),W=[U(420,1.4),U(950,1.6)];St={wind:C,sea:B,rumble:z,master:I,talk:W,crackT:0,harpT:2,note:0,talkT:0,larkT:3,larkOn:0,gullT:4,bleatT:5,barkT:6}}function Bd(u){let p=.02+Math.random()*.05,y=vt.createBuffer(1,Math.ceil(vt.sampleRate*p),vt.sampleRate),_=y.getChannelData(0);for(let U=0;U<_.length;U++)_[U]=(Math.random()*2-1)*Math.pow(1-U/_.length,3);let S=vt.createBufferSource();S.buffer=y;let T=vt.createBiquadFilter();T.type="highpass",T.frequency.value=900+Math.random()*2500;let I=vt.createGain();I.gain.value=u*(.2+Math.random()*.5),S.connect(T),T.connect(I),I.connect(St.master),S.start()}function Co(u,p,y,_,S,T,I=2,U=0){let C=vt.currentTime,B=vt.createOscillator(),z=vt.createGain(),W=vt.createBiquadFilter();if(B.type=u,B.frequency.setValueAtTime(p,C),B.frequency.exponentialRampToValueAtTime(y,C+_*.7),U){let Z=vt.createOscillator(),fe=vt.createGain();Z.frequency.value=7+Math.random()*2,fe.gain.value=U,Z.connect(fe),fe.connect(B.frequency),Z.start(C),Z.stop(C+_+.05)}W.type="bandpass",W.frequency.value=T||p,W.Q.value=I,z.gain.setValueAtTime(0,C),z.gain.linearRampToValueAtTime(S,C+Math.min(.03,_*.2)),z.gain.exponentialRampToValueAtTime(5e-4,C+_),B.connect(W),W.connect(z),z.connect(St.master),B.start(C),B.stop(C+_+.05)}let Dh=[146.83,164.81,174.61,196,220,246.94,261.63,293.66,329.63,349.23,392],Nh=[7,5,4,5,7,7,8,7,5,4,2,4,5,4,2,0,2,4,5,7,5,4,2,4];function Fh(u,p){let y=vt.sampleRate,_=Math.round(y/u),S=Math.ceil(y*2.6),T=vt.createBuffer(1,S,y),I=T.getChannelData(0),U=new Float32Array(_);for(let Z=0;Z<_;Z++)U[Z]=Math.random()*2-1;let C=0;for(let Z=0;Z<S;Z++){let fe=(C+1)%_,we=(U[C]+U[fe])*.4985;I[Z]=U[C],U[C]=we,C=fe}let B=vt.createBufferSource();B.buffer=T;let z=vt.createGain();z.gain.value=p;let W=vt.createBiquadFilter();W.type="lowpass",W.frequency.value=2600,B.connect(W),W.connect(z),z.connect(St.master),B.start()}function zd(u){if(!vt||!St)return;let p=.07+Math.random()*.04,y=vt.createBuffer(1,Math.ceil(vt.sampleRate*p),vt.sampleRate),_=y.getChannelData(0);for(let U=0;U<_.length;U++)_[U]=(Math.random()*2-1)*Math.pow(1-U/_.length,u>.5?5:2.2);let S=vt.createBufferSource();S.buffer=y;let T=vt.createBiquadFilter();T.type=u>.5?"bandpass":"lowpass",T.frequency.value=u>.5?700+Math.random()*300:420+Math.random()*380,T.Q.value=u>.5?1.6:.7;let I=vt.createGain();I.gain.value=(u>.5?.2:.15)*(.75+Math.random()*.4),S.connect(T),T.connect(I),I.connect(St.master),S.start()}function Hd(u){if(!vt||!St)return;let p=vt.currentTime,y=Xi,_=Math.hypot(Te.x-$n,Te.z-yt),S=Math.hypot(Te.x-_i,Te.z-yi),T=Math.max(zr?Vn(1.4-_/9,0,1):0,Vn(1-S/7,0,1)*(xl?1:.3));if(St.wind.g.gain.setTargetAtTime((1-y*.8)*(.32+.18*Math.sin(p*.23)+.1*Math.sin(p*.71)),p,.4),St.wind.f.frequency.setTargetAtTime(380+160*Math.sin(p*.17),p,.5),St.sea.g.gain.setTargetAtTime((1-y*.7)*(.25+.15*Math.sin(p*.45)),p,.5),St.rumble.g.gain.setTargetAtTime(T*.7,p,.3),St.crackT-=u,St.crackT<0&&T>.02&&(Bd(T),St.crackT=Math.random()*.22),St.talkT-=u,St.talkT<0){St.talkT=.1+Math.random()*.16;let C=zr?.3:0;St.talk[0].g.gain.setTargetAtTime(C*(.25+Math.random()*.75),p,.05),St.talk[1].g.gain.setTargetAtTime(C*.45*Math.random(),p,.04)}let I=1-y;if(I>.3){if(St.larkT-=u,St.larkT<0&&(St.larkOn<=0&&(St.larkOn=1.5+Math.random()*3),St.larkOn-=u,Co("sine",2600+Math.random()*2600,2600+Math.random()*3200,.05+Math.random()*.06,.022*I,0,.7),St.larkT=St.larkOn>0?.05+Math.random()*.09:2.5+Math.random()*5),St.gullT-=u,St.gullT<0){let B=1+(Math.random()*3|0);for(let z=0;z<B;z++)setTimeout(()=>vt&&Co("sawtooth",760,1250,.32,.028*I,1500,3),z*380);St.gullT=7+Math.random()*12}let C=Math.hypot(Te.x+82,Te.z-58);if(St.bleatT-=u,St.bleatT<0){let B=Vn(1.3-C/90,0,1)*I;B>.02&&Co("sawtooth",290+Math.random()*60,250+Math.random()*40,.7,.05*B,1e3,2.5,18),St.bleatT=4+Math.random()*9}}let U=Math.hypot(Te.x-33,Te.z-20);if(St.barkT-=u,St.barkT<0){let C=Vn(1.2-U/60,0,1)*(1-y*.7);if(C>.03){let B=1+(Math.random()*3|0);for(let z=0;z<B;z++)setTimeout(()=>vt&&Co("square",420,240,.16,.045*C,700,1.5),z*260)}St.barkT=8+Math.random()*16}if(zr&&(St.harpT-=u,St.harpT<0)){let C=Nh[St.note++%Nh.length],B=Vn(1.2-Math.hypot(Te.x+17.3,Te.z+13.6)/12,.15,1)*.5;Fh(Dh[C],B),St.note%4===1&&Fh(Dh[Math.max(0,C-4)]/2,B*.55),St.harpT=(St.note%8===0?1.1:.52)*(1+(Math.random()-.5)*.08)}}let Ri=document.createElement("div");Ri.className="ll-ui";let li=u=>String(u).replace(/[&<>"]/g,p=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[p]);Ri.innerHTML='<div class="ll-panel" hidden><p class="ll-n"></p><h2 tabindex="-1"></h2><div class="ll-txt"></div><p class="ll-src"></p><div class="ll-btns"><button type="button" class="btn" data-k="prev">\u2190 '+li(n(e.ui.prev))+'</button><button type="button" class="btn solid" data-k="next">'+li(n(e.ui.next))+' \u2192</button><button type="button" class="ll-x" data-k="close" aria-label="'+li(n(e.ui.close))+'">\xD7</button></div></div><div class="ll-bar"><button type="button" class="btn solid" data-k="tour">'+li(n(e.ui.tour))+' \u2192</button><button type="button" class="btn" data-k="snd" aria-pressed="'+bi+'"></button><button type="button" class="btn" data-k="fs">'+li(n(e.ui.fs))+'</button><span class="ll-help">'+li(n(r?e.ui.helpTouch:e.ui.help))+'</span></div><canvas class="ll-plan" width="200" height="160" aria-hidden="true"></canvas><div class="ll-stick" aria-hidden="true"><i></i></div><div class="ll-fade"></div>',i.appendChild(Ri);let Si=Ri.querySelector(".ll-panel"),ps=Ri.querySelector(".ll-stick"),Oh=ps.querySelector("i"),Bh=Ri.querySelector(".ll-fade"),zh=Ri.querySelector('[data-k="snd"]'),Hh=()=>{zh.textContent=(bi?"\u266A ":"")+n(bi?e.ui.soundOff:e.ui.soundOn),zh.setAttribute("aria-pressed",bi)};Hh();let ci=-1,dl=-1,Vt=null;function kh(u){ci=u;let p=jn[u];Si.hidden=!1,Si.scrollTop=0,Si.querySelector(".ll-n").textContent=n(e.ui.stop).replace("{n}",u+1).replace("{of}",jn.length),Si.querySelector("h2").textContent=n(p.t),Si.querySelector(".ll-txt").innerHTML=n(p.p).map(_=>"<p>"+li(_)+"</p>").join("");let y=Si.querySelector(".ll-src");y.innerHTML=p.src&&p.src.length?li(n(e.ui.sources))+": "+p.src.map(_=>_.url?`<a href="${li(_.url)}" target="_blank" rel="noopener">${li(n(_.t))}</a>`:li(n(_.t))).join(" \xB7 "):"",Si.querySelector('[data-k="prev"]').disabled=u===0,Si.querySelector('[data-k="next"]').textContent=(u===jn.length-1?n(e.ui.again):n(e.ui.next))+" \u2192"}let Po=!1;function ms(u,p){Te.fov=0,u=(u+jn.length)%jn.length;let[[y,_],[S,T,I]]=Rr[jn[u].id],U=Math.atan2(-(S-y),-(I-_)),C=Math.atan2(T-fl(y,_),Math.hypot(S-y,I-_)),B=U-Te.yaw;for(;B>Math.PI;)B-=2*Math.PI;for(;B<-Math.PI;)B+=2*Math.PI;let z=p||a||Od(Te.x,Te.z,y,_)||Math.hypot(y-Te.x,_-Te.z)>90;Vt={t:0,dur:z?.9:Math.min(3.4,1+Math.hypot(y-Te.x,_-Te.z)/12),jump:z,from:{...Te},to:{x:y,z:_,yaw:Te.yaw+B,pitch:C}},p&&(Object.assign(Te,Vt.to),bn.yaw=Te.yaw,bn.pitch=Te.pitch,Vt=null,Po=!0),kh(u),dl=-1}Ri.addEventListener("click",u=>{let p=u.target.closest("button");if(!p)return;let y=p.dataset.k;y==="tour"||y==="next"?ms(ci+1):y==="prev"?ms(ci-1):y==="close"?(Si.hidden=!0,dl=ci,c.focus({preventScroll:!0})):y==="snd"?(bi=!bi,Hh(),bi?vt?vt.resume():Br():vt&&vt.suspend()):y==="fs"&&(document.fullscreenElement?document.exitFullscreen():i.requestFullscreen&&i.requestFullscreen().catch(()=>{}))});let pl=Ri.querySelector(".ll-plan"),At=pl.getContext("2d"),Vh=1.85,Hs=(u,p)=>[100+u*Vh,80+p*Vh*1];function kd(){At.clearRect(0,0,200,160),At.fillStyle="rgba(8,10,16,.62)",At.fillRect(0,0,200,160),At.strokeStyle="rgba(230,220,200,.75)",At.lineWidth=2.2,At.beginPath(),Pr.forEach(([y,_],S)=>{let[T,I]=Hs(y,_);S?At.lineTo(T,I):At.moveTo(T,I)}),At.closePath(),At.stroke(),At.fillStyle="rgba(230,220,200,.45)";for(let y of dt){if(y[2]-y[0]>40)continue;let[_,S]=Hs(y[0],y[1]),[T,I]=Hs(y[2],y[3]);At.fillRect(_,S,T-_,I-S)}jn.forEach((y,_)=>{let[[S,T]]=Rr[y.id];if(Math.abs(S)>50||Math.abs(T)>40)return;let[I,U]=Hs(S,T);At.fillStyle=_===ci?"#fff":"#f2c14e",At.beginPath(),At.arc(I,U,3.2,0,7),At.fill()});let[u,p]=Hs(Vn(Te.x,-52,52),Vn(Te.z,-42,42));At.save(),At.translate(u,p),At.rotate(-Te.yaw),At.fillStyle="#e8483f",At.beginPath(),At.moveTo(0,-7),At.lineTo(5,5),At.lineTo(0,2),At.lineTo(-5,5),At.closePath(),At.fill(),At.restore(),At.fillStyle="rgba(230,220,200,.85)",At.font="600 10px system-ui, sans-serif",At.fillText(t?"G":"N",188,14),At.beginPath(),At.moveTo(191,18),At.lineTo(191,30),At.strokeStyle="rgba(230,220,200,.85)",At.lineWidth=1.2,At.stroke()}pl.addEventListener("click",u=>{let p=pl.getBoundingClientRect(),y=(u.clientX-p.left)/p.width*200,_=(u.clientY-p.top)/p.height*160,S=-1,T=14;jn.forEach((I,U)=>{let[[C,B]]=Rr[I.id],[z,W]=Hs(C,B),Z=Math.hypot(z-y,W-_);Z<T&&(T=Z,S=U)}),S>=0&&ms(S)});let Un={};c.addEventListener("keydown",u=>{let p=u.key.toLowerCase();["w","a","s","d","arrowup","arrowdown","arrowleft","arrowright","q","e","shift"].includes(p)&&(Un[p]=1,u.preventDefault(),Vt=null),p==="n"&&ms(ci+1),Br()}),c.addEventListener("keyup",u=>{Un[u.key.toLowerCase()]=0}),c.addEventListener("blur",()=>{for(let u in Un)Un[u]=0});let hi=null,Gh=new ka,Wh=new Me;c.addEventListener("pointerdown",u=>{hi={id:u.pointerId,x:u.clientX,y:u.clientY,moved:0},c.setPointerCapture(u.pointerId),c.focus({preventScroll:!0}),Br()}),c.addEventListener("pointermove",u=>{if(!hi||hi.id!==u.pointerId)return;let p=u.clientX-hi.x,y=u.clientY-hi.y;hi.x=u.clientX,hi.y=u.clientY,hi.moved+=Math.abs(p)+Math.abs(y);let _=u.pointerType==="touch"?.0062:.0045;Vt&&(bn.yaw=Te.yaw,bn.pitch=Te.pitch,Vt=null),bn.yaw+=p*_,bn.pitch=Vn(bn.pitch+y*_,-1.25,1.25)}),c.addEventListener("pointerup",u=>{if(hi&&hi.moved<6){let p=c.getBoundingClientRect();Wh.set((u.clientX-p.left)/p.width*2-1,-(u.clientY-p.top)/p.height*2+1),Gh.setFromCamera(Wh,he);let y=Gh.intersectObjects(ul)[0];y&&ms(y.object.userData.i)}hi=null});let ks={x:0,y:0},Io=null,Xh=u=>{let p=ps.getBoundingClientRect(),y=p.left+p.width/2,_=p.top+p.height/2,S=(u.clientX-y)/(p.width/2),T=(u.clientY-_)/(p.height/2),I=Math.hypot(S,T);I>1&&(S/=I,T/=I),ks.x=S,ks.y=T,Oh.style.transform=`translate(${S*34}px,${T*34}px)`};ps.addEventListener("pointerdown",u=>{Io=u.pointerId,ps.setPointerCapture(Io),Xh(u),Vt&&(bn.yaw=Te.yaw,bn.pitch=Te.pitch,Vt=null),u.preventDefault(),Br()}),ps.addEventListener("pointermove",u=>{u.pointerId===Io&&Xh(u)});let qh=()=>{Io=null,ks.x=ks.y=0,Oh.style.transform=""};ps.addEventListener("pointerup",qh),ps.addEventListener("pointercancel",qh);let Yh={value:0};{let u=`uniform float ctime;
float csH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float csN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(csH(i),csH(i+vec2(1.,0.)),f.x),mix(csH(i+vec2(0.,1.)),csH(i+vec2(1.,1.)),f.x),f.y);}
float cloudShade(vec3 v){vec3 w=(vec4(v-viewMatrix[3].xyz,0.)*viewMatrix).xyz;vec2 p=(w.xz+ctime*vec2(-6.5,4.5))/520.+vec2(3.7,1.3);
float n=csN(p)*.55+csN(p*2.07+3.1)*.3+csN(p*4.3+7.7)*.15;return smoothstep(.55,.7,n);}
`,p=_t.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );",`getDirectionalLightInfo( directionalLight, directLight );
		directLight.color *= csh;`),y=new Set;j.traverse(_=>{for(let S of[].concat(_.material||[])){if(!S.isMeshStandardMaterial||y.has(S))continue;y.add(S);let T=S.onBeforeCompile,I=T&&T!==mi.prototype.onBeforeCompile?T.toString():"";S.onBeforeCompile=(U,C)=>{I&&T.call(S,U,C),U.uniforms.ctime=Yh,U.fragmentShader=u+U.fragmentShader.replace("#include <lights_fragment_begin>",`float cmask = cloudShade(-vViewPosition), csh = 1. - .72 * cmask;
`+p).replace("#include <aomap_fragment>",`reflectedLight.indirectDiffuse *= 1. - .3 * cmask; reflectedLight.indirectSpecular *= 1. - .3 * cmask;
#include <aomap_fragment>`)},S.customProgramCacheKey=()=>I+"|cs",S.needsUpdate=!0}})}function Lo(){let u=i.clientWidth,p=i.clientHeight;h.setSize(u,p,!1),he.aspect=u/p,he.updateProjectionMatrix()}Lo(),new ResizeObserver(Lo).observe(i);let ml=!0;new IntersectionObserver(u=>{ml=u[0].isIntersecting,ml&&(gl=performance.now())}).observe(i);let gl=performance.now(),nn=0,Xi=0,zr=!1,xl=!1,Uo=0,Do=0,vl=0,Zh=0,_l=new F,yl=new F;function $h(u){if(requestAnimationFrame($h),!ml||document.hidden)return;let p=Math.min(.5,(u-gl)/1e3),y=Math.min(.05,p);gl=u,nn+=y,Sh.value=nn,p>.034?(Uo+=p,Do=0):p<.019&&(Do+=p,Uo=0),Uo>1.2&&d>.6&&(d=Math.max(.6,d-.15),h.setPixelRatio(d),Lo(),Uo=0),Do>4&&d<f&&(d=Math.min(f,d+.1),h.setPixelRatio(d),Lo(),Do=0);let _=0;if(Vt){Vt.t+=p/Vt.dur;let z=Vt.t>=1?1:(1-Math.cos(Math.PI*Vt.t))/2;Vt.jump?(Bh.style.opacity=String(Math.sin(Math.min(1,Vt.t)*Math.PI)),Vt.t>=.5&&!Vt.done&&(Object.assign(Te,Vt.to),Vt.done=!0,he.position.y=fl(Te.x,Te.z))):["x","z","yaw","pitch"].forEach(W=>{Te[W]=Vt.from[W]+(Vt.to[W]-Vt.from[W])*z}),Vt.t>=1&&(Object.assign(Te,Vt.to),Vt=null,Bh.style.opacity="0"),bn.yaw=Te.yaw,bn.pitch=Te.pitch,Te.vx=Te.vz=0}else{let z=1-Math.exp(-y*16);Te.yaw+=(bn.yaw-Te.yaw)*z,Te.pitch+=(bn.pitch-Te.pitch)*z,(Un.arrowleft||Un.q)&&(bn.yaw+=1.8*y),(Un.arrowright||Un.e)&&(bn.yaw-=1.8*y);let W=Un.shift?2.1:1,Z=(Un.w||Un.arrowup?1:0)-(Un.s||Un.arrowdown?1:0)-ks.y,fe=(Un.d?1:0)-(Un.a?1:0)+ks.x,we=Math.max(1,Math.hypot(Z,fe));Z/=we,fe/=we;let qe=(-Math.sin(Te.yaw)*Z+Math.cos(Te.yaw)*fe)*3.3*W,Xe=(-Math.cos(Te.yaw)*Z-Math.sin(Te.yaw)*fe)*3.3*W,tt=1-Math.exp(-y*9);Te.vx+=(qe-Te.vx)*tt,Te.vz+=(Xe-Te.vz)*tt;let Ge=Math.hypot(Te.vx,Te.vz);Ge>.02&&([Te.x,Te.z]=Fd(Te.x+Te.vx*y,Te.z+Te.vz*y),_=Math.min(1,Ge/3.3)),jn.forEach((ce,Q)=>{let[[pe,Oe]]=Rr[ce.id];Q!==ci&&Q!==dl&&Math.hypot(Te.x-pe,Te.z-Oe)<1.8&&kh(Q)})}vl+=y*9*_;let S=Te.hy!=null?Te.hy:fl(Te.x,Te.z)+(a?0:Math.sin(vl)*.025*_);he.position.set(Te.x,he.position.y?he.position.y+(S-he.position.y)*Math.min(1,y*10):S,Te.z),he.rotation.set(Te.pitch,Te.yaw,0);let T=Te.fov||(s?68:60)-(ci>=0&&(jn[ci].id==="wall"||jn[ci].id==="sands")&&!Vt?s?38:42:0);Po&&(he.fov=T,he.updateProjectionMatrix(),Po=!1),Math.abs(he.fov-T)>.05&&(he.fov+=(T-he.fov)*Math.min(1,y*2.5),he.updateProjectionMatrix());let I=Yt(Te.x,Te.z,-.3);zr=xl=!1,I&&(zr=Te.x>jt.x0&&Te.x<jt.x1&&Te.z>jt.z0&&Te.z<jt.z1,xl=Te.x>Ir.x0&&Te.x<Ir.x1&&Te.z>Ir.z0&&Te.z<Ir.z1),Xi+=((I?1:0)-Xi)*Math.min(1,y*2.2),h.toneMappingExposure=.62+Xi*.38;let U=1-Xi*.82;for(let z of bt)z.envMapIntensity=U;Ch.intensity=.15*U,ll.light.value=.35+(1-Xi)*.65,cl.k.value=.25+Xi*.45,_l.set(Te.x,0,Te.z);let C=76/v.shadow;yl.set(Math.round(_l.x/C)*C,0,Math.round(_l.z/C)*C),Qn.target.position.copy(yl),Qn.position.copy(yl).addScaledVector(Mi,120),Qn.target.updateMatrixWorld();let B=1+Math.sin(nn*11)*.07+Math.sin(nn*23.7)*.05+(Math.random()-.5)*.09;ai.intensity=60*B,ol.intensity=22*B,rl.intensity=6*(1+Math.sin(nn*13)*.08),al.intensity=9*(1+Math.sin(nn*9.3)*.07),ai.position.x=$n+Math.sin(nn*7)*.05,ai.position.z=yt+Math.cos(nn*9)*.05,Lh.color.setRGB(1,.3+Math.sin(nn*3)*.04,.08),Ih.time.value=nn,ll.time.value=nn,_h.time.value=nn,yh.time.value=nn,bh.time.value=nn,cl.time.value=nn,Yh.value=nn,Pd(nn),Ed(y);{let z=Math.floor(vl/Math.PI);z!==Zh&&(Zh=z,_>.25&&zd(Xi))}hl.rotation.y=Math.sin(nn*.05)*.02,hl.position.y=Math.sin(nn*.3)*.05,ul.forEach((z,W)=>{z.rotation.y=nn*1.4+W,z.position.y=z.userData.y+Math.sin(nn*2+W)*.06,z.visible=W!==ci||!!Vt}),Hd(y),(nn*10|0)%2===0&&kd(),h.render(j,he)}i.classList.add("ready"),he.position.y=0,c.focus({preventScroll:!0}),bi&&Br();let Jh={dem:se,ground:re,goStop:(u,p)=>ms(u,p),renderer:h,me:Te,view:(u,p,y,_,S,T,I)=>{Si.hidden=!0,Te.fov=I||0,Po=!0,Vt=null,Te.x=u,Te.z=y,Te.hy=p,he.position.y=p,Te.yaw=bn.yaw=Math.atan2(-(_-u),-(T-y)),Te.pitch=bn.pitch=Math.atan2(S-p,Math.hypot(_-u,T-y))}};return requestAnimationFrame($h),setTimeout(()=>ms(0),300),window.LLYS3D=Jh,Jh}export{oy as start};
/*! Bundled license information:

three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2023 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
