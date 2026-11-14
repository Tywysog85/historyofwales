var ad=0,Uh=1,cd=2;var pf=1,Ll=2,Ii=3,es=0,wn=1,ln=2;var Ki=0,or=1,lr=2,Dh=3,Nh=4,ld=5,ys=100,hd=101,ud=102,Fh=103,Oh=104,fd=200,dd=201,pd=202,md=203,Hc=204,Gc=205,gd=206,_d=207,xd=208,vd=209,yd=210,Md=211,Sd=212,bd=213,Ed=214,wd=0,Td=1,Ad=2,na=3,Rd=4,Cd=5,Pd=6,Id=7,mf=0,Ld=1,Ud=2,ji=0,Dd=1,Nd=2,Fd=3,Ul=4,Od=5,Bd=6;var gf=300,hr=301,ur=302,Vc=303,Wc=304,Da=306,ws=1e3,Un=1001,Xc=1002,Ln=1003,Bh=1004;var ac=1005;var Qn=1006,zd=1007;var Wr=1008;var Qi=1009,kd=1010,Hd=1011,Dl=1012,_f=1013,$i=1014,Ji=1015,Xr=1016,xf=1017,vf=1018,Ss=1020,Gd=1021,fi=1023,Vd=1024,Wd=1025,bs=1026,fr=1027,Xd=1028,yf=1029,Yd=1030,Mf=1031,Sf=1033,cc=33776,lc=33777,hc=33778,uc=33779,zh=35840,kh=35841,Hh=35842,Gh=35843,bf=36196,Vh=37492,Wh=37496,Xh=37808,Yh=37809,qh=37810,Zh=37811,$h=37812,Jh=37813,Kh=37814,jh=37815,Qh=37816,tu=37817,eu=37818,nu=37819,iu=37820,su=37821,fc=36492,ru=36494,ou=36495,qd=36283,au=36284,cu=36285,lu=36286;var ia=2300,sa=2301,dc=2302,hu=2400,uu=2401,fu=2402;var Ef=3e3,Es=3001,Zd=3200,$d=3201,wf=0,Nl=1,ti="",nn="srgb",Ni="srgb-linear",Fl="display-p3",Na="display-p3-linear",ra="linear",Ye="srgb",oa="rec709",aa="p3";var Bs=7680;var du=519,Jd=512,Kd=513,jd=514,Tf=515,Qd=516,tp=517,ep=518,np=519,pu=35044;var mu="300 es",Yc=1035,Ui=2e3,ca=2001,ns=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){if(this._listeners===void 0)return!1;let n=this._listeners;return n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){if(this._listeners===void 0)return;let s=this._listeners[t];if(s!==void 0){let r=s.indexOf(e);r!==-1&&s.splice(r,1)}}dispatchEvent(t){if(this._listeners===void 0)return;let n=this._listeners[t.type];if(n!==void 0){t.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,t);t.target=null}}},Sn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],gu=1234567,Br=Math.PI/180,Yr=180/Math.PI;function Us(){let i=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Sn[i&255]+Sn[i>>8&255]+Sn[i>>16&255]+Sn[i>>24&255]+"-"+Sn[t&255]+Sn[t>>8&255]+"-"+Sn[t>>16&15|64]+Sn[t>>24&255]+"-"+Sn[e&63|128]+Sn[e>>8&255]+"-"+Sn[e>>16&255]+Sn[e>>24&255]+Sn[n&255]+Sn[n>>8&255]+Sn[n>>16&255]+Sn[n>>24&255]).toLowerCase()}function mn(i,t,e){return Math.max(t,Math.min(e,i))}function Ol(i,t){return(i%t+t)%t}function ip(i,t,e,n,s){return n+(i-t)*(s-n)/(e-t)}function sp(i,t,e){return i!==t?(e-i)/(t-i):0}function zr(i,t,e){return(1-e)*i+e*t}function rp(i,t,e,n){return zr(i,t,1-Math.exp(-e*n))}function op(i,t=1){return t-Math.abs(Ol(i,t*2)-t)}function ap(i,t,e){return i<=t?0:i>=e?1:(i=(i-t)/(e-t),i*i*(3-2*i))}function cp(i,t,e){return i<=t?0:i>=e?1:(i=(i-t)/(e-t),i*i*i*(i*(i*6-15)+10))}function lp(i,t){return i+Math.floor(Math.random()*(t-i+1))}function hp(i,t){return i+Math.random()*(t-i)}function up(i){return i*(.5-Math.random())}function fp(i){i!==void 0&&(gu=i);let t=gu+=1831565813;return t=Math.imul(t^t>>>15,t|1),t^=t+Math.imul(t^t>>>7,t|61),((t^t>>>14)>>>0)/4294967296}function dp(i){return i*Br}function pp(i){return i*Yr}function qc(i){return(i&i-1)===0&&i!==0}function mp(i){return Math.pow(2,Math.ceil(Math.log(i)/Math.LN2))}function la(i){return Math.pow(2,Math.floor(Math.log(i)/Math.LN2))}function gp(i,t,e,n,s){let r=Math.cos,a=Math.sin,o=r(e/2),c=a(e/2),l=r((t+n)/2),h=a((t+n)/2),f=r((t-n)/2),d=a((t-n)/2),m=r((n-t)/2),x=a((n-t)/2);switch(s){case"XYX":i.set(o*h,c*f,c*d,o*l);break;case"YZY":i.set(c*d,o*h,c*f,o*l);break;case"ZXZ":i.set(c*f,c*d,o*h,o*l);break;case"XZX":i.set(o*h,c*x,c*m,o*l);break;case"YXY":i.set(c*m,o*h,c*x,o*l);break;case"ZYZ":i.set(c*x,c*m,o*h,o*l);break;default:console.warn("THREE.MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+s)}}function er(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return i/4294967295;case Uint16Array:return i/65535;case Uint8Array:return i/255;case Int32Array:return Math.max(i/2147483647,-1);case Int16Array:return Math.max(i/32767,-1);case Int8Array:return Math.max(i/127,-1);default:throw new Error("Invalid component type.")}}function Pn(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return Math.round(i*4294967295);case Uint16Array:return Math.round(i*65535);case Uint8Array:return Math.round(i*255);case Int32Array:return Math.round(i*2147483647);case Int16Array:return Math.round(i*32767);case Int8Array:return Math.round(i*127);default:throw new Error("Invalid component type.")}}var ki={DEG2RAD:Br,RAD2DEG:Yr,generateUUID:Us,clamp:mn,euclideanModulo:Ol,mapLinear:ip,inverseLerp:sp,lerp:zr,damp:rp,pingpong:op,smoothstep:ap,smootherstep:cp,randInt:lp,randFloat:hp,randFloatSpread:up,seededRandom:fp,degToRad:dp,radToDeg:pp,isPowerOfTwo:qc,ceilPowerOfTwo:mp,floorPowerOfTwo:la,setQuaternionFromProperEuler:gp,normalize:Pn,denormalize:er},Mt=class i{constructor(t=0,e=0){i.prototype.isVector2=!0,this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,s=t.elements;return this.x=s[0]*e+s[3]*n+s[6],this.y=s[1]*e+s[4]*n+s[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(mn(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),s=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*n-a*s+t.x,this.y=r*s+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Te=class i{constructor(t,e,n,s,r,a,o,c,l){i.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l)}set(t,e,n,s,r,a,o,c,l){let h=this.elements;return h[0]=t,h[1]=s,h[2]=o,h[3]=e,h[4]=r,h[5]=c,h[6]=n,h[7]=a,h[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],h=n[4],f=n[7],d=n[2],m=n[5],x=n[8],S=s[0],_=s[3],g=s[6],A=s[1],M=s[4],N=s[7],W=s[2],F=s[5],z=s[8];return r[0]=a*S+o*A+c*W,r[3]=a*_+o*M+c*F,r[6]=a*g+o*N+c*z,r[1]=l*S+h*A+f*W,r[4]=l*_+h*M+f*F,r[7]=l*g+h*N+f*z,r[2]=d*S+m*A+x*W,r[5]=d*_+m*M+x*F,r[8]=d*g+m*N+x*z,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8];return e*a*h-e*o*l-n*r*h+n*o*c+s*r*l-s*a*c}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],f=h*a-o*l,d=o*c-h*r,m=l*r-a*c,x=e*f+n*d+s*m;if(x===0)return this.set(0,0,0,0,0,0,0,0,0);let S=1/x;return t[0]=f*S,t[1]=(s*l-h*n)*S,t[2]=(o*n-s*a)*S,t[3]=d*S,t[4]=(h*e-s*c)*S,t[5]=(s*r-o*e)*S,t[6]=m*S,t[7]=(n*c-l*e)*S,t[8]=(a*e-n*r)*S,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,s,r,a,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*a+l*o)+a+t,-s*l,s*c,-s*(-l*a+c*o)+o+e,0,0,1),this}scale(t,e){return this.premultiply(pc.makeScale(t,e)),this}rotate(t){return this.premultiply(pc.makeRotation(-t)),this}translate(t,e){return this.premultiply(pc.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<9;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},pc=new Te;function Af(i){for(let t=i.length-1;t>=0;--t)if(i[t]>=65535)return!0;return!1}function qr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function _p(){let i=qr("canvas");return i.style.display="block",i}var _u={};function kr(i){i in _u||(_u[i]=!0,console.warn(i))}var xu=new Te().set(.8224621,.177538,0,.0331941,.9668058,0,.0170827,.0723974,.9105199),vu=new Te().set(1.2249401,-.2249404,0,-.0420569,1.0420571,0,-.0196376,-.0786361,1.0982735),Ao={[Ni]:{transfer:ra,primaries:oa,toReference:i=>i,fromReference:i=>i},[nn]:{transfer:Ye,primaries:oa,toReference:i=>i.convertSRGBToLinear(),fromReference:i=>i.convertLinearToSRGB()},[Na]:{transfer:ra,primaries:aa,toReference:i=>i.applyMatrix3(vu),fromReference:i=>i.applyMatrix3(xu)},[Fl]:{transfer:Ye,primaries:aa,toReference:i=>i.convertSRGBToLinear().applyMatrix3(vu),fromReference:i=>i.applyMatrix3(xu).convertLinearToSRGB()}},xp=new Set([Ni,Na]),ke={enabled:!0,_workingColorSpace:Ni,get workingColorSpace(){return this._workingColorSpace},set workingColorSpace(i){if(!xp.has(i))throw new Error(`Unsupported working color space, "${i}".`);this._workingColorSpace=i},convert:function(i,t,e){if(this.enabled===!1||t===e||!t||!e)return i;let n=Ao[t].toReference,s=Ao[e].fromReference;return s(n(i))},fromWorkingColorSpace:function(i,t){return this.convert(i,this._workingColorSpace,t)},toWorkingColorSpace:function(i,t){return this.convert(i,t,this._workingColorSpace)},getPrimaries:function(i){return Ao[i].primaries},getTransfer:function(i){return i===ti?ra:Ao[i].transfer}};function ar(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function mc(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var zs,ha=class{static getDataURL(t){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let e;if(t instanceof HTMLCanvasElement)e=t;else{zs===void 0&&(zs=qr("canvas")),zs.width=t.width,zs.height=t.height;let n=zs.getContext("2d");t instanceof ImageData?n.putImageData(t,0,0):n.drawImage(t,0,0,t.width,t.height),e=zs}return e.width>2048||e.height>2048?(console.warn("THREE.ImageUtils.getDataURL: Image converted to jpg for performance reasons",t),e.toDataURL("image/jpeg",.6)):e.toDataURL("image/png")}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=qr("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let s=n.getImageData(0,0,t.width,t.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ar(r[a]/255)*255;return n.putImageData(s,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(ar(e[n]/255)*255):e[n]=ar(e[n]);return{data:e,width:t.width,height:t.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},vp=0,ua=class{constructor(t=null){this.isSource=!0,Object.defineProperty(this,"id",{value:vp++}),this.uuid=Us(),this.data=t,this.version=0}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(gc(s[a].image)):r.push(gc(s[a]))}else r=gc(s);n.url=r}return e||(t.images[this.uuid]=n),n}};function gc(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?ha.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var yp=0,Hn=class i extends ns{constructor(t=i.DEFAULT_IMAGE,e=i.DEFAULT_MAPPING,n=Un,s=Un,r=Qn,a=Wr,o=fi,c=Qi,l=i.DEFAULT_ANISOTROPY,h=ti){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:yp++}),this.uuid=Us(),this.name="",this.source=new ua(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new Mt(0,0),this.repeat=new Mt(1,1),this.center=new Mt(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Te,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,typeof h=="string"?this.colorSpace=h:(kr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=h===Es?nn:ti),this.userData={},this.version=0,this.onUpdate=null,this.isRenderTargetTexture=!1,this.needsPMREMUpdate=!1}get image(){return this.source.data}set image(t=null){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.6,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==gf)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case ws:t.x=t.x-Math.floor(t.x);break;case Un:t.x=t.x<0?0:1;break;case Xc:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case ws:t.y=t.y-Math.floor(t.y);break;case Un:t.y=t.y<0?0:1;break;case Xc:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}get encoding(){return kr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace===nn?Es:Ef}set encoding(t){kr("THREE.Texture: Property .encoding has been replaced by .colorSpace."),this.colorSpace=t===Es?nn:ti}};Hn.DEFAULT_IMAGE=null;Hn.DEFAULT_MAPPING=gf;Hn.DEFAULT_ANISOTROPY=1;var Ke=class i{constructor(t=0,e=0,n=0,s=1){i.prototype.isVector4=!0,this.x=t,this.y=e,this.z=n,this.w=s}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,s){return this.x=t,this.y=e,this.z=n,this.w=s,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*e+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*e+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*e+a[7]*n+a[11]*s+a[15]*r,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){this.w=2*Math.acos(t.w);let e=Math.sqrt(1-t.w*t.w);return e<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/e,this.y=t.y/e,this.z=t.z/e),this}setAxisAngleFromRotationMatrix(t){let e,n,s,r,c=t.elements,l=c[0],h=c[4],f=c[8],d=c[1],m=c[5],x=c[9],S=c[2],_=c[6],g=c[10];if(Math.abs(h-d)<.01&&Math.abs(f-S)<.01&&Math.abs(x-_)<.01){if(Math.abs(h+d)<.1&&Math.abs(f+S)<.1&&Math.abs(x+_)<.1&&Math.abs(l+m+g-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let M=(l+1)/2,N=(m+1)/2,W=(g+1)/2,F=(h+d)/4,z=(f+S)/4,K=(x+_)/4;return M>N&&M>W?M<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(M),s=F/n,r=z/n):N>W?N<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(N),n=F/s,r=K/s):W<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(W),n=z/r,s=K/r),this.set(n,s,r,e),this}let A=Math.sqrt((_-x)*(_-x)+(f-S)*(f-S)+(d-h)*(d-h));return Math.abs(A)<.001&&(A=1),this.x=(_-x)/A,this.y=(f-S)/A,this.z=(d-h)/A,this.w=Math.acos((l+m+g-1)/2),this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this.w=Math.max(t.w,Math.min(e.w,this.w)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this.w=Math.max(t,Math.min(e,this.w)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Zc=class extends ns{constructor(t=1,e=1,n={}){super(),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=1,this.scissor=new Ke(0,0,t,e),this.scissorTest=!1,this.viewport=new Ke(0,0,t,e);let s={width:t,height:e,depth:1};n.encoding!==void 0&&(kr("THREE.WebGLRenderTarget: option.encoding has been replaced by option.colorSpace."),n.colorSpace=n.encoding===Es?nn:ti),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Qn,depthBuffer:!0,stencilBuffer:!1,depthTexture:null,samples:0},n),this.texture=new Hn(s,n.mapping,n.wrapS,n.wrapT,n.magFilter,n.minFilter,n.format,n.type,n.anisotropy,n.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.flipY=!1,this.texture.generateMipmaps=n.generateMipmaps,this.texture.internalFormat=n.internalFormat,this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.depthTexture=n.depthTexture,this.samples=n.samples}setSize(t,e,n=1){(this.width!==t||this.height!==e||this.depth!==n)&&(this.width=t,this.height=e,this.depth=n,this.texture.image.width=t,this.texture.image.height=e,this.texture.image.depth=n,this.dispose()),this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.texture=t.texture.clone(),this.texture.isRenderTargetTexture=!0;let e=Object.assign({},t.texture.image);return this.texture.source=new ua(e),this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,t.depthTexture!==null&&(this.depthTexture=t.depthTexture.clone()),this.samples=t.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},Fi=class extends Zc{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},fa=class extends Hn{constructor(t=null,e=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ln,this.minFilter=Ln,this.wrapR=Un,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var $c=class extends Hn{constructor(t=null,e=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ln,this.minFilter=Ln,this.wrapR=Un,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Gn=class{constructor(t=0,e=0,n=0,s=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=s}static slerpFlat(t,e,n,s,r,a,o){let c=n[s+0],l=n[s+1],h=n[s+2],f=n[s+3],d=r[a+0],m=r[a+1],x=r[a+2],S=r[a+3];if(o===0){t[e+0]=c,t[e+1]=l,t[e+2]=h,t[e+3]=f;return}if(o===1){t[e+0]=d,t[e+1]=m,t[e+2]=x,t[e+3]=S;return}if(f!==S||c!==d||l!==m||h!==x){let _=1-o,g=c*d+l*m+h*x+f*S,A=g>=0?1:-1,M=1-g*g;if(M>Number.EPSILON){let W=Math.sqrt(M),F=Math.atan2(W,g*A);_=Math.sin(_*F)/W,o=Math.sin(o*F)/W}let N=o*A;if(c=c*_+d*N,l=l*_+m*N,h=h*_+x*N,f=f*_+S*N,_===1-o){let W=1/Math.sqrt(c*c+l*l+h*h+f*f);c*=W,l*=W,h*=W,f*=W}}t[e]=c,t[e+1]=l,t[e+2]=h,t[e+3]=f}static multiplyQuaternionsFlat(t,e,n,s,r,a){let o=n[s],c=n[s+1],l=n[s+2],h=n[s+3],f=r[a],d=r[a+1],m=r[a+2],x=r[a+3];return t[e]=o*x+h*f+c*m-l*d,t[e+1]=c*x+h*d+l*f-o*m,t[e+2]=l*x+h*m+o*d-c*f,t[e+3]=h*x-o*f-c*d-l*m,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,s){return this._x=t,this._y=e,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,s=t._y,r=t._z,a=t._order,o=Math.cos,c=Math.sin,l=o(n/2),h=o(s/2),f=o(r/2),d=c(n/2),m=c(s/2),x=c(r/2);switch(a){case"XYZ":this._x=d*h*f+l*m*x,this._y=l*m*f-d*h*x,this._z=l*h*x+d*m*f,this._w=l*h*f-d*m*x;break;case"YXZ":this._x=d*h*f+l*m*x,this._y=l*m*f-d*h*x,this._z=l*h*x-d*m*f,this._w=l*h*f+d*m*x;break;case"ZXY":this._x=d*h*f-l*m*x,this._y=l*m*f+d*h*x,this._z=l*h*x+d*m*f,this._w=l*h*f-d*m*x;break;case"ZYX":this._x=d*h*f-l*m*x,this._y=l*m*f+d*h*x,this._z=l*h*x-d*m*f,this._w=l*h*f+d*m*x;break;case"YZX":this._x=d*h*f+l*m*x,this._y=l*m*f+d*h*x,this._z=l*h*x-d*m*f,this._w=l*h*f-d*m*x;break;case"XZY":this._x=d*h*f-l*m*x,this._y=l*m*f-d*h*x,this._z=l*h*x+d*m*f,this._w=l*h*f+d*m*x;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,s=Math.sin(n);return this._x=t.x*s,this._y=t.y*s,this._z=t.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],s=e[4],r=e[8],a=e[1],o=e[5],c=e[9],l=e[2],h=e[6],f=e[10],d=n+o+f;if(d>0){let m=.5/Math.sqrt(d+1);this._w=.25/m,this._x=(h-c)*m,this._y=(r-l)*m,this._z=(a-s)*m}else if(n>o&&n>f){let m=2*Math.sqrt(1+n-o-f);this._w=(h-c)/m,this._x=.25*m,this._y=(s+a)/m,this._z=(r+l)/m}else if(o>f){let m=2*Math.sqrt(1+o-n-f);this._w=(r-l)/m,this._x=(s+a)/m,this._y=.25*m,this._z=(c+h)/m}else{let m=2*Math.sqrt(1+f-n-o);this._w=(a-s)/m,this._x=(r+l)/m,this._y=(c+h)/m,this._z=.25*m}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<Number.EPSILON?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(mn(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let s=Math.min(1,e/n);return this.slerp(t,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=e._x,c=e._y,l=e._z,h=e._w;return this._x=n*h+a*o+s*l-r*c,this._y=s*h+a*c+r*o-n*l,this._z=r*h+a*l+n*c-s*o,this._w=a*h-n*o-s*c-r*l,this._onChangeCallback(),this}slerp(t,e){if(e===0)return this;if(e===1)return this.copy(t);let n=this._x,s=this._y,r=this._z,a=this._w,o=a*t._w+n*t._x+s*t._y+r*t._z;if(o<0?(this._w=-t._w,this._x=-t._x,this._y=-t._y,this._z=-t._z,o=-o):this.copy(t),o>=1)return this._w=a,this._x=n,this._y=s,this._z=r,this;let c=1-o*o;if(c<=Number.EPSILON){let m=1-e;return this._w=m*a+e*this._w,this._x=m*n+e*this._x,this._y=m*s+e*this._y,this._z=m*r+e*this._z,this.normalize(),this}let l=Math.sqrt(c),h=Math.atan2(l,o),f=Math.sin((1-e)*h)/l,d=Math.sin(e*h)/l;return this._w=a*f+this._w*d,this._x=n*f+this._x*d,this._y=s*f+this._y*d,this._z=r*f+this._z*d,this._onChangeCallback(),this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=Math.random(),e=Math.sqrt(1-t),n=Math.sqrt(t),s=2*Math.PI*Math.random(),r=2*Math.PI*Math.random();return this.set(e*Math.cos(s),n*Math.sin(r),n*Math.cos(r),e*Math.sin(s))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},O=class i{constructor(t=0,e=0,n=0){i.prototype.isVector3=!0,this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(yu.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(yu.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*s,this.y=r[1]*e+r[4]*n+r[7]*s,this.z=r[2]*e+r[5]*n+r[8]*s,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=t.elements,a=1/(r[3]*e+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*e+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*e+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,s=this.z,r=t.x,a=t.y,o=t.z,c=t.w,l=2*(a*s-o*n),h=2*(o*e-r*s),f=2*(r*n-a*e);return this.x=e+c*l+a*f-o*h,this.y=n+c*h+o*l-r*f,this.z=s+c*f+r*h-a*l,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*s,this.y=r[1]*e+r[5]*n+r[9]*s,this.z=r[2]*e+r[6]*n+r[10]*s,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,s=t.y,r=t.z,a=e.x,o=e.y,c=e.z;return this.x=s*c-r*o,this.y=r*a-n*c,this.z=n*o-s*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return _c.copy(this).projectOnVector(t),this.sub(_c)}reflect(t){return this.sub(_c.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(mn(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,s=this.z-t.z;return e*e+n*n+s*s}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let s=Math.sin(e)*t;return this.x=s*Math.sin(n),this.y=Math.cos(e)*t,this.z=s*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),s=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=s,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=(Math.random()-.5)*2,e=Math.random()*Math.PI*2,n=Math.sqrt(1-t**2);return this.x=n*Math.cos(e),this.y=n*Math.sin(e),this.z=t,this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},_c=new O,yu=new Gn,Oi=class{constructor(t=new O(1/0,1/0,1/0),e=new O(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(li.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(li.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=li.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,li):li.fromBufferAttribute(r,a),li.applyMatrix4(t.matrixWorld),this.expandByPoint(li);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Ro.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Ro.copy(n.boundingBox)),Ro.applyMatrix4(t.matrixWorld),this.union(Ro)}let s=t.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],e);return this}containsPoint(t){return!(t.x<this.min.x||t.x>this.max.x||t.y<this.min.y||t.y>this.max.y||t.z<this.min.z||t.z>this.max.z)}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return!(t.max.x<this.min.x||t.min.x>this.max.x||t.max.y<this.min.y||t.min.y>this.max.y||t.max.z<this.min.z||t.min.z>this.max.z)}intersectsSphere(t){return this.clampPoint(t.center,li),li.distanceToSquared(t.center)<=t.radius*t.radius}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty())return!1;this.getCenter(Ir),Co.subVectors(this.max,Ir),ks.subVectors(t.a,Ir),Hs.subVectors(t.b,Ir),Gs.subVectors(t.c,Ir),Wi.subVectors(Hs,ks),Xi.subVectors(Gs,Hs),ms.subVectors(ks,Gs);let e=[0,-Wi.z,Wi.y,0,-Xi.z,Xi.y,0,-ms.z,ms.y,Wi.z,0,-Wi.x,Xi.z,0,-Xi.x,ms.z,0,-ms.x,-Wi.y,Wi.x,0,-Xi.y,Xi.x,0,-ms.y,ms.x,0];return!xc(e,ks,Hs,Gs,Co)||(e=[1,0,0,0,1,0,0,0,1],!xc(e,ks,Hs,Gs,Co))?!1:(Po.crossVectors(Wi,Xi),e=[Po.x,Po.y,Po.z],xc(e,ks,Hs,Gs,Co))}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,li).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(li).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(Ti[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),Ti[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),Ti[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),Ti[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),Ti[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),Ti[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),Ti[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),Ti[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(Ti),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}},Ti=[new O,new O,new O,new O,new O,new O,new O,new O],li=new O,Ro=new Oi,ks=new O,Hs=new O,Gs=new O,Wi=new O,Xi=new O,ms=new O,Ir=new O,Co=new O,Po=new O,gs=new O;function xc(i,t,e,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){gs.fromArray(i,r);let o=s.x*Math.abs(gs.x)+s.y*Math.abs(gs.y)+s.z*Math.abs(gs.z),c=t.dot(gs),l=e.dot(gs),h=n.dot(gs);if(Math.max(-Math.max(c,l,h),Math.min(c,l,h))>o)return!1}return!0}var Mp=new Oi,Lr=new O,vc=new O,is=class{constructor(t=new O,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Mp.setFromPoints(t).getCenter(n);let s=0;for(let r=0,a=t.length;r<a;r++)s=Math.max(s,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(s),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;Lr.subVectors(t,this.center);let e=Lr.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),s=(n-this.radius)*.5;this.center.addScaledVector(Lr,s/n),this.radius+=s}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(vc.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(Lr.copy(t.center).add(vc)),this.expandByPoint(Lr.copy(t.center).sub(vc))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}},Ai=new O,yc=new O,Io=new O,Yi=new O,Mc=new O,Lo=new O,Sc=new O,Zr=class{constructor(t=new O,e=new O(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,Ai)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=Ai.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(Ai.copy(this.origin).addScaledVector(this.direction,e),Ai.distanceToSquared(t))}distanceSqToSegment(t,e,n,s){yc.copy(t).add(e).multiplyScalar(.5),Io.copy(e).sub(t).normalize(),Yi.copy(this.origin).sub(yc);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Io),o=Yi.dot(this.direction),c=-Yi.dot(Io),l=Yi.lengthSq(),h=Math.abs(1-a*a),f,d,m,x;if(h>0)if(f=a*c-o,d=a*o-c,x=r*h,f>=0)if(d>=-x)if(d<=x){let S=1/h;f*=S,d*=S,m=f*(f+a*d+2*o)+d*(a*f+d+2*c)+l}else d=r,f=Math.max(0,-(a*d+o)),m=-f*f+d*(d+2*c)+l;else d=-r,f=Math.max(0,-(a*d+o)),m=-f*f+d*(d+2*c)+l;else d<=-x?(f=Math.max(0,-(-a*r+o)),d=f>0?-r:Math.min(Math.max(-r,-c),r),m=-f*f+d*(d+2*c)+l):d<=x?(f=0,d=Math.min(Math.max(-r,-c),r),m=d*(d+2*c)+l):(f=Math.max(0,-(a*r+o)),d=f>0?r:Math.min(Math.max(-r,-c),r),m=-f*f+d*(d+2*c)+l);else d=a>0?-r:r,f=Math.max(0,-(a*d+o)),m=-f*f+d*(d+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,f),s&&s.copy(yc).addScaledVector(Io,d),m}intersectSphere(t,e){Ai.subVectors(t.center,this.origin);let n=Ai.dot(this.direction),s=Ai.dot(Ai)-n*n,r=t.radius*t.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,e):this.at(o,e)}intersectsSphere(t){return this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,s,r,a,o,c,l=1/this.direction.x,h=1/this.direction.y,f=1/this.direction.z,d=this.origin;return l>=0?(n=(t.min.x-d.x)*l,s=(t.max.x-d.x)*l):(n=(t.max.x-d.x)*l,s=(t.min.x-d.x)*l),h>=0?(r=(t.min.y-d.y)*h,a=(t.max.y-d.y)*h):(r=(t.max.y-d.y)*h,a=(t.min.y-d.y)*h),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),f>=0?(o=(t.min.z-d.z)*f,c=(t.max.z-d.z)*f):(o=(t.max.z-d.z)*f,c=(t.min.z-d.z)*f),n>c||o>s)||((o>n||n!==n)&&(n=o),(c<s||s!==s)&&(s=c),s<0)?null:this.at(n>=0?n:s,e)}intersectsBox(t){return this.intersectBox(t,Ai)!==null}intersectTriangle(t,e,n,s,r){Mc.subVectors(e,t),Lo.subVectors(n,t),Sc.crossVectors(Mc,Lo);let a=this.direction.dot(Sc),o;if(a>0){if(s)return null;o=1}else if(a<0)o=-1,a=-a;else return null;Yi.subVectors(this.origin,t);let c=o*this.direction.dot(Lo.crossVectors(Yi,Lo));if(c<0)return null;let l=o*this.direction.dot(Mc.cross(Yi));if(l<0||c+l>a)return null;let h=-o*Yi.dot(Sc);return h<0?null:this.at(h/a,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Ne=class i{constructor(t,e,n,s,r,a,o,c,l,h,f,d,m,x,S,_){i.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l,h,f,d,m,x,S,_)}set(t,e,n,s,r,a,o,c,l,h,f,d,m,x,S,_){let g=this.elements;return g[0]=t,g[4]=e,g[8]=n,g[12]=s,g[1]=r,g[5]=a,g[9]=o,g[13]=c,g[2]=l,g[6]=h,g[10]=f,g[14]=d,g[3]=m,g[7]=x,g[11]=S,g[15]=_,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){let e=this.elements,n=t.elements,s=1/Vs.setFromMatrixColumn(t,0).length(),r=1/Vs.setFromMatrixColumn(t,1).length(),a=1/Vs.setFromMatrixColumn(t,2).length();return e[0]=n[0]*s,e[1]=n[1]*s,e[2]=n[2]*s,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,s=t.y,r=t.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(s),l=Math.sin(s),h=Math.cos(r),f=Math.sin(r);if(t.order==="XYZ"){let d=a*h,m=a*f,x=o*h,S=o*f;e[0]=c*h,e[4]=-c*f,e[8]=l,e[1]=m+x*l,e[5]=d-S*l,e[9]=-o*c,e[2]=S-d*l,e[6]=x+m*l,e[10]=a*c}else if(t.order==="YXZ"){let d=c*h,m=c*f,x=l*h,S=l*f;e[0]=d+S*o,e[4]=x*o-m,e[8]=a*l,e[1]=a*f,e[5]=a*h,e[9]=-o,e[2]=m*o-x,e[6]=S+d*o,e[10]=a*c}else if(t.order==="ZXY"){let d=c*h,m=c*f,x=l*h,S=l*f;e[0]=d-S*o,e[4]=-a*f,e[8]=x+m*o,e[1]=m+x*o,e[5]=a*h,e[9]=S-d*o,e[2]=-a*l,e[6]=o,e[10]=a*c}else if(t.order==="ZYX"){let d=a*h,m=a*f,x=o*h,S=o*f;e[0]=c*h,e[4]=x*l-m,e[8]=d*l+S,e[1]=c*f,e[5]=S*l+d,e[9]=m*l-x,e[2]=-l,e[6]=o*c,e[10]=a*c}else if(t.order==="YZX"){let d=a*c,m=a*l,x=o*c,S=o*l;e[0]=c*h,e[4]=S-d*f,e[8]=x*f+m,e[1]=f,e[5]=a*h,e[9]=-o*h,e[2]=-l*h,e[6]=m*f+x,e[10]=d-S*f}else if(t.order==="XZY"){let d=a*c,m=a*l,x=o*c,S=o*l;e[0]=c*h,e[4]=-f,e[8]=l*h,e[1]=d*f+S,e[5]=a*h,e[9]=m*f-x,e[2]=x*f-m,e[6]=o*h,e[10]=S*f+d}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Sp,t,bp)}lookAt(t,e,n){let s=this.elements;return zn.subVectors(t,e),zn.lengthSq()===0&&(zn.z=1),zn.normalize(),qi.crossVectors(n,zn),qi.lengthSq()===0&&(Math.abs(n.z)===1?zn.x+=1e-4:zn.z+=1e-4,zn.normalize(),qi.crossVectors(n,zn)),qi.normalize(),Uo.crossVectors(zn,qi),s[0]=qi.x,s[4]=Uo.x,s[8]=zn.x,s[1]=qi.y,s[5]=Uo.y,s[9]=zn.y,s[2]=qi.z,s[6]=Uo.z,s[10]=zn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],h=n[1],f=n[5],d=n[9],m=n[13],x=n[2],S=n[6],_=n[10],g=n[14],A=n[3],M=n[7],N=n[11],W=n[15],F=s[0],z=s[4],K=s[8],w=s[12],U=s[1],$=s[5],ot=s[9],yt=s[13],X=s[2],j=s[6],tt=s[10],nt=s[14],ft=s[3],it=s[7],ct=s[11],lt=s[15];return r[0]=a*F+o*U+c*X+l*ft,r[4]=a*z+o*$+c*j+l*it,r[8]=a*K+o*ot+c*tt+l*ct,r[12]=a*w+o*yt+c*nt+l*lt,r[1]=h*F+f*U+d*X+m*ft,r[5]=h*z+f*$+d*j+m*it,r[9]=h*K+f*ot+d*tt+m*ct,r[13]=h*w+f*yt+d*nt+m*lt,r[2]=x*F+S*U+_*X+g*ft,r[6]=x*z+S*$+_*j+g*it,r[10]=x*K+S*ot+_*tt+g*ct,r[14]=x*w+S*yt+_*nt+g*lt,r[3]=A*F+M*U+N*X+W*ft,r[7]=A*z+M*$+N*j+W*it,r[11]=A*K+M*ot+N*tt+W*ct,r[15]=A*w+M*yt+N*nt+W*lt,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[12],a=t[1],o=t[5],c=t[9],l=t[13],h=t[2],f=t[6],d=t[10],m=t[14],x=t[3],S=t[7],_=t[11],g=t[15];return x*(+r*c*f-s*l*f-r*o*d+n*l*d+s*o*m-n*c*m)+S*(+e*c*m-e*l*d+r*a*d-s*a*m+s*l*h-r*c*h)+_*(+e*l*f-e*o*m-r*a*f+n*a*m+r*o*h-n*l*h)+g*(-s*o*h-e*c*f+e*o*d+s*a*f-n*a*d+n*c*h)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let s=this.elements;return t.isVector3?(s[12]=t.x,s[13]=t.y,s[14]=t.z):(s[12]=t,s[13]=e,s[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],f=t[9],d=t[10],m=t[11],x=t[12],S=t[13],_=t[14],g=t[15],A=f*_*l-S*d*l+S*c*m-o*_*m-f*c*g+o*d*g,M=x*d*l-h*_*l-x*c*m+a*_*m+h*c*g-a*d*g,N=h*S*l-x*f*l+x*o*m-a*S*m-h*o*g+a*f*g,W=x*f*c-h*S*c-x*o*d+a*S*d+h*o*_-a*f*_,F=e*A+n*M+s*N+r*W;if(F===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let z=1/F;return t[0]=A*z,t[1]=(S*d*r-f*_*r-S*s*m+n*_*m+f*s*g-n*d*g)*z,t[2]=(o*_*r-S*c*r+S*s*l-n*_*l-o*s*g+n*c*g)*z,t[3]=(f*c*r-o*d*r-f*s*l+n*d*l+o*s*m-n*c*m)*z,t[4]=M*z,t[5]=(h*_*r-x*d*r+x*s*m-e*_*m-h*s*g+e*d*g)*z,t[6]=(x*c*r-a*_*r-x*s*l+e*_*l+a*s*g-e*c*g)*z,t[7]=(a*d*r-h*c*r+h*s*l-e*d*l-a*s*m+e*c*m)*z,t[8]=N*z,t[9]=(x*f*r-h*S*r-x*n*m+e*S*m+h*n*g-e*f*g)*z,t[10]=(a*S*r-x*o*r+x*n*l-e*S*l-a*n*g+e*o*g)*z,t[11]=(h*o*r-a*f*r-h*n*l+e*f*l+a*n*m-e*o*m)*z,t[12]=W*z,t[13]=(h*S*s-x*f*s+x*n*d-e*S*d-h*n*_+e*f*_)*z,t[14]=(x*o*s-a*S*s-x*n*c+e*S*c+a*n*_-e*o*_)*z,t[15]=(a*f*s-h*o*s+h*n*c-e*f*c-a*n*d+e*o*d)*z,this}scale(t){let e=this.elements,n=t.x,s=t.y,r=t.z;return e[0]*=n,e[4]*=s,e[8]*=r,e[1]*=n,e[5]*=s,e[9]*=r,e[2]*=n,e[6]*=s,e[10]*=r,e[3]*=n,e[7]*=s,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],s=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,s))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),s=Math.sin(e),r=1-n,a=t.x,o=t.y,c=t.z,l=r*a,h=r*o;return this.set(l*a+n,l*o-s*c,l*c+s*o,0,l*o+s*c,h*o+n,h*c-s*a,0,l*c-s*o,h*c+s*a,r*c*c+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,s,r,a){return this.set(1,n,r,0,t,1,a,0,e,s,1,0,0,0,0,1),this}compose(t,e,n){let s=this.elements,r=e._x,a=e._y,o=e._z,c=e._w,l=r+r,h=a+a,f=o+o,d=r*l,m=r*h,x=r*f,S=a*h,_=a*f,g=o*f,A=c*l,M=c*h,N=c*f,W=n.x,F=n.y,z=n.z;return s[0]=(1-(S+g))*W,s[1]=(m+N)*W,s[2]=(x-M)*W,s[3]=0,s[4]=(m-N)*F,s[5]=(1-(d+g))*F,s[6]=(_+A)*F,s[7]=0,s[8]=(x+M)*z,s[9]=(_-A)*z,s[10]=(1-(d+S))*z,s[11]=0,s[12]=t.x,s[13]=t.y,s[14]=t.z,s[15]=1,this}decompose(t,e,n){let s=this.elements,r=Vs.set(s[0],s[1],s[2]).length(),a=Vs.set(s[4],s[5],s[6]).length(),o=Vs.set(s[8],s[9],s[10]).length();this.determinant()<0&&(r=-r),t.x=s[12],t.y=s[13],t.z=s[14],hi.copy(this);let l=1/r,h=1/a,f=1/o;return hi.elements[0]*=l,hi.elements[1]*=l,hi.elements[2]*=l,hi.elements[4]*=h,hi.elements[5]*=h,hi.elements[6]*=h,hi.elements[8]*=f,hi.elements[9]*=f,hi.elements[10]*=f,e.setFromRotationMatrix(hi),n.x=r,n.y=a,n.z=o,this}makePerspective(t,e,n,s,r,a,o=Ui){let c=this.elements,l=2*r/(e-t),h=2*r/(n-s),f=(e+t)/(e-t),d=(n+s)/(n-s),m,x;if(o===Ui)m=-(a+r)/(a-r),x=-2*a*r/(a-r);else if(o===ca)m=-a/(a-r),x=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=l,c[4]=0,c[8]=f,c[12]=0,c[1]=0,c[5]=h,c[9]=d,c[13]=0,c[2]=0,c[6]=0,c[10]=m,c[14]=x,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,s,r,a,o=Ui){let c=this.elements,l=1/(e-t),h=1/(n-s),f=1/(a-r),d=(e+t)*l,m=(n+s)*h,x,S;if(o===Ui)x=(a+r)*f,S=-2*f;else if(o===ca)x=r*f,S=-1*f;else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=2*l,c[4]=0,c[8]=0,c[12]=-d,c[1]=0,c[5]=2*h,c[9]=0,c[13]=-m,c[2]=0,c[6]=0,c[10]=S,c[14]=-x,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<16;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Vs=new O,hi=new Ne,Sp=new O(0,0,0),bp=new O(1,1,1),qi=new O,Uo=new O,zn=new O,Mu=new Ne,Su=new Gn,ss=class i{constructor(t=0,e=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=s}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,s=this._order){return this._x=t,this._y=e,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let s=t.elements,r=s[0],a=s[4],o=s[8],c=s[1],l=s[5],h=s[9],f=s[2],d=s[6],m=s[10];switch(e){case"XYZ":this._y=Math.asin(mn(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,m),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(d,l),this._z=0);break;case"YXZ":this._x=Math.asin(-mn(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,m),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin(mn(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-f,m),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-mn(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(d,m),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(mn(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-h,l),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(o,m));break;case"XZY":this._z=Math.asin(-mn(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,m),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Mu.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Mu,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Su.setFromEuler(this),this.setFromQuaternion(Su,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};ss.DEFAULT_ORDER="XYZ";var $r=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Ep=0,bu=new O,Ws=new Gn,Ri=new Ne,Do=new O,Ur=new O,wp=new O,Tp=new Gn,Eu=new O(1,0,0),wu=new O(0,1,0),Tu=new O(0,0,1),Ap={type:"added"},Rp={type:"removed"},Tn=class i extends ns{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Ep++}),this.uuid=Us(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let t=new O,e=new ss,n=new Gn,s=new O(1,1,1);function r(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Ne},normalMatrix:{value:new Te}}),this.matrix=new Ne,this.matrixWorld=new Ne,this.matrixAutoUpdate=i.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=i.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new $r,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Ws.setFromAxisAngle(t,e),this.quaternion.multiply(Ws),this}rotateOnWorldAxis(t,e){return Ws.setFromAxisAngle(t,e),this.quaternion.premultiply(Ws),this}rotateX(t){return this.rotateOnAxis(Eu,t)}rotateY(t){return this.rotateOnAxis(wu,t)}rotateZ(t){return this.rotateOnAxis(Tu,t)}translateOnAxis(t,e){return bu.copy(t).applyQuaternion(this.quaternion),this.position.add(bu.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Eu,t)}translateY(t){return this.translateOnAxis(wu,t)}translateZ(t){return this.translateOnAxis(Tu,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(Ri.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Do.copy(t):Do.set(t,e,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Ur.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Ri.lookAt(Ur,Do,this.up):Ri.lookAt(Do,Ur,this.up),this.quaternion.setFromRotationMatrix(Ri),s&&(Ri.extractRotation(s.matrixWorld),Ws.setFromRotationMatrix(Ri),this.quaternion.premultiply(Ws.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.parent!==null&&t.parent.remove(t),t.parent=this,this.children.push(t),t.dispatchEvent(Ap)):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(Rp)),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),Ri.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),Ri.multiply(t.parent.matrixWorld)),t.applyMatrix4(Ri),this.add(t),t.updateWorldMatrix(!1,!0),this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ur,t,wp),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ur,Tp,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}traverse(t){t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,s=e.length;n<s;n++){let r=e[n];(r.matrixWorldAutoUpdate===!0||t===!0)&&r.updateMatrixWorld(t)}}updateWorldMatrix(t,e){let n=this.parent;if(t===!0&&n!==null&&n.matrixWorldAutoUpdate===!0&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix),e===!0){let s=this.children;for(let r=0,a=s.length;r<a;r++){let o=s[r];o.matrixWorldAutoUpdate===!0&&o.updateWorldMatrix(!1,!0)}}}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.6,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,this.name!==""&&(s.name=this.name),this.castShadow===!0&&(s.castShadow=!0),this.receiveShadow===!0&&(s.receiveShadow=!0),this.visible===!1&&(s.visible=!1),this.frustumCulled===!1&&(s.frustumCulled=!1),this.renderOrder!==0&&(s.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(s.matrixAutoUpdate=!1),this.isInstancedMesh&&(s.type="InstancedMesh",s.count=this.count,s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.visibility=this._visibility,s.active=this._active,s.bounds=this._bounds.map(o=>({boxInitialized:o.boxInitialized,boxMin:o.box.min.toArray(),boxMax:o.box.max.toArray(),sphereInitialized:o.sphereInitialized,sphereRadius:o.sphere.radius,sphereCenter:o.sphere.center.toArray()})),s.maxGeometryCount=this._maxGeometryCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.geometryCount=this._geometryCount,s.matricesTexture=this._matricesTexture.toJSON(t),this.boundingSphere!==null&&(s.boundingSphere={center:s.boundingSphere.center.toArray(),radius:s.boundingSphere.radius}),this.boundingBox!==null&&(s.boundingBox={min:s.boundingBox.min.toArray(),max:s.boundingBox.max.toArray()}));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(t)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,h=c.length;l<h;l++){let f=c[l];r(t.shapes,f)}else r(t.shapes,c)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(t.materials,this.material[c]));s.material=o}else s.material=r(t.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];s.animations.push(r(t.animations,c))}}if(e){let o=a(t.geometries),c=a(t.materials),l=a(t.textures),h=a(t.images),f=a(t.shapes),d=a(t.skeletons),m=a(t.animations),x=a(t.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),h.length>0&&(n.images=h),f.length>0&&(n.shapes=f),d.length>0&&(n.skeletons=d),m.length>0&&(n.animations=m),x.length>0&&(n.nodes=x)}return n.object=s,n;function a(o){let c=[];for(let l in o){let h=o[l];delete h.metadata,c.push(h)}return c}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let s=t.children[n];this.add(s.clone())}return this}};Tn.DEFAULT_UP=new O(0,1,0);Tn.DEFAULT_MATRIX_AUTO_UPDATE=!0;Tn.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var ui=new O,Ci=new O,bc=new O,Pi=new O,Xs=new O,Ys=new O,Au=new O,Ec=new O,wc=new O,Tc=new O,No=!1,nr=class i{constructor(t=new O,e=new O,n=new O){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,s){s.subVectors(n,e),ui.subVectors(t,e),s.cross(ui);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(t,e,n,s,r){ui.subVectors(s,e),Ci.subVectors(n,e),bc.subVectors(t,e);let a=ui.dot(ui),o=ui.dot(Ci),c=ui.dot(bc),l=Ci.dot(Ci),h=Ci.dot(bc),f=a*l-o*o;if(f===0)return r.set(0,0,0),null;let d=1/f,m=(l*c-o*h)*d,x=(a*h-o*c)*d;return r.set(1-m-x,x,m)}static containsPoint(t,e,n,s){return this.getBarycoord(t,e,n,s,Pi)===null?!1:Pi.x>=0&&Pi.y>=0&&Pi.x+Pi.y<=1}static getUV(t,e,n,s,r,a,o,c){return No===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),No=!0),this.getInterpolation(t,e,n,s,r,a,o,c)}static getInterpolation(t,e,n,s,r,a,o,c){return this.getBarycoord(t,e,n,s,Pi)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,Pi.x),c.addScaledVector(a,Pi.y),c.addScaledVector(o,Pi.z),c)}static isFrontFacing(t,e,n,s){return ui.subVectors(n,e),Ci.subVectors(t,e),ui.cross(Ci).dot(s)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,s){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[s]),this}setFromAttributeAndIndices(t,e,n,s){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,s),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return ui.subVectors(this.c,this.b),Ci.subVectors(this.a,this.b),ui.cross(Ci).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return i.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return i.getBarycoord(t,this.a,this.b,this.c,e)}getUV(t,e,n,s,r){return No===!1&&(console.warn("THREE.Triangle.getUV() has been renamed to THREE.Triangle.getInterpolation()."),No=!0),i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}getInterpolation(t,e,n,s,r){return i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}containsPoint(t){return i.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return i.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,s=this.b,r=this.c,a,o;Xs.subVectors(s,n),Ys.subVectors(r,n),Ec.subVectors(t,n);let c=Xs.dot(Ec),l=Ys.dot(Ec);if(c<=0&&l<=0)return e.copy(n);wc.subVectors(t,s);let h=Xs.dot(wc),f=Ys.dot(wc);if(h>=0&&f<=h)return e.copy(s);let d=c*f-h*l;if(d<=0&&c>=0&&h<=0)return a=c/(c-h),e.copy(n).addScaledVector(Xs,a);Tc.subVectors(t,r);let m=Xs.dot(Tc),x=Ys.dot(Tc);if(x>=0&&m<=x)return e.copy(r);let S=m*l-c*x;if(S<=0&&l>=0&&x<=0)return o=l/(l-x),e.copy(n).addScaledVector(Ys,o);let _=h*x-m*f;if(_<=0&&f-h>=0&&m-x>=0)return Au.subVectors(r,s),o=(f-h)/(f-h+(m-x)),e.copy(s).addScaledVector(Au,o);let g=1/(_+S+d);return a=S*g,o=d*g,e.copy(n).addScaledVector(Xs,a).addScaledVector(Ys,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},Rf={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Zi={h:0,s:0,l:0},Fo={h:0,s:0,l:0};function Ac(i,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?i+(t-i)*6*e:e<1/2?t:e<2/3?i+(t-i)*6*(2/3-e):i}var fe=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let s=t;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=nn){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,ke.toWorkingColorSpace(this,e),this}setRGB(t,e,n,s=ke.workingColorSpace){return this.r=t,this.g=e,this.b=n,ke.toWorkingColorSpace(this,s),this}setHSL(t,e,n,s=ke.workingColorSpace){if(t=Ol(t,1),e=mn(e,0,1),n=mn(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,a=2*n-r;this.r=Ac(a,r,t+1/3),this.g=Ac(a,r,t),this.b=Ac(a,r,t-1/3)}return ke.toWorkingColorSpace(this,s),this}setStyle(t,e=nn){function n(r){r!==void 0&&parseFloat(r)<1&&console.warn("THREE.Color: Alpha component of "+t+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseInt(r[1],10))/100,Math.min(100,parseInt(r[2],10))/100,Math.min(100,parseInt(r[3],10))/100,e);break;case"hsl":case"hsla":if(r=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:console.warn("THREE.Color: Unknown color model "+t)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);console.warn("THREE.Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=nn){let n=Rf[t.toLowerCase()];return n!==void 0?this.setHex(n,e):console.warn("THREE.Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=ar(t.r),this.g=ar(t.g),this.b=ar(t.b),this}copyLinearToSRGB(t){return this.r=mc(t.r),this.g=mc(t.g),this.b=mc(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=nn){return ke.fromWorkingColorSpace(bn.copy(this),t),Math.round(mn(bn.r*255,0,255))*65536+Math.round(mn(bn.g*255,0,255))*256+Math.round(mn(bn.b*255,0,255))}getHexString(t=nn){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=ke.workingColorSpace){ke.fromWorkingColorSpace(bn.copy(this),e);let n=bn.r,s=bn.g,r=bn.b,a=Math.max(n,s,r),o=Math.min(n,s,r),c,l,h=(o+a)/2;if(o===a)c=0,l=0;else{let f=a-o;switch(l=h<=.5?f/(a+o):f/(2-a-o),a){case n:c=(s-r)/f+(s<r?6:0);break;case s:c=(r-n)/f+2;break;case r:c=(n-s)/f+4;break}c/=6}return t.h=c,t.s=l,t.l=h,t}getRGB(t,e=ke.workingColorSpace){return ke.fromWorkingColorSpace(bn.copy(this),e),t.r=bn.r,t.g=bn.g,t.b=bn.b,t}getStyle(t=nn){ke.fromWorkingColorSpace(bn.copy(this),t);let e=bn.r,n=bn.g,s=bn.b;return t!==nn?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(t,e,n){return this.getHSL(Zi),this.setHSL(Zi.h+t,Zi.s+e,Zi.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Zi),t.getHSL(Fo);let n=zr(Zi.h,Fo.h,e),s=zr(Zi.s,Fo.s,e),r=zr(Zi.l,Fo.l,e);return this.setHSL(n,s,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,s=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*s,this.g=r[1]*e+r[4]*n+r[7]*s,this.b=r[2]*e+r[5]*n+r[8]*s,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},bn=new fe;fe.NAMES=Rf;var Cp=0,Mi=class extends ns{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Cp++}),this.uuid=Us(),this.name="",this.type="Material",this.blending=or,this.side=es,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Hc,this.blendDst=Gc,this.blendEquation=ys,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new fe(0,0,0),this.blendAlpha=0,this.depthFunc=na,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=du,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Bs,this.stencilZFail=Bs,this.stencilZPass=Bs,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBuild(){}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Material: parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){console.warn(`THREE.Material: '${e}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.6,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==or&&(n.blending=this.blending),this.side!==es&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==Hc&&(n.blendSrc=this.blendSrc),this.blendDst!==Gc&&(n.blendDst=this.blendDst),this.blendEquation!==ys&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==na&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==du&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==Bs&&(n.stencilFail=this.stencilFail),this.stencilZFail!==Bs&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==Bs&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let c=r[o];delete c.metadata,a.push(c)}return a}if(e){let r=s(t.textures),a=s(t.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let s=e.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}},Ts=class extends Mi{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new fe(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.combine=mf,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}};var on=new O,Oo=new Mt,yn=class{constructor(t,e,n=!1){if(Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=pu,this._updateRange={offset:0,count:-1},this.updateRanges=[],this.gpuType=Ji,this.version=0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}get updateRange(){return console.warn("THREE.BufferAttribute: updateRange() is deprecated and will be removed in r169. Use addUpdateRange() instead."),this._updateRange}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[t+s]=e.array[n+s];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Oo.fromBufferAttribute(this,e),Oo.applyMatrix3(t),this.setXY(e,Oo.x,Oo.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)on.fromBufferAttribute(this,e),on.applyMatrix3(t),this.setXYZ(e,on.x,on.y,on.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)on.fromBufferAttribute(this,e),on.applyMatrix4(t),this.setXYZ(e,on.x,on.y,on.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)on.fromBufferAttribute(this,e),on.applyNormalMatrix(t),this.setXYZ(e,on.x,on.y,on.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)on.fromBufferAttribute(this,e),on.transformDirection(t),this.setXYZ(e,on.x,on.y,on.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=er(n,this.array)),n}setComponent(t,e,n){return this.normalized&&(n=Pn(n,this.array)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=er(e,this.array)),e}setX(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=er(e,this.array)),e}setY(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=er(e,this.array)),e}setZ(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=er(e,this.array)),e}setW(t,e){return this.normalized&&(e=Pn(e,this.array)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,s){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array),s=Pn(s,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this}setXYZW(t,e,n,s,r){return t*=this.itemSize,this.normalized&&(e=Pn(e,this.array),n=Pn(n,this.array),s=Pn(s,this.array),r=Pn(r,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(t.name=this.name),this.usage!==pu&&(t.usage=this.usage),t}};var da=class extends yn{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var pa=class extends yn{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var de=class extends yn{constructor(t,e,n){super(new Float32Array(t),e,n)}};var Pp=0,jn=new Ne,Rc=new Tn,qs=new O,kn=new Oi,Dr=new Oi,pn=new O,je=class i extends ns{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Pp++}),this.uuid=Us(),this.name="",this.type="BufferGeometry",this.index=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Af(t)?pa:da)(t,1):this.index=t,this}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Te().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(t),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(t){return jn.makeRotationFromQuaternion(t),this.applyMatrix4(jn),this}rotateX(t){return jn.makeRotationX(t),this.applyMatrix4(jn),this}rotateY(t){return jn.makeRotationY(t),this.applyMatrix4(jn),this}rotateZ(t){return jn.makeRotationZ(t),this.applyMatrix4(jn),this}translate(t,e,n){return jn.makeTranslation(t,e,n),this.applyMatrix4(jn),this}scale(t,e,n){return jn.makeScale(t,e,n),this.applyMatrix4(jn),this}lookAt(t){return Rc.lookAt(t),Rc.updateMatrix(),this.applyMatrix4(Rc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(qs).negate(),this.translate(qs.x,qs.y,qs.z),this}setFromPoints(t){let e=[];for(let n=0,s=t.length;n<s;n++){let r=t[n];e.push(r.x,r.y,r.z||0)}return this.setAttribute("position",new de(e,3)),this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Oi);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingBox.set(new O(-1/0,-1/0,-1/0),new O(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,s=e.length;n<s;n++){let r=e[n];kn.setFromBufferAttribute(r),this.morphTargetsRelative?(pn.addVectors(this.boundingBox.min,kn.min),this.boundingBox.expandByPoint(pn),pn.addVectors(this.boundingBox.max,kn.max),this.boundingBox.expandByPoint(pn)):(this.boundingBox.expandByPoint(kn.min),this.boundingBox.expandByPoint(kn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new is);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error('THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere. Alternatively set "mesh.frustumCulled" to "false".',this),this.boundingSphere.set(new O,1/0);return}if(t){let n=this.boundingSphere.center;if(kn.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];Dr.setFromBufferAttribute(o),this.morphTargetsRelative?(pn.addVectors(kn.min,Dr.min),kn.expandByPoint(pn),pn.addVectors(kn.max,Dr.max),kn.expandByPoint(pn)):(kn.expandByPoint(Dr.min),kn.expandByPoint(Dr.max))}kn.getCenter(n);let s=0;for(let r=0,a=t.count;r<a;r++)pn.fromBufferAttribute(t,r),s=Math.max(s,n.distanceToSquared(pn));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],c=this.morphTargetsRelative;for(let l=0,h=o.count;l<h;l++)pn.fromBufferAttribute(o,l),c&&(qs.fromBufferAttribute(t,l),pn.add(qs)),s=Math.max(s,n.distanceToSquared(pn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.array,s=e.position.array,r=e.normal.array,a=e.uv.array,o=s.length/3;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new yn(new Float32Array(4*o),4));let c=this.getAttribute("tangent").array,l=[],h=[];for(let U=0;U<o;U++)l[U]=new O,h[U]=new O;let f=new O,d=new O,m=new O,x=new Mt,S=new Mt,_=new Mt,g=new O,A=new O;function M(U,$,ot){f.fromArray(s,U*3),d.fromArray(s,$*3),m.fromArray(s,ot*3),x.fromArray(a,U*2),S.fromArray(a,$*2),_.fromArray(a,ot*2),d.sub(f),m.sub(f),S.sub(x),_.sub(x);let yt=1/(S.x*_.y-_.x*S.y);isFinite(yt)&&(g.copy(d).multiplyScalar(_.y).addScaledVector(m,-S.y).multiplyScalar(yt),A.copy(m).multiplyScalar(S.x).addScaledVector(d,-_.x).multiplyScalar(yt),l[U].add(g),l[$].add(g),l[ot].add(g),h[U].add(A),h[$].add(A),h[ot].add(A))}let N=this.groups;N.length===0&&(N=[{start:0,count:n.length}]);for(let U=0,$=N.length;U<$;++U){let ot=N[U],yt=ot.start,X=ot.count;for(let j=yt,tt=yt+X;j<tt;j+=3)M(n[j+0],n[j+1],n[j+2])}let W=new O,F=new O,z=new O,K=new O;function w(U){z.fromArray(r,U*3),K.copy(z);let $=l[U];W.copy($),W.sub(z.multiplyScalar(z.dot($))).normalize(),F.crossVectors(K,$);let yt=F.dot(h[U])<0?-1:1;c[U*4]=W.x,c[U*4+1]=W.y,c[U*4+2]=W.z,c[U*4+3]=yt}for(let U=0,$=N.length;U<$;++U){let ot=N[U],yt=ot.start,X=ot.count;for(let j=yt,tt=yt+X;j<tt;j+=3)w(n[j+0]),w(n[j+1]),w(n[j+2])}}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new yn(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let d=0,m=n.count;d<m;d++)n.setXYZ(d,0,0,0);let s=new O,r=new O,a=new O,o=new O,c=new O,l=new O,h=new O,f=new O;if(t)for(let d=0,m=t.count;d<m;d+=3){let x=t.getX(d+0),S=t.getX(d+1),_=t.getX(d+2);s.fromBufferAttribute(e,x),r.fromBufferAttribute(e,S),a.fromBufferAttribute(e,_),h.subVectors(a,r),f.subVectors(s,r),h.cross(f),o.fromBufferAttribute(n,x),c.fromBufferAttribute(n,S),l.fromBufferAttribute(n,_),o.add(h),c.add(h),l.add(h),n.setXYZ(x,o.x,o.y,o.z),n.setXYZ(S,c.x,c.y,c.z),n.setXYZ(_,l.x,l.y,l.z)}else for(let d=0,m=e.count;d<m;d+=3)s.fromBufferAttribute(e,d+0),r.fromBufferAttribute(e,d+1),a.fromBufferAttribute(e,d+2),h.subVectors(a,r),f.subVectors(s,r),h.cross(f),n.setXYZ(d+0,h.x,h.y,h.z),n.setXYZ(d+1,h.x,h.y,h.z),n.setXYZ(d+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)pn.fromBufferAttribute(t,e),pn.normalize(),t.setXYZ(e,pn.x,pn.y,pn.z)}toNonIndexed(){function t(o,c){let l=o.array,h=o.itemSize,f=o.normalized,d=new l.constructor(c.length*h),m=0,x=0;for(let S=0,_=c.length;S<_;S++){o.isInterleavedBufferAttribute?m=c[S]*o.data.stride+o.offset:m=c[S]*h;for(let g=0;g<h;g++)d[x++]=l[m++]}return new yn(d,h,f)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new i,n=this.index.array,s=this.attributes;for(let o in s){let c=s[o],l=t(c,n);e.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let h=0,f=l.length;h<f;h++){let d=l[h],m=t(d,n);c.push(m)}e.morphAttributes[o]=c}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];e.addGroup(l.start,l.count,l.materialIndex)}return e}toJSON(){let t={metadata:{version:4.6,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.type,this.name!==""&&(t.name=this.name),Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(t[l]=c[l]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let c in n){let l=n[c];t.data.attributes[c]=l.toJSON(t.data)}let s={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],h=[];for(let f=0,d=l.length;f<d;f++){let m=l[f];h.push(m.toJSON(t.data))}h.length>0&&(s[c]=h,r=!0)}r&&(t.data.morphAttributes=s,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere={center:o.center.toArray(),radius:o.radius}),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone(e));let s=t.attributes;for(let l in s){let h=s[l];this.setAttribute(l,h.clone(e))}let r=t.morphAttributes;for(let l in r){let h=[],f=r[l];for(let d=0,m=f.length;d<m;d++)h.push(f[d].clone(e));this.morphAttributes[l]=h}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let l=0,h=a.length;l<h;l++){let f=a[l];this.addGroup(f.start,f.count,f.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=t.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},Ru=new Ne,_s=new Zr,Bo=new is,Cu=new O,Zs=new O,$s=new O,Js=new O,Cc=new O,zo=new O,ko=new Mt,Ho=new Mt,Go=new Mt,Pu=new O,Iu=new O,Lu=new O,Vo=new O,Wo=new O,De=class extends Tn{constructor(t=new je,e=new Ts){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=t.morphTargetInfluences.slice()),t.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary)),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){let n=this.geometry,s=n.attributes.position,r=n.morphAttributes.position,a=n.morphTargetsRelative;e.fromBufferAttribute(s,t);let o=this.morphTargetInfluences;if(r&&o){zo.set(0,0,0);for(let c=0,l=r.length;c<l;c++){let h=o[c],f=r[c];h!==0&&(Cc.fromBufferAttribute(f,t),a?zo.addScaledVector(Cc,h):zo.addScaledVector(Cc.sub(e),h))}e.add(zo)}return e}raycast(t,e){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Bo.copy(n.boundingSphere),Bo.applyMatrix4(r),_s.copy(t.ray).recast(t.near),!(Bo.containsPoint(_s.origin)===!1&&(_s.intersectSphere(Bo,Cu)===null||_s.origin.distanceToSquared(Cu)>(t.far-t.near)**2))&&(Ru.copy(r).invert(),_s.copy(t.ray).applyMatrix4(Ru),!(n.boundingBox!==null&&_s.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,_s)))}_computeIntersections(t,e,n){let s,r=this.geometry,a=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,h=r.attributes.uv1,f=r.attributes.normal,d=r.groups,m=r.drawRange;if(o!==null)if(Array.isArray(a))for(let x=0,S=d.length;x<S;x++){let _=d[x],g=a[_.materialIndex],A=Math.max(_.start,m.start),M=Math.min(o.count,Math.min(_.start+_.count,m.start+m.count));for(let N=A,W=M;N<W;N+=3){let F=o.getX(N),z=o.getX(N+1),K=o.getX(N+2);s=Xo(this,g,t,n,l,h,f,F,z,K),s&&(s.faceIndex=Math.floor(N/3),s.face.materialIndex=_.materialIndex,e.push(s))}}else{let x=Math.max(0,m.start),S=Math.min(o.count,m.start+m.count);for(let _=x,g=S;_<g;_+=3){let A=o.getX(_),M=o.getX(_+1),N=o.getX(_+2);s=Xo(this,a,t,n,l,h,f,A,M,N),s&&(s.faceIndex=Math.floor(_/3),e.push(s))}}else if(c!==void 0)if(Array.isArray(a))for(let x=0,S=d.length;x<S;x++){let _=d[x],g=a[_.materialIndex],A=Math.max(_.start,m.start),M=Math.min(c.count,Math.min(_.start+_.count,m.start+m.count));for(let N=A,W=M;N<W;N+=3){let F=N,z=N+1,K=N+2;s=Xo(this,g,t,n,l,h,f,F,z,K),s&&(s.faceIndex=Math.floor(N/3),s.face.materialIndex=_.materialIndex,e.push(s))}}else{let x=Math.max(0,m.start),S=Math.min(c.count,m.start+m.count);for(let _=x,g=S;_<g;_+=3){let A=_,M=_+1,N=_+2;s=Xo(this,a,t,n,l,h,f,A,M,N),s&&(s.faceIndex=Math.floor(_/3),e.push(s))}}}};function Ip(i,t,e,n,s,r,a,o){let c;if(t.side===wn?c=n.intersectTriangle(a,r,s,!0,o):c=n.intersectTriangle(s,r,a,t.side===es,o),c===null)return null;Wo.copy(o),Wo.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(Wo);return l<e.near||l>e.far?null:{distance:l,point:Wo.clone(),object:i}}function Xo(i,t,e,n,s,r,a,o,c,l){i.getVertexPosition(o,Zs),i.getVertexPosition(c,$s),i.getVertexPosition(l,Js);let h=Ip(i,t,e,n,Zs,$s,Js,Vo);if(h){s&&(ko.fromBufferAttribute(s,o),Ho.fromBufferAttribute(s,c),Go.fromBufferAttribute(s,l),h.uv=nr.getInterpolation(Vo,Zs,$s,Js,ko,Ho,Go,new Mt)),r&&(ko.fromBufferAttribute(r,o),Ho.fromBufferAttribute(r,c),Go.fromBufferAttribute(r,l),h.uv1=nr.getInterpolation(Vo,Zs,$s,Js,ko,Ho,Go,new Mt),h.uv2=h.uv1),a&&(Pu.fromBufferAttribute(a,o),Iu.fromBufferAttribute(a,c),Lu.fromBufferAttribute(a,l),h.normal=nr.getInterpolation(Vo,Zs,$s,Js,Pu,Iu,Lu,new O),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let f={a:o,b:c,c:l,normal:new O,materialIndex:0};nr.getNormal(Zs,$s,Js,f.normal),h.face=f}return h}var Le=class i extends je{constructor(t=1,e=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let c=[],l=[],h=[],f=[],d=0,m=0;x("z","y","x",-1,-1,n,e,t,a,r,0),x("z","y","x",1,-1,n,e,-t,a,r,1),x("x","z","y",1,1,t,n,e,s,a,2),x("x","z","y",1,-1,t,n,-e,s,a,3),x("x","y","z",1,-1,t,e,n,s,r,4),x("x","y","z",-1,-1,t,e,-n,s,r,5),this.setIndex(c),this.setAttribute("position",new de(l,3)),this.setAttribute("normal",new de(h,3)),this.setAttribute("uv",new de(f,2));function x(S,_,g,A,M,N,W,F,z,K,w){let U=N/z,$=W/K,ot=N/2,yt=W/2,X=F/2,j=z+1,tt=K+1,nt=0,ft=0,it=new O;for(let ct=0;ct<tt;ct++){let lt=ct*$-yt;for(let Dt=0;Dt<j;Dt++){let st=Dt*U-ot;it[S]=st*A,it[_]=lt*M,it[g]=X,l.push(it.x,it.y,it.z),it[S]=0,it[_]=0,it[g]=F>0?1:-1,h.push(it.x,it.y,it.z),f.push(Dt/z),f.push(1-ct/K),nt+=1}}for(let ct=0;ct<K;ct++)for(let lt=0;lt<z;lt++){let Dt=d+lt+j*ct,st=d+lt+j*(ct+1),ut=d+(lt+1)+j*(ct+1),Nt=d+(lt+1)+j*ct;c.push(Dt,st,Nt),c.push(st,ut,Nt),ft+=6}o.addGroup(m,ft,w),m+=ft,d+=nt}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};function dr(i){let t={};for(let e in i){t[e]={};for(let n in i[e]){let s=i[e][n];s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)?s.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=s.clone():Array.isArray(s)?t[e][n]=s.slice():t[e][n]=s}}return t}function In(i){let t={};for(let e=0;e<i.length;e++){let n=dr(i[e]);for(let s in n)t[s]=n[s]}return t}function Lp(i){let t=[];for(let e=0;e<i.length;e++)t.push(i[e].clone());return t}function Cf(i){return i.getRenderTarget()===null?i.outputColorSpace:ke.workingColorSpace}var Bl={clone:dr,merge:In},Up=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Dp=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Mn=class extends Mi{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Up,this.fragmentShader=Dp,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={derivatives:!1,fragDepth:!1,drawBuffers:!1,shaderTextureLOD:!1,clipCullDistance:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=dr(t.uniforms),this.uniformsGroups=Lp(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?e.uniforms[s]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[s]={type:"m4",value:a.toArray()}:e.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}},ma=class extends Tn{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ne,this.projectionMatrix=new Ne,this.projectionMatrixInverse=new Ne,this.coordinateSystem=Ui}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(t,e){super.updateWorldMatrix(t,e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},En=class extends ma{constructor(t=50,e=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=Yr*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Br*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return Yr*2*Math.atan(Math.tan(Br*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}setViewOffset(t,e,n,s,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Br*.5*this.fov)/this.zoom,n=2*e,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;r+=a.offsetX*s/c,e-=a.offsetY*n/l,s*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,e,e-n,t,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},Ks=-90,js=1,Jc=class extends Tn{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new En(Ks,js,t,e);s.layers=this.layers,this.add(s);let r=new En(Ks,js,t,e);r.layers=this.layers,this.add(r);let a=new En(Ks,js,t,e);a.layers=this.layers,this.add(a);let o=new En(Ks,js,t,e);o.layers=this.layers,this.add(o);let c=new En(Ks,js,t,e);c.layers=this.layers,this.add(c);let l=new En(Ks,js,t,e);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,s,r,a,o,c]=e;for(let l of e)this.remove(l);if(t===Ui)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(t===ca)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let l of e)this.add(l),l.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,c,l,h]=this.children,f=t.getRenderTarget(),d=t.getActiveCubeFace(),m=t.getActiveMipmapLevel(),x=t.xr.enabled;t.xr.enabled=!1;let S=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,t.setRenderTarget(n,0,s),t.render(e,r),t.setRenderTarget(n,1,s),t.render(e,a),t.setRenderTarget(n,2,s),t.render(e,o),t.setRenderTarget(n,3,s),t.render(e,c),t.setRenderTarget(n,4,s),t.render(e,l),n.texture.generateMipmaps=S,t.setRenderTarget(n,5,s),t.render(e,h),t.setRenderTarget(f,d,m),t.xr.enabled=x,n.texture.needsPMREMUpdate=!0}},ga=class extends Hn{constructor(t,e,n,s,r,a,o,c,l,h){t=t!==void 0?t:[],e=e!==void 0?e:hr,super(t,e,n,s,r,a,o,c,l,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},Kc=class extends Fi{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},s=[n,n,n,n,n,n];e.encoding!==void 0&&(kr("THREE.WebGLCubeRenderTarget: option.encoding has been replaced by option.colorSpace."),e.colorSpace=e.encoding===Es?nn:ti),this.texture=new ga(s,e.mapping,e.wrapS,e.wrapT,e.magFilter,e.minFilter,e.format,e.type,e.anisotropy,e.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.generateMipmaps=e.generateMipmaps!==void 0?e.generateMipmaps:!1,this.texture.minFilter=e.minFilter!==void 0?e.minFilter:Qn}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},s=new Le(5,5,5),r=new Mn({name:"CubemapFromEquirect",uniforms:dr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:wn,blending:Ki});r.uniforms.tEquirect.value=e;let a=new De(s,r),o=e.minFilter;return e.minFilter===Wr&&(e.minFilter=Qn),new Jc(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e,n,s){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,s);t.setRenderTarget(r)}},Pc=new O,Np=new O,Fp=new Te,Li=class{constructor(t=new O(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,s){return this.normal.set(t,e,n),this.constant=s,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let s=Pc.subVectors(n,e).cross(Np.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(s,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e){let n=t.delta(Pc),s=this.normal.dot(n);if(s===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let r=-(t.start.dot(this.normal)+this.constant)/s;return r<0||r>1?null:e.copy(t.start).addScaledVector(n,r)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||Fp.getNormalMatrix(t),s=this.coplanarPoint(Pc).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}},xs=new is,Yo=new O,Jr=class{constructor(t=new Li,e=new Li,n=new Li,s=new Li,r=new Li,a=new Li){this.planes=[t,e,n,s,r,a]}set(t,e,n,s,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=Ui){let n=this.planes,s=t.elements,r=s[0],a=s[1],o=s[2],c=s[3],l=s[4],h=s[5],f=s[6],d=s[7],m=s[8],x=s[9],S=s[10],_=s[11],g=s[12],A=s[13],M=s[14],N=s[15];if(n[0].setComponents(c-r,d-l,_-m,N-g).normalize(),n[1].setComponents(c+r,d+l,_+m,N+g).normalize(),n[2].setComponents(c+a,d+h,_+x,N+A).normalize(),n[3].setComponents(c-a,d-h,_-x,N-A).normalize(),n[4].setComponents(c-o,d-f,_-S,N-M).normalize(),e===Ui)n[5].setComponents(c+o,d+f,_+S,N+M).normalize();else if(e===ca)n[5].setComponents(o,f,S,M).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),xs.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),xs.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(xs)}intersectsSprite(t){return xs.center.set(0,0,0),xs.radius=.7071067811865476,xs.applyMatrix4(t.matrixWorld),this.intersectsSphere(xs)}intersectsSphere(t){let e=this.planes,n=t.center,s=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let s=e[n];if(Yo.x=s.normal.x>0?t.max.x:t.min.x,Yo.y=s.normal.y>0?t.max.y:t.min.y,Yo.z=s.normal.z>0?t.max.z:t.min.z,s.distanceToPoint(Yo)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};function Pf(){let i=null,t=!1,e=null,n=null;function s(r,a){e(r,a),n=i.requestAnimationFrame(s)}return{start:function(){t!==!0&&e!==null&&(n=i.requestAnimationFrame(s),t=!0)},stop:function(){i.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){i=r}}}function Op(i,t){let e=t.isWebGL2,n=new WeakMap;function s(l,h){let f=l.array,d=l.usage,m=f.byteLength,x=i.createBuffer();i.bindBuffer(h,x),i.bufferData(h,f,d),l.onUploadCallback();let S;if(f instanceof Float32Array)S=i.FLOAT;else if(f instanceof Uint16Array)if(l.isFloat16BufferAttribute)if(e)S=i.HALF_FLOAT;else throw new Error("THREE.WebGLAttributes: Usage of Float16BufferAttribute requires WebGL2.");else S=i.UNSIGNED_SHORT;else if(f instanceof Int16Array)S=i.SHORT;else if(f instanceof Uint32Array)S=i.UNSIGNED_INT;else if(f instanceof Int32Array)S=i.INT;else if(f instanceof Int8Array)S=i.BYTE;else if(f instanceof Uint8Array)S=i.UNSIGNED_BYTE;else if(f instanceof Uint8ClampedArray)S=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+f);return{buffer:x,type:S,bytesPerElement:f.BYTES_PER_ELEMENT,version:l.version,size:m}}function r(l,h,f){let d=h.array,m=h._updateRange,x=h.updateRanges;if(i.bindBuffer(f,l),m.count===-1&&x.length===0&&i.bufferSubData(f,0,d),x.length!==0){for(let S=0,_=x.length;S<_;S++){let g=x[S];e?i.bufferSubData(f,g.start*d.BYTES_PER_ELEMENT,d,g.start,g.count):i.bufferSubData(f,g.start*d.BYTES_PER_ELEMENT,d.subarray(g.start,g.start+g.count))}h.clearUpdateRanges()}m.count!==-1&&(e?i.bufferSubData(f,m.offset*d.BYTES_PER_ELEMENT,d,m.offset,m.count):i.bufferSubData(f,m.offset*d.BYTES_PER_ELEMENT,d.subarray(m.offset,m.offset+m.count)),m.count=-1),h.onUploadCallback()}function a(l){return l.isInterleavedBufferAttribute&&(l=l.data),n.get(l)}function o(l){l.isInterleavedBufferAttribute&&(l=l.data);let h=n.get(l);h&&(i.deleteBuffer(h.buffer),n.delete(l))}function c(l,h){if(l.isGLBufferAttribute){let d=n.get(l);(!d||d.version<l.version)&&n.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}l.isInterleavedBufferAttribute&&(l=l.data);let f=n.get(l);if(f===void 0)n.set(l,s(l,h));else if(f.version<l.version){if(f.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");r(f.buffer,l,h),f.version=l.version}}return{get:a,remove:o,update:c}}var gn=class i extends je{constructor(t=1,e=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:s};let r=t/2,a=e/2,o=Math.floor(n),c=Math.floor(s),l=o+1,h=c+1,f=t/o,d=e/c,m=[],x=[],S=[],_=[];for(let g=0;g<h;g++){let A=g*d-a;for(let M=0;M<l;M++){let N=M*f-r;x.push(N,-A,0),S.push(0,0,1),_.push(M/o),_.push(1-g/c)}}for(let g=0;g<c;g++)for(let A=0;A<o;A++){let M=A+l*g,N=A+l*(g+1),W=A+1+l*(g+1),F=A+1+l*g;m.push(M,N,F),m.push(N,W,F)}this.setIndex(m),this.setAttribute("position",new de(x,3)),this.setAttribute("normal",new de(S,3)),this.setAttribute("uv",new de(_,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.widthSegments,t.heightSegments)}},Bp=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,zp=`#ifdef USE_ALPHAHASH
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
#endif`,kp=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Hp=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Gp=`#ifdef USE_ALPHATEST
	if ( diffuseColor.a < alphaTest ) discard;
#endif`,Vp=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Wp=`#ifdef USE_AOMAP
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
#endif`,Xp=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Yp=`#ifdef USE_BATCHING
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
#endif`,qp=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( batchId );
#endif`,Zp=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,$p=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Jp=`float G_BlinnPhong_Implicit( ) {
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
} // validated`,Kp=`#ifdef USE_IRIDESCENCE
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
#endif`,jp=`#ifdef USE_BUMPMAP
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
#endif`,Qp=`#if NUM_CLIPPING_PLANES > 0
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
#endif`,tm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,em=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,nm=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,im=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,sm=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,rm=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	varying vec3 vColor;
#endif`,om=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif`,am=`#define PI 3.141592653589793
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
} // validated`,cm=`#ifdef ENVMAP_TYPE_CUBE_UV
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
#endif`,lm=`vec3 transformedNormal = objectNormal;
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
#endif`,hm=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,um=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,fm=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,dm=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,pm="gl_FragColor = linearToOutputTexel( gl_FragColor );",mm=`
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
}`,gm=`#ifdef USE_ENVMAP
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
#endif`,_m=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,xm=`#ifdef USE_ENVMAP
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
#endif`,vm=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,ym=`#ifdef USE_ENVMAP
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
#endif`,Mm=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Sm=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,bm=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Em=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,wm=`#ifdef USE_GRADIENTMAP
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
}`,Tm=`#ifdef USE_LIGHTMAP
	vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
	vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
	reflectedLight.indirectDiffuse += lightMapIrradiance;
#endif`,Am=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Rm=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Cm=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Pm=`uniform bool receiveShadow;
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
#endif`,Im=`#ifdef USE_ENVMAP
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
#endif`,Lm=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Um=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Dm=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Nm=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Fm=`PhysicalMaterial material;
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
#endif`,Om=`struct PhysicalMaterial {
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
}`,Bm=`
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
#endif`,zm=`#if defined( RE_IndirectDiffuse )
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
#endif`,km=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Hm=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	gl_FragDepthEXT = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Gm=`#if defined( USE_LOGDEPTHBUF ) && defined( USE_LOGDEPTHBUF_EXT )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Vm=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		varying float vFragDepth;
		varying float vIsPerspective;
	#else
		uniform float logDepthBufFC;
	#endif
#endif`,Wm=`#ifdef USE_LOGDEPTHBUF
	#ifdef USE_LOGDEPTHBUF_EXT
		vFragDepth = 1.0 + gl_Position.w;
		vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
	#else
		if ( isPerspectiveMatrix( projectionMatrix ) ) {
			gl_Position.z = log2( max( EPSILON, gl_Position.w + 1.0 ) ) * logDepthBufFC - 1.0;
			gl_Position.z *= gl_Position.w;
		}
	#endif
#endif`,Xm=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = vec4( mix( pow( sampledDiffuseColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), sampledDiffuseColor.rgb * 0.0773993808, vec3( lessThanEqual( sampledDiffuseColor.rgb, vec3( 0.04045 ) ) ) ), sampledDiffuseColor.w );
	
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Ym=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,qm=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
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
#endif`,Zm=`#if defined( USE_POINTS_UV )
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
#endif`,$m=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Jm=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Km=`#if defined( USE_MORPHCOLORS ) && defined( MORPHTARGETS_TEXTURE )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,jm=`#ifdef USE_MORPHNORMALS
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
#endif`,Qm=`#ifdef USE_MORPHTARGETS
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
#endif`,t0=`#ifdef USE_MORPHTARGETS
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
#endif`,e0=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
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
vec3 nonPerturbedNormal = normal;`,n0=`#ifdef USE_NORMALMAP_OBJECTSPACE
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
#endif`,i0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,s0=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,r0=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,o0=`#ifdef USE_NORMALMAP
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
#endif`,a0=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,c0=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,l0=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,h0=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,u0=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,f0=`vec3 packNormalToRGB( const in vec3 normal ) {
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
}`,d0=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,p0=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,m0=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,g0=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,_0=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,x0=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,v0=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,y0=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,M0=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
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
#endif`,S0=`float getShadowMask() {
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
}`,b0=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,E0=`#ifdef USE_SKINNING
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
#endif`,w0=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,T0=`#ifdef USE_SKINNING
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
#endif`,A0=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,R0=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,C0=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,P0=`#ifndef saturate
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
vec3 CustomToneMapping( vec3 color ) { return color; }`,I0=`#ifdef USE_TRANSMISSION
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
#endif`,L0=`#ifdef USE_TRANSMISSION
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
#endif`,U0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,D0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,N0=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,F0=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,O0=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,B0=`uniform sampler2D t2D;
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
}`,z0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,k0=`#ifdef ENVMAP_TYPE_CUBE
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
}`,H0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,G0=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,V0=`#include <common>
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
}`,W0=`#if DEPTH_PACKING == 3200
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
}`,X0=`#define DISTANCE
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
}`,Y0=`#define DISTANCE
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
}`,q0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Z0=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,$0=`uniform float scale;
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
}`,J0=`uniform vec3 diffuse;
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
}`,K0=`#include <common>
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
}`,j0=`uniform vec3 diffuse;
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
}`,Q0=`#define LAMBERT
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
}`,tg=`#define LAMBERT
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
}`,eg=`#define MATCAP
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
}`,ng=`#define MATCAP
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
}`,ig=`#define NORMAL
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
}`,sg=`#define NORMAL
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
}`,rg=`#define PHONG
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
}`,og=`#define PHONG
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
}`,ag=`#define STANDARD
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
}`,cg=`#define STANDARD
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
}`,lg=`#define TOON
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
}`,hg=`#define TOON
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
}`,ug=`uniform float size;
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
}`,fg=`uniform vec3 diffuse;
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
}`,dg=`#include <common>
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
}`,pg=`uniform vec3 color;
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
}`,mg=`uniform float rotation;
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
}`,gg=`uniform vec3 diffuse;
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
}`,xe={alphahash_fragment:Bp,alphahash_pars_fragment:zp,alphamap_fragment:kp,alphamap_pars_fragment:Hp,alphatest_fragment:Gp,alphatest_pars_fragment:Vp,aomap_fragment:Wp,aomap_pars_fragment:Xp,batching_pars_vertex:Yp,batching_vertex:qp,begin_vertex:Zp,beginnormal_vertex:$p,bsdfs:Jp,iridescence_fragment:Kp,bumpmap_pars_fragment:jp,clipping_planes_fragment:Qp,clipping_planes_pars_fragment:tm,clipping_planes_pars_vertex:em,clipping_planes_vertex:nm,color_fragment:im,color_pars_fragment:sm,color_pars_vertex:rm,color_vertex:om,common:am,cube_uv_reflection_fragment:cm,defaultnormal_vertex:lm,displacementmap_pars_vertex:hm,displacementmap_vertex:um,emissivemap_fragment:fm,emissivemap_pars_fragment:dm,colorspace_fragment:pm,colorspace_pars_fragment:mm,envmap_fragment:gm,envmap_common_pars_fragment:_m,envmap_pars_fragment:xm,envmap_pars_vertex:vm,envmap_physical_pars_fragment:Im,envmap_vertex:ym,fog_vertex:Mm,fog_pars_vertex:Sm,fog_fragment:bm,fog_pars_fragment:Em,gradientmap_pars_fragment:wm,lightmap_fragment:Tm,lightmap_pars_fragment:Am,lights_lambert_fragment:Rm,lights_lambert_pars_fragment:Cm,lights_pars_begin:Pm,lights_toon_fragment:Lm,lights_toon_pars_fragment:Um,lights_phong_fragment:Dm,lights_phong_pars_fragment:Nm,lights_physical_fragment:Fm,lights_physical_pars_fragment:Om,lights_fragment_begin:Bm,lights_fragment_maps:zm,lights_fragment_end:km,logdepthbuf_fragment:Hm,logdepthbuf_pars_fragment:Gm,logdepthbuf_pars_vertex:Vm,logdepthbuf_vertex:Wm,map_fragment:Xm,map_pars_fragment:Ym,map_particle_fragment:qm,map_particle_pars_fragment:Zm,metalnessmap_fragment:$m,metalnessmap_pars_fragment:Jm,morphcolor_vertex:Km,morphnormal_vertex:jm,morphtarget_pars_vertex:Qm,morphtarget_vertex:t0,normal_fragment_begin:e0,normal_fragment_maps:n0,normal_pars_fragment:i0,normal_pars_vertex:s0,normal_vertex:r0,normalmap_pars_fragment:o0,clearcoat_normal_fragment_begin:a0,clearcoat_normal_fragment_maps:c0,clearcoat_pars_fragment:l0,iridescence_pars_fragment:h0,opaque_fragment:u0,packing:f0,premultiplied_alpha_fragment:d0,project_vertex:p0,dithering_fragment:m0,dithering_pars_fragment:g0,roughnessmap_fragment:_0,roughnessmap_pars_fragment:x0,shadowmap_pars_fragment:v0,shadowmap_pars_vertex:y0,shadowmap_vertex:M0,shadowmask_pars_fragment:S0,skinbase_vertex:b0,skinning_pars_vertex:E0,skinning_vertex:w0,skinnormal_vertex:T0,specularmap_fragment:A0,specularmap_pars_fragment:R0,tonemapping_fragment:C0,tonemapping_pars_fragment:P0,transmission_fragment:I0,transmission_pars_fragment:L0,uv_pars_fragment:U0,uv_pars_vertex:D0,uv_vertex:N0,worldpos_vertex:F0,background_vert:O0,background_frag:B0,backgroundCube_vert:z0,backgroundCube_frag:k0,cube_vert:H0,cube_frag:G0,depth_vert:V0,depth_frag:W0,distanceRGBA_vert:X0,distanceRGBA_frag:Y0,equirect_vert:q0,equirect_frag:Z0,linedashed_vert:$0,linedashed_frag:J0,meshbasic_vert:K0,meshbasic_frag:j0,meshlambert_vert:Q0,meshlambert_frag:tg,meshmatcap_vert:eg,meshmatcap_frag:ng,meshnormal_vert:ig,meshnormal_frag:sg,meshphong_vert:rg,meshphong_frag:og,meshphysical_vert:ag,meshphysical_frag:cg,meshtoon_vert:lg,meshtoon_frag:hg,points_vert:ug,points_frag:fg,shadow_vert:dg,shadow_frag:pg,sprite_vert:mg,sprite_frag:gg},Pt={common:{diffuse:{value:new fe(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Te},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Te}},envmap:{envMap:{value:null},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Te}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Te}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Te},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Te},normalScale:{value:new Mt(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Te},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Te}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Te}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Te}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new fe(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new fe(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0},uvTransform:{value:new Te}},sprite:{diffuse:{value:new fe(16777215)},opacity:{value:1},center:{value:new Mt(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Te},alphaMap:{value:null},alphaMapTransform:{value:new Te},alphaTest:{value:0}}},yi={basic:{uniforms:In([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.fog]),vertexShader:xe.meshbasic_vert,fragmentShader:xe.meshbasic_frag},lambert:{uniforms:In([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new fe(0)}}]),vertexShader:xe.meshlambert_vert,fragmentShader:xe.meshlambert_frag},phong:{uniforms:In([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new fe(0)},specular:{value:new fe(1118481)},shininess:{value:30}}]),vertexShader:xe.meshphong_vert,fragmentShader:xe.meshphong_frag},standard:{uniforms:In([Pt.common,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.roughnessmap,Pt.metalnessmap,Pt.fog,Pt.lights,{emissive:{value:new fe(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:xe.meshphysical_vert,fragmentShader:xe.meshphysical_frag},toon:{uniforms:In([Pt.common,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.gradientmap,Pt.fog,Pt.lights,{emissive:{value:new fe(0)}}]),vertexShader:xe.meshtoon_vert,fragmentShader:xe.meshtoon_frag},matcap:{uniforms:In([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,{matcap:{value:null}}]),vertexShader:xe.meshmatcap_vert,fragmentShader:xe.meshmatcap_frag},points:{uniforms:In([Pt.points,Pt.fog]),vertexShader:xe.points_vert,fragmentShader:xe.points_frag},dashed:{uniforms:In([Pt.common,Pt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:xe.linedashed_vert,fragmentShader:xe.linedashed_frag},depth:{uniforms:In([Pt.common,Pt.displacementmap]),vertexShader:xe.depth_vert,fragmentShader:xe.depth_frag},normal:{uniforms:In([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,{opacity:{value:1}}]),vertexShader:xe.meshnormal_vert,fragmentShader:xe.meshnormal_frag},sprite:{uniforms:In([Pt.sprite,Pt.fog]),vertexShader:xe.sprite_vert,fragmentShader:xe.sprite_frag},background:{uniforms:{uvTransform:{value:new Te},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:xe.background_vert,fragmentShader:xe.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1}},vertexShader:xe.backgroundCube_vert,fragmentShader:xe.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:xe.cube_vert,fragmentShader:xe.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:xe.equirect_vert,fragmentShader:xe.equirect_frag},distanceRGBA:{uniforms:In([Pt.common,Pt.displacementmap,{referencePosition:{value:new O},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:xe.distanceRGBA_vert,fragmentShader:xe.distanceRGBA_frag},shadow:{uniforms:In([Pt.lights,Pt.fog,{color:{value:new fe(0)},opacity:{value:1}}]),vertexShader:xe.shadow_vert,fragmentShader:xe.shadow_frag}};yi.physical={uniforms:In([yi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Te},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Te},clearcoatNormalScale:{value:new Mt(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Te},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Te},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Te},sheen:{value:0},sheenColor:{value:new fe(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Te},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Te},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Te},transmissionSamplerSize:{value:new Mt},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Te},attenuationDistance:{value:0},attenuationColor:{value:new fe(0)},specularColor:{value:new fe(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Te},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Te},anisotropyVector:{value:new Mt},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Te}}]),vertexShader:xe.meshphysical_vert,fragmentShader:xe.meshphysical_frag};var qo={r:0,b:0,g:0};function _g(i,t,e,n,s,r,a){let o=new fe(0),c=r===!0?0:1,l,h,f=null,d=0,m=null;function x(_,g){let A=!1,M=g.isScene===!0?g.background:null;M&&M.isTexture&&(M=(g.backgroundBlurriness>0?e:t).get(M)),M===null?S(o,c):M&&M.isColor&&(S(M,1),A=!0);let N=i.xr.getEnvironmentBlendMode();N==="additive"?n.buffers.color.setClear(0,0,0,1,a):N==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,a),(i.autoClear||A)&&i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil),M&&(M.isCubeTexture||M.mapping===Da)?(h===void 0&&(h=new De(new Le(1,1,1),new Mn({name:"BackgroundCubeMaterial",uniforms:dr(yi.backgroundCube.uniforms),vertexShader:yi.backgroundCube.vertexShader,fragmentShader:yi.backgroundCube.fragmentShader,side:wn,depthTest:!1,depthWrite:!1,fog:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(W,F,z){this.matrixWorld.copyPosition(z.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),s.update(h)),h.material.uniforms.envMap.value=M,h.material.uniforms.flipEnvMap.value=M.isCubeTexture&&M.isRenderTargetTexture===!1?-1:1,h.material.uniforms.backgroundBlurriness.value=g.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=g.backgroundIntensity,h.material.toneMapped=ke.getTransfer(M.colorSpace)!==Ye,(f!==M||d!==M.version||m!==i.toneMapping)&&(h.material.needsUpdate=!0,f=M,d=M.version,m=i.toneMapping),h.layers.enableAll(),_.unshift(h,h.geometry,h.material,0,0,null)):M&&M.isTexture&&(l===void 0&&(l=new De(new gn(2,2),new Mn({name:"BackgroundMaterial",uniforms:dr(yi.background.uniforms),vertexShader:yi.background.vertexShader,fragmentShader:yi.background.fragmentShader,side:es,depthTest:!1,depthWrite:!1,fog:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),s.update(l)),l.material.uniforms.t2D.value=M,l.material.uniforms.backgroundIntensity.value=g.backgroundIntensity,l.material.toneMapped=ke.getTransfer(M.colorSpace)!==Ye,M.matrixAutoUpdate===!0&&M.updateMatrix(),l.material.uniforms.uvTransform.value.copy(M.matrix),(f!==M||d!==M.version||m!==i.toneMapping)&&(l.material.needsUpdate=!0,f=M,d=M.version,m=i.toneMapping),l.layers.enableAll(),_.unshift(l,l.geometry,l.material,0,0,null))}function S(_,g){_.getRGB(qo,Cf(i)),n.buffers.color.setClear(qo.r,qo.g,qo.b,g,a)}return{getClearColor:function(){return o},setClearColor:function(_,g=1){o.set(_),c=g,S(o,c)},getClearAlpha:function(){return c},setClearAlpha:function(_){c=_,S(o,c)},render:x}}function xg(i,t,e,n){let s=i.getParameter(i.MAX_VERTEX_ATTRIBS),r=n.isWebGL2?null:t.get("OES_vertex_array_object"),a=n.isWebGL2||r!==null,o={},c=_(null),l=c,h=!1;function f(X,j,tt,nt,ft){let it=!1;if(a){let ct=S(nt,tt,j);l!==ct&&(l=ct,m(l.object)),it=g(X,nt,tt,ft),it&&A(X,nt,tt,ft)}else{let ct=j.wireframe===!0;(l.geometry!==nt.id||l.program!==tt.id||l.wireframe!==ct)&&(l.geometry=nt.id,l.program=tt.id,l.wireframe=ct,it=!0)}ft!==null&&e.update(ft,i.ELEMENT_ARRAY_BUFFER),(it||h)&&(h=!1,K(X,j,tt,nt),ft!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(ft).buffer))}function d(){return n.isWebGL2?i.createVertexArray():r.createVertexArrayOES()}function m(X){return n.isWebGL2?i.bindVertexArray(X):r.bindVertexArrayOES(X)}function x(X){return n.isWebGL2?i.deleteVertexArray(X):r.deleteVertexArrayOES(X)}function S(X,j,tt){let nt=tt.wireframe===!0,ft=o[X.id];ft===void 0&&(ft={},o[X.id]=ft);let it=ft[j.id];it===void 0&&(it={},ft[j.id]=it);let ct=it[nt];return ct===void 0&&(ct=_(d()),it[nt]=ct),ct}function _(X){let j=[],tt=[],nt=[];for(let ft=0;ft<s;ft++)j[ft]=0,tt[ft]=0,nt[ft]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:j,enabledAttributes:tt,attributeDivisors:nt,object:X,attributes:{},index:null}}function g(X,j,tt,nt){let ft=l.attributes,it=j.attributes,ct=0,lt=tt.getAttributes();for(let Dt in lt)if(lt[Dt].location>=0){let ut=ft[Dt],Nt=it[Dt];if(Nt===void 0&&(Dt==="instanceMatrix"&&X.instanceMatrix&&(Nt=X.instanceMatrix),Dt==="instanceColor"&&X.instanceColor&&(Nt=X.instanceColor)),ut===void 0||ut.attribute!==Nt||Nt&&ut.data!==Nt.data)return!0;ct++}return l.attributesNum!==ct||l.index!==nt}function A(X,j,tt,nt){let ft={},it=j.attributes,ct=0,lt=tt.getAttributes();for(let Dt in lt)if(lt[Dt].location>=0){let ut=it[Dt];ut===void 0&&(Dt==="instanceMatrix"&&X.instanceMatrix&&(ut=X.instanceMatrix),Dt==="instanceColor"&&X.instanceColor&&(ut=X.instanceColor));let Nt={};Nt.attribute=ut,ut&&ut.data&&(Nt.data=ut.data),ft[Dt]=Nt,ct++}l.attributes=ft,l.attributesNum=ct,l.index=nt}function M(){let X=l.newAttributes;for(let j=0,tt=X.length;j<tt;j++)X[j]=0}function N(X){W(X,0)}function W(X,j){let tt=l.newAttributes,nt=l.enabledAttributes,ft=l.attributeDivisors;tt[X]=1,nt[X]===0&&(i.enableVertexAttribArray(X),nt[X]=1),ft[X]!==j&&((n.isWebGL2?i:t.get("ANGLE_instanced_arrays"))[n.isWebGL2?"vertexAttribDivisor":"vertexAttribDivisorANGLE"](X,j),ft[X]=j)}function F(){let X=l.newAttributes,j=l.enabledAttributes;for(let tt=0,nt=j.length;tt<nt;tt++)j[tt]!==X[tt]&&(i.disableVertexAttribArray(tt),j[tt]=0)}function z(X,j,tt,nt,ft,it,ct){ct===!0?i.vertexAttribIPointer(X,j,tt,ft,it):i.vertexAttribPointer(X,j,tt,nt,ft,it)}function K(X,j,tt,nt){if(n.isWebGL2===!1&&(X.isInstancedMesh||nt.isInstancedBufferGeometry)&&t.get("ANGLE_instanced_arrays")===null)return;M();let ft=nt.attributes,it=tt.getAttributes(),ct=j.defaultAttributeValues;for(let lt in it){let Dt=it[lt];if(Dt.location>=0){let st=ft[lt];if(st===void 0&&(lt==="instanceMatrix"&&X.instanceMatrix&&(st=X.instanceMatrix),lt==="instanceColor"&&X.instanceColor&&(st=X.instanceColor)),st!==void 0){let ut=st.normalized,Nt=st.itemSize,Ot=e.get(st);if(Ot===void 0)continue;let Bt=Ot.buffer,se=Ot.type,Jt=Ot.bytesPerElement,Vt=n.isWebGL2===!0&&(se===i.INT||se===i.UNSIGNED_INT||st.gpuType===_f);if(st.isInterleavedBufferAttribute){let ce=st.data,k=ce.stride,Tt=st.offset;if(ce.isInstancedInterleavedBuffer){for(let rt=0;rt<Dt.locationSize;rt++)W(Dt.location+rt,ce.meshPerAttribute);X.isInstancedMesh!==!0&&nt._maxInstanceCount===void 0&&(nt._maxInstanceCount=ce.meshPerAttribute*ce.count)}else for(let rt=0;rt<Dt.locationSize;rt++)N(Dt.location+rt);i.bindBuffer(i.ARRAY_BUFFER,Bt);for(let rt=0;rt<Dt.locationSize;rt++)z(Dt.location+rt,Nt/Dt.locationSize,se,ut,k*Jt,(Tt+Nt/Dt.locationSize*rt)*Jt,Vt)}else{if(st.isInstancedBufferAttribute){for(let ce=0;ce<Dt.locationSize;ce++)W(Dt.location+ce,st.meshPerAttribute);X.isInstancedMesh!==!0&&nt._maxInstanceCount===void 0&&(nt._maxInstanceCount=st.meshPerAttribute*st.count)}else for(let ce=0;ce<Dt.locationSize;ce++)N(Dt.location+ce);i.bindBuffer(i.ARRAY_BUFFER,Bt);for(let ce=0;ce<Dt.locationSize;ce++)z(Dt.location+ce,Nt/Dt.locationSize,se,ut,Nt*Jt,Nt/Dt.locationSize*ce*Jt,Vt)}}else if(ct!==void 0){let ut=ct[lt];if(ut!==void 0)switch(ut.length){case 2:i.vertexAttrib2fv(Dt.location,ut);break;case 3:i.vertexAttrib3fv(Dt.location,ut);break;case 4:i.vertexAttrib4fv(Dt.location,ut);break;default:i.vertexAttrib1fv(Dt.location,ut)}}}}F()}function w(){ot();for(let X in o){let j=o[X];for(let tt in j){let nt=j[tt];for(let ft in nt)x(nt[ft].object),delete nt[ft];delete j[tt]}delete o[X]}}function U(X){if(o[X.id]===void 0)return;let j=o[X.id];for(let tt in j){let nt=j[tt];for(let ft in nt)x(nt[ft].object),delete nt[ft];delete j[tt]}delete o[X.id]}function $(X){for(let j in o){let tt=o[j];if(tt[X.id]===void 0)continue;let nt=tt[X.id];for(let ft in nt)x(nt[ft].object),delete nt[ft];delete tt[X.id]}}function ot(){yt(),h=!0,l!==c&&(l=c,m(l.object))}function yt(){c.geometry=null,c.program=null,c.wireframe=!1}return{setup:f,reset:ot,resetDefaultState:yt,dispose:w,releaseStatesOfGeometry:U,releaseStatesOfProgram:$,initAttributes:M,enableAttribute:N,disableUnusedAttributes:F}}function vg(i,t,e,n){let s=n.isWebGL2,r;function a(h){r=h}function o(h,f){i.drawArrays(r,h,f),e.update(f,r,1)}function c(h,f,d){if(d===0)return;let m,x;if(s)m=i,x="drawArraysInstanced";else if(m=t.get("ANGLE_instanced_arrays"),x="drawArraysInstancedANGLE",m===null){console.error("THREE.WebGLBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}m[x](r,h,f,d),e.update(f,r,d)}function l(h,f,d){if(d===0)return;let m=t.get("WEBGL_multi_draw");if(m===null)for(let x=0;x<d;x++)this.render(h[x],f[x]);else{m.multiDrawArraysWEBGL(r,h,0,f,0,d);let x=0;for(let S=0;S<d;S++)x+=f[S];e.update(x,r,1)}}this.setMode=a,this.render=o,this.renderInstances=c,this.renderMultiDraw=l}function yg(i,t,e){let n;function s(){if(n!==void 0)return n;if(t.has("EXT_texture_filter_anisotropic")===!0){let z=t.get("EXT_texture_filter_anisotropic");n=i.getParameter(z.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else n=0;return n}function r(z){if(z==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";z="mediump"}return z==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let a=typeof WebGL2RenderingContext<"u"&&i.constructor.name==="WebGL2RenderingContext",o=e.precision!==void 0?e.precision:"highp",c=r(o);c!==o&&(console.warn("THREE.WebGLRenderer:",o,"not supported, using",c,"instead."),o=c);let l=a||t.has("WEBGL_draw_buffers"),h=e.logarithmicDepthBuffer===!0,f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),d=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),m=i.getParameter(i.MAX_TEXTURE_SIZE),x=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),S=i.getParameter(i.MAX_VERTEX_ATTRIBS),_=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),g=i.getParameter(i.MAX_VARYING_VECTORS),A=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),M=d>0,N=a||t.has("OES_texture_float"),W=M&&N,F=a?i.getParameter(i.MAX_SAMPLES):0;return{isWebGL2:a,drawBuffers:l,getMaxAnisotropy:s,getMaxPrecision:r,precision:o,logarithmicDepthBuffer:h,maxTextures:f,maxVertexTextures:d,maxTextureSize:m,maxCubemapSize:x,maxAttributes:S,maxVertexUniforms:_,maxVaryings:g,maxFragmentUniforms:A,vertexTextures:M,floatFragmentTextures:N,floatVertexTextures:W,maxSamples:F}}function Mg(i){let t=this,e=null,n=0,s=!1,r=!1,a=new Li,o=new Te,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(f,d){let m=f.length!==0||d||n!==0||s;return s=d,n=f.length,m},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,d){e=h(f,d,0)},this.setState=function(f,d,m){let x=f.clippingPlanes,S=f.clipIntersection,_=f.clipShadows,g=i.get(f);if(!s||x===null||x.length===0||r&&!_)r?h(null):l();else{let A=r?0:n,M=A*4,N=g.clippingState||null;c.value=N,N=h(x,d,M,m);for(let W=0;W!==M;++W)N[W]=e[W];g.clippingState=N,this.numIntersection=S?this.numPlanes:0,this.numPlanes+=A}};function l(){c.value!==e&&(c.value=e,c.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function h(f,d,m,x){let S=f!==null?f.length:0,_=null;if(S!==0){if(_=c.value,x!==!0||_===null){let g=m+S*4,A=d.matrixWorldInverse;o.getNormalMatrix(A),(_===null||_.length<g)&&(_=new Float32Array(g));for(let M=0,N=m;M!==S;++M,N+=4)a.copy(f[M]).applyMatrix4(A,o),a.normal.toArray(_,N),_[N+3]=a.constant}c.value=_,c.needsUpdate=!0}return t.numPlanes=S,t.numIntersection=0,_}}function Sg(i){let t=new WeakMap;function e(a,o){return o===Vc?a.mapping=hr:o===Wc&&(a.mapping=ur),a}function n(a){if(a&&a.isTexture){let o=a.mapping;if(o===Vc||o===Wc)if(t.has(a)){let c=t.get(a).texture;return e(c,a.mapping)}else{let c=a.image;if(c&&c.height>0){let l=new Kc(c.height/2);return l.fromEquirectangularTexture(i,a),t.set(a,l),a.addEventListener("dispose",s),e(l.texture,a.mapping)}else return null}}return a}function s(a){let o=a.target;o.removeEventListener("dispose",s);let c=t.get(o);c!==void 0&&(t.delete(o),c.dispose())}function r(){t=new WeakMap}return{get:n,dispose:r}}var _a=class extends ma{constructor(t=-1,e=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-t,a=n+t,o=s+e,c=s-e;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,a=r+l*this.view.width,o-=h*this.view.offsetY,c=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,c,this.near,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},ir=4,Uu=[.125,.215,.35,.446,.526,.582],Ms=20,Ic=new _a,Du=new fe,Lc=null,Uc=0,Dc=0,vs=(1+Math.sqrt(5))/2,Qs=1/vs,Nu=[new O(1,1,1),new O(-1,1,1),new O(1,1,-1),new O(-1,1,-1),new O(0,vs,Qs),new O(0,vs,-Qs),new O(Qs,0,vs),new O(-Qs,0,vs),new O(vs,Qs,0),new O(-vs,Qs,0)],pr=class{constructor(t){this._renderer=t,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(t,e=0,n=.1,s=100){Lc=this._renderer.getRenderTarget(),Uc=this._renderer.getActiveCubeFace(),Dc=this._renderer.getActiveMipmapLevel(),this._setSize(256);let r=this._allocateTargets();return r.depthBuffer=!0,this._sceneToCubeUV(t,n,s,r),e>0&&this._blur(r,0,0,e),this._applyPMREM(r),this._cleanup(r),r}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Bu(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Ou(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(t){this._lodMax=Math.floor(Math.log2(t)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let t=0;t<this._lodPlanes.length;t++)this._lodPlanes[t].dispose()}_cleanup(t){this._renderer.setRenderTarget(Lc,Uc,Dc),t.scissorTest=!1,Zo(t,0,0,t.width,t.height)}_fromTexture(t,e){t.mapping===hr||t.mapping===ur?this._setSize(t.image.length===0?16:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4),Lc=this._renderer.getRenderTarget(),Uc=this._renderer.getActiveCubeFace(),Dc=this._renderer.getActiveMipmapLevel();let n=e||this._allocateTargets();return this._textureToCubeUV(t,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let t=3*Math.max(this._cubeSize,112),e=4*this._cubeSize,n={magFilter:Qn,minFilter:Qn,generateMipmaps:!1,type:Xr,format:fi,colorSpace:Ni,depthBuffer:!1},s=Fu(t,e,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==t||this._pingPongRenderTarget.height!==e){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=Fu(t,e,n);let{_lodMax:r}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=bg(r)),this._blurMaterial=Eg(r,t,e)}return s}_compileMaterial(t){let e=new De(this._lodPlanes[0],t);this._renderer.compile(e,Ic)}_sceneToCubeUV(t,e,n,s){let o=new En(90,1,e,n),c=[1,-1,1,1,1,1],l=[1,1,1,-1,-1,-1],h=this._renderer,f=h.autoClear,d=h.toneMapping;h.getClearColor(Du),h.toneMapping=ji,h.autoClear=!1;let m=new Ts({name:"PMREM.Background",side:wn,depthWrite:!1,depthTest:!1}),x=new De(new Le,m),S=!1,_=t.background;_?_.isColor&&(m.color.copy(_),t.background=null,S=!0):(m.color.copy(Du),S=!0);for(let g=0;g<6;g++){let A=g%3;A===0?(o.up.set(0,c[g],0),o.lookAt(l[g],0,0)):A===1?(o.up.set(0,0,c[g]),o.lookAt(0,l[g],0)):(o.up.set(0,c[g],0),o.lookAt(0,0,l[g]));let M=this._cubeSize;Zo(s,A*M,g>2?M:0,M,M),h.setRenderTarget(s),S&&h.render(x,o),h.render(t,o)}x.geometry.dispose(),x.material.dispose(),h.toneMapping=d,h.autoClear=f,t.background=_}_textureToCubeUV(t,e){let n=this._renderer,s=t.mapping===hr||t.mapping===ur;s?(this._cubemapMaterial===null&&(this._cubemapMaterial=Bu()),this._cubemapMaterial.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=Ou());let r=s?this._cubemapMaterial:this._equirectMaterial,a=new De(this._lodPlanes[0],r),o=r.uniforms;o.envMap.value=t;let c=this._cubeSize;Zo(e,0,0,3*c,2*c),n.setRenderTarget(e),n.render(a,Ic)}_applyPMREM(t){let e=this._renderer,n=e.autoClear;e.autoClear=!1;for(let s=1;s<this._lodPlanes.length;s++){let r=Math.sqrt(this._sigmas[s]*this._sigmas[s]-this._sigmas[s-1]*this._sigmas[s-1]),a=Nu[(s-1)%Nu.length];this._blur(t,s-1,s,r,a)}e.autoClear=n}_blur(t,e,n,s,r){let a=this._pingPongRenderTarget;this._halfBlur(t,a,e,n,s,"latitudinal",r),this._halfBlur(a,t,n,n,s,"longitudinal",r)}_halfBlur(t,e,n,s,r,a,o){let c=this._renderer,l=this._blurMaterial;a!=="latitudinal"&&a!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let h=3,f=new De(this._lodPlanes[s],l),d=l.uniforms,m=this._sizeLods[n]-1,x=isFinite(r)?Math.PI/(2*m):2*Math.PI/(2*Ms-1),S=r/x,_=isFinite(r)?1+Math.floor(h*S):Ms;_>Ms&&console.warn(`sigmaRadians, ${r}, is too large and will clip, as it requested ${_} samples when the maximum is set to ${Ms}`);let g=[],A=0;for(let z=0;z<Ms;++z){let K=z/S,w=Math.exp(-K*K/2);g.push(w),z===0?A+=w:z<_&&(A+=2*w)}for(let z=0;z<g.length;z++)g[z]=g[z]/A;d.envMap.value=t.texture,d.samples.value=_,d.weights.value=g,d.latitudinal.value=a==="latitudinal",o&&(d.poleAxis.value=o);let{_lodMax:M}=this;d.dTheta.value=x,d.mipInt.value=M-n;let N=this._sizeLods[s],W=3*N*(s>M-ir?s-M+ir:0),F=4*(this._cubeSize-N);Zo(e,W,F,3*N,2*N),c.setRenderTarget(e),c.render(f,Ic)}};function bg(i){let t=[],e=[],n=[],s=i,r=i-ir+1+Uu.length;for(let a=0;a<r;a++){let o=Math.pow(2,s);e.push(o);let c=1/o;a>i-ir?c=Uu[a-i+ir-1]:a===0&&(c=0),n.push(c);let l=1/(o-2),h=-l,f=1+l,d=[h,h,f,h,f,f,h,h,f,f,h,f],m=6,x=6,S=3,_=2,g=1,A=new Float32Array(S*x*m),M=new Float32Array(_*x*m),N=new Float32Array(g*x*m);for(let F=0;F<m;F++){let z=F%3*2/3-1,K=F>2?0:-1,w=[z,K,0,z+2/3,K,0,z+2/3,K+1,0,z,K,0,z+2/3,K+1,0,z,K+1,0];A.set(w,S*x*F),M.set(d,_*x*F);let U=[F,F,F,F,F,F];N.set(U,g*x*F)}let W=new je;W.setAttribute("position",new yn(A,S)),W.setAttribute("uv",new yn(M,_)),W.setAttribute("faceIndex",new yn(N,g)),t.push(W),s>ir&&s--}return{lodPlanes:t,sizeLods:e,sigmas:n}}function Fu(i,t,e){let n=new Fi(i,t,e);return n.texture.mapping=Da,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function Zo(i,t,e,n,s){i.viewport.set(t,e,n,s),i.scissor.set(t,e,n,s)}function Eg(i,t,e){let n=new Float32Array(Ms),s=new O(0,1,0);return new Mn({name:"SphericalGaussianBlur",defines:{n:Ms,CUBEUV_TEXEL_WIDTH:1/t,CUBEUV_TEXEL_HEIGHT:1/e,CUBEUV_MAX_MIP:`${i}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:s}},vertexShader:zl(),fragmentShader:`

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
		`,blending:Ki,depthTest:!1,depthWrite:!1})}function Ou(){return new Mn({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:zl(),fragmentShader:`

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
		`,blending:Ki,depthTest:!1,depthWrite:!1})}function Bu(){return new Mn({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:zl(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:Ki,depthTest:!1,depthWrite:!1})}function zl(){return`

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
	`}function wg(i){let t=new WeakMap,e=null;function n(o){if(o&&o.isTexture){let c=o.mapping,l=c===Vc||c===Wc,h=c===hr||c===ur;if(l||h)if(o.isRenderTargetTexture&&o.needsPMREMUpdate===!0){o.needsPMREMUpdate=!1;let f=t.get(o);return e===null&&(e=new pr(i)),f=l?e.fromEquirectangular(o,f):e.fromCubemap(o,f),t.set(o,f),f.texture}else{if(t.has(o))return t.get(o).texture;{let f=o.image;if(l&&f&&f.height>0||h&&f&&s(f)){e===null&&(e=new pr(i));let d=l?e.fromEquirectangular(o):e.fromCubemap(o);return t.set(o,d),o.addEventListener("dispose",r),d.texture}else return null}}}return o}function s(o){let c=0,l=6;for(let h=0;h<l;h++)o[h]!==void 0&&c++;return c===l}function r(o){let c=o.target;c.removeEventListener("dispose",r);let l=t.get(c);l!==void 0&&(t.delete(c),l.dispose())}function a(){t=new WeakMap,e!==null&&(e.dispose(),e=null)}return{get:n,dispose:a}}function Tg(i){let t={};function e(n){if(t[n]!==void 0)return t[n];let s;switch(n){case"WEBGL_depth_texture":s=i.getExtension("WEBGL_depth_texture")||i.getExtension("MOZ_WEBGL_depth_texture")||i.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":s=i.getExtension("EXT_texture_filter_anisotropic")||i.getExtension("MOZ_EXT_texture_filter_anisotropic")||i.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":s=i.getExtension("WEBGL_compressed_texture_s3tc")||i.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":s=i.getExtension("WEBGL_compressed_texture_pvrtc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:s=i.getExtension(n)}return t[n]=s,s}return{has:function(n){return e(n)!==null},init:function(n){n.isWebGL2?(e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance")):(e("WEBGL_depth_texture"),e("OES_texture_float"),e("OES_texture_half_float"),e("OES_texture_half_float_linear"),e("OES_standard_derivatives"),e("OES_element_index_uint"),e("OES_vertex_array_object"),e("ANGLE_instanced_arrays")),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture")},get:function(n){let s=e(n);return s===null&&console.warn("THREE.WebGLRenderer: "+n+" extension not supported."),s}}}function Ag(i,t,e,n){let s={},r=new WeakMap;function a(f){let d=f.target;d.index!==null&&t.remove(d.index);for(let x in d.attributes)t.remove(d.attributes[x]);for(let x in d.morphAttributes){let S=d.morphAttributes[x];for(let _=0,g=S.length;_<g;_++)t.remove(S[_])}d.removeEventListener("dispose",a),delete s[d.id];let m=r.get(d);m&&(t.remove(m),r.delete(d)),n.releaseStatesOfGeometry(d),d.isInstancedBufferGeometry===!0&&delete d._maxInstanceCount,e.memory.geometries--}function o(f,d){return s[d.id]===!0||(d.addEventListener("dispose",a),s[d.id]=!0,e.memory.geometries++),d}function c(f){let d=f.attributes;for(let x in d)t.update(d[x],i.ARRAY_BUFFER);let m=f.morphAttributes;for(let x in m){let S=m[x];for(let _=0,g=S.length;_<g;_++)t.update(S[_],i.ARRAY_BUFFER)}}function l(f){let d=[],m=f.index,x=f.attributes.position,S=0;if(m!==null){let A=m.array;S=m.version;for(let M=0,N=A.length;M<N;M+=3){let W=A[M+0],F=A[M+1],z=A[M+2];d.push(W,F,F,z,z,W)}}else if(x!==void 0){let A=x.array;S=x.version;for(let M=0,N=A.length/3-1;M<N;M+=3){let W=M+0,F=M+1,z=M+2;d.push(W,F,F,z,z,W)}}else return;let _=new(Af(d)?pa:da)(d,1);_.version=S;let g=r.get(f);g&&t.remove(g),r.set(f,_)}function h(f){let d=r.get(f);if(d){let m=f.index;m!==null&&d.version<m.version&&l(f)}else l(f);return r.get(f)}return{get:o,update:c,getWireframeAttribute:h}}function Rg(i,t,e,n){let s=n.isWebGL2,r;function a(m){r=m}let o,c;function l(m){o=m.type,c=m.bytesPerElement}function h(m,x){i.drawElements(r,x,o,m*c),e.update(x,r,1)}function f(m,x,S){if(S===0)return;let _,g;if(s)_=i,g="drawElementsInstanced";else if(_=t.get("ANGLE_instanced_arrays"),g="drawElementsInstancedANGLE",_===null){console.error("THREE.WebGLIndexedBufferRenderer: using THREE.InstancedBufferGeometry but hardware does not support extension ANGLE_instanced_arrays.");return}_[g](r,x,o,m*c,S),e.update(x,r,S)}function d(m,x,S){if(S===0)return;let _=t.get("WEBGL_multi_draw");if(_===null)for(let g=0;g<S;g++)this.render(m[g]/c,x[g]);else{_.multiDrawElementsWEBGL(r,x,0,o,m,0,S);let g=0;for(let A=0;A<S;A++)g+=x[A];e.update(g,r,1)}}this.setMode=a,this.setIndex=l,this.render=h,this.renderInstances=f,this.renderMultiDraw=d}function Cg(i){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(e.calls++,a){case i.TRIANGLES:e.triangles+=o*(r/3);break;case i.LINES:e.lines+=o*(r/2);break;case i.LINE_STRIP:e.lines+=o*(r-1);break;case i.LINE_LOOP:e.lines+=o*r;break;case i.POINTS:e.points+=o*r;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",a);break}}function s(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:s,update:n}}function Pg(i,t){return i[0]-t[0]}function Ig(i,t){return Math.abs(t[1])-Math.abs(i[1])}function Lg(i,t,e){let n={},s=new Float32Array(8),r=new WeakMap,a=new Ke,o=[];for(let l=0;l<8;l++)o[l]=[l,0];function c(l,h,f){let d=l.morphTargetInfluences;if(t.isWebGL2===!0){let m=h.morphAttributes.position||h.morphAttributes.normal||h.morphAttributes.color,x=m!==void 0?m.length:0,S=r.get(h);if(S===void 0||S.count!==x){let X=function(){ot.dispose(),r.delete(h),h.removeEventListener("dispose",X)};S!==void 0&&S.texture.dispose();let A=h.morphAttributes.position!==void 0,M=h.morphAttributes.normal!==void 0,N=h.morphAttributes.color!==void 0,W=h.morphAttributes.position||[],F=h.morphAttributes.normal||[],z=h.morphAttributes.color||[],K=0;A===!0&&(K=1),M===!0&&(K=2),N===!0&&(K=3);let w=h.attributes.position.count*K,U=1;w>t.maxTextureSize&&(U=Math.ceil(w/t.maxTextureSize),w=t.maxTextureSize);let $=new Float32Array(w*U*4*x),ot=new fa($,w,U,x);ot.type=Ji,ot.needsUpdate=!0;let yt=K*4;for(let j=0;j<x;j++){let tt=W[j],nt=F[j],ft=z[j],it=w*U*4*j;for(let ct=0;ct<tt.count;ct++){let lt=ct*yt;A===!0&&(a.fromBufferAttribute(tt,ct),$[it+lt+0]=a.x,$[it+lt+1]=a.y,$[it+lt+2]=a.z,$[it+lt+3]=0),M===!0&&(a.fromBufferAttribute(nt,ct),$[it+lt+4]=a.x,$[it+lt+5]=a.y,$[it+lt+6]=a.z,$[it+lt+7]=0),N===!0&&(a.fromBufferAttribute(ft,ct),$[it+lt+8]=a.x,$[it+lt+9]=a.y,$[it+lt+10]=a.z,$[it+lt+11]=ft.itemSize===4?a.w:1)}}S={count:x,texture:ot,size:new Mt(w,U)},r.set(h,S),h.addEventListener("dispose",X)}let _=0;for(let A=0;A<d.length;A++)_+=d[A];let g=h.morphTargetsRelative?1:1-_;f.getUniforms().setValue(i,"morphTargetBaseInfluence",g),f.getUniforms().setValue(i,"morphTargetInfluences",d),f.getUniforms().setValue(i,"morphTargetsTexture",S.texture,e),f.getUniforms().setValue(i,"morphTargetsTextureSize",S.size)}else{let m=d===void 0?0:d.length,x=n[h.id];if(x===void 0||x.length!==m){x=[];for(let M=0;M<m;M++)x[M]=[M,0];n[h.id]=x}for(let M=0;M<m;M++){let N=x[M];N[0]=M,N[1]=d[M]}x.sort(Ig);for(let M=0;M<8;M++)M<m&&x[M][1]?(o[M][0]=x[M][0],o[M][1]=x[M][1]):(o[M][0]=Number.MAX_SAFE_INTEGER,o[M][1]=0);o.sort(Pg);let S=h.morphAttributes.position,_=h.morphAttributes.normal,g=0;for(let M=0;M<8;M++){let N=o[M],W=N[0],F=N[1];W!==Number.MAX_SAFE_INTEGER&&F?(S&&h.getAttribute("morphTarget"+M)!==S[W]&&h.setAttribute("morphTarget"+M,S[W]),_&&h.getAttribute("morphNormal"+M)!==_[W]&&h.setAttribute("morphNormal"+M,_[W]),s[M]=F,g+=F):(S&&h.hasAttribute("morphTarget"+M)===!0&&h.deleteAttribute("morphTarget"+M),_&&h.hasAttribute("morphNormal"+M)===!0&&h.deleteAttribute("morphNormal"+M),s[M]=0)}let A=h.morphTargetsRelative?1:1-g;f.getUniforms().setValue(i,"morphTargetBaseInfluence",A),f.getUniforms().setValue(i,"morphTargetInfluences",s)}}return{update:c}}function Ug(i,t,e,n){let s=new WeakMap;function r(c){let l=n.render.frame,h=c.geometry,f=t.get(c,h);if(s.get(f)!==l&&(t.update(f),s.set(f,l)),c.isInstancedMesh&&(c.hasEventListener("dispose",o)===!1&&c.addEventListener("dispose",o),s.get(c)!==l&&(e.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&e.update(c.instanceColor,i.ARRAY_BUFFER),s.set(c,l))),c.isSkinnedMesh){let d=c.skeleton;s.get(d)!==l&&(d.update(),s.set(d,l))}return f}function a(){s=new WeakMap}function o(c){let l=c.target;l.removeEventListener("dispose",o),e.remove(l.instanceMatrix),l.instanceColor!==null&&e.remove(l.instanceColor)}return{update:r,dispose:a}}var xa=class extends Hn{constructor(t,e,n,s,r,a,o,c,l,h){if(h=h!==void 0?h:bs,h!==bs&&h!==fr)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");n===void 0&&h===bs&&(n=$i),n===void 0&&h===fr&&(n=Ss),super(null,s,r,a,o,c,h,n,l),this.isDepthTexture=!0,this.image={width:t,height:e},this.magFilter=o!==void 0?o:Ln,this.minFilter=c!==void 0?c:Ln,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return this.compareFunction!==null&&(e.compareFunction=this.compareFunction),e}},If=new Hn,Lf=new xa(1,1);Lf.compareFunction=Tf;var Uf=new fa,Df=new $c,Nf=new ga,zu=[],ku=[],Hu=new Float32Array(16),Gu=new Float32Array(9),Vu=new Float32Array(4);function _r(i,t,e){let n=i[0];if(n<=0||n>0)return i;let s=t*e,r=zu[s];if(r===void 0&&(r=new Float32Array(s),zu[s]=r),t!==0){n.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,i[a].toArray(r,o)}return r}function hn(i,t){if(i.length!==t.length)return!1;for(let e=0,n=i.length;e<n;e++)if(i[e]!==t[e])return!1;return!0}function un(i,t){for(let e=0,n=t.length;e<n;e++)i[e]=t[e]}function Fa(i,t){let e=ku[t];e===void 0&&(e=new Int32Array(t),ku[t]=e);for(let n=0;n!==t;++n)e[n]=i.allocateTextureUnit();return e}function Dg(i,t){let e=this.cache;e[0]!==t&&(i.uniform1f(this.addr,t),e[0]=t)}function Ng(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(hn(e,t))return;i.uniform2fv(this.addr,t),un(e,t)}}function Fg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(i.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(hn(e,t))return;i.uniform3fv(this.addr,t),un(e,t)}}function Og(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(hn(e,t))return;i.uniform4fv(this.addr,t),un(e,t)}}function Bg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(hn(e,t))return;i.uniformMatrix2fv(this.addr,!1,t),un(e,t)}else{if(hn(e,n))return;Vu.set(n),i.uniformMatrix2fv(this.addr,!1,Vu),un(e,n)}}function zg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(hn(e,t))return;i.uniformMatrix3fv(this.addr,!1,t),un(e,t)}else{if(hn(e,n))return;Gu.set(n),i.uniformMatrix3fv(this.addr,!1,Gu),un(e,n)}}function kg(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(hn(e,t))return;i.uniformMatrix4fv(this.addr,!1,t),un(e,t)}else{if(hn(e,n))return;Hu.set(n),i.uniformMatrix4fv(this.addr,!1,Hu),un(e,n)}}function Hg(i,t){let e=this.cache;e[0]!==t&&(i.uniform1i(this.addr,t),e[0]=t)}function Gg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(hn(e,t))return;i.uniform2iv(this.addr,t),un(e,t)}}function Vg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(hn(e,t))return;i.uniform3iv(this.addr,t),un(e,t)}}function Wg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(hn(e,t))return;i.uniform4iv(this.addr,t),un(e,t)}}function Xg(i,t){let e=this.cache;e[0]!==t&&(i.uniform1ui(this.addr,t),e[0]=t)}function Yg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(hn(e,t))return;i.uniform2uiv(this.addr,t),un(e,t)}}function qg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(hn(e,t))return;i.uniform3uiv(this.addr,t),un(e,t)}}function Zg(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(hn(e,t))return;i.uniform4uiv(this.addr,t),un(e,t)}}function $g(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r=this.type===i.SAMPLER_2D_SHADOW?Lf:If;e.setTexture2D(t||r,s)}function Jg(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture3D(t||Df,s)}function Kg(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTextureCube(t||Nf,s)}function jg(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture2DArray(t||Uf,s)}function Qg(i){switch(i){case 5126:return Dg;case 35664:return Ng;case 35665:return Fg;case 35666:return Og;case 35674:return Bg;case 35675:return zg;case 35676:return kg;case 5124:case 35670:return Hg;case 35667:case 35671:return Gg;case 35668:case 35672:return Vg;case 35669:case 35673:return Wg;case 5125:return Xg;case 36294:return Yg;case 36295:return qg;case 36296:return Zg;case 35678:case 36198:case 36298:case 36306:case 35682:return $g;case 35679:case 36299:case 36307:return Jg;case 35680:case 36300:case 36308:case 36293:return Kg;case 36289:case 36303:case 36311:case 36292:return jg}}function t_(i,t){i.uniform1fv(this.addr,t)}function e_(i,t){let e=_r(t,this.size,2);i.uniform2fv(this.addr,e)}function n_(i,t){let e=_r(t,this.size,3);i.uniform3fv(this.addr,e)}function i_(i,t){let e=_r(t,this.size,4);i.uniform4fv(this.addr,e)}function s_(i,t){let e=_r(t,this.size,4);i.uniformMatrix2fv(this.addr,!1,e)}function r_(i,t){let e=_r(t,this.size,9);i.uniformMatrix3fv(this.addr,!1,e)}function o_(i,t){let e=_r(t,this.size,16);i.uniformMatrix4fv(this.addr,!1,e)}function a_(i,t){i.uniform1iv(this.addr,t)}function c_(i,t){i.uniform2iv(this.addr,t)}function l_(i,t){i.uniform3iv(this.addr,t)}function h_(i,t){i.uniform4iv(this.addr,t)}function u_(i,t){i.uniform1uiv(this.addr,t)}function f_(i,t){i.uniform2uiv(this.addr,t)}function d_(i,t){i.uniform3uiv(this.addr,t)}function p_(i,t){i.uniform4uiv(this.addr,t)}function m_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);hn(n,r)||(i.uniform1iv(this.addr,r),un(n,r));for(let a=0;a!==s;++a)e.setTexture2D(t[a]||If,r[a])}function g_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);hn(n,r)||(i.uniform1iv(this.addr,r),un(n,r));for(let a=0;a!==s;++a)e.setTexture3D(t[a]||Df,r[a])}function __(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);hn(n,r)||(i.uniform1iv(this.addr,r),un(n,r));for(let a=0;a!==s;++a)e.setTextureCube(t[a]||Nf,r[a])}function x_(i,t,e){let n=this.cache,s=t.length,r=Fa(e,s);hn(n,r)||(i.uniform1iv(this.addr,r),un(n,r));for(let a=0;a!==s;++a)e.setTexture2DArray(t[a]||Uf,r[a])}function v_(i){switch(i){case 5126:return t_;case 35664:return e_;case 35665:return n_;case 35666:return i_;case 35674:return s_;case 35675:return r_;case 35676:return o_;case 5124:case 35670:return a_;case 35667:case 35671:return c_;case 35668:case 35672:return l_;case 35669:case 35673:return h_;case 5125:return u_;case 36294:return f_;case 36295:return d_;case 36296:return p_;case 35678:case 36198:case 36298:case 36306:case 35682:return m_;case 35679:case 36299:case 36307:return g_;case 35680:case 36300:case 36308:case 36293:return __;case 36289:case 36303:case 36311:case 36292:return x_}}var jc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=Qg(e.type)}},Qc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=v_(e.type)}},tl=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(t,e[o.id],n)}}},Nc=/(\w+)(\])?(\[|\.)?/g;function Wu(i,t){i.seq.push(t),i.map[t.id]=t}function y_(i,t,e){let n=i.name,s=n.length;for(Nc.lastIndex=0;;){let r=Nc.exec(n),a=Nc.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===s){Wu(e,l===void 0?new jc(o,i,t):new Qc(o,i,t));break}else{let f=e.map[o];f===void 0&&(f=new tl(o),Wu(e,f)),e=f}}}var cr=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let s=0;s<n;++s){let r=t.getActiveUniform(e,s),a=t.getUniformLocation(e,r.name);y_(r,a,this)}}setValue(t,e,n,s){let r=this.map[e];r!==void 0&&r.setValue(t,n,s)}setOptional(t,e,n){let s=e[n];s!==void 0&&this.setValue(t,n,s)}static upload(t,e,n,s){for(let r=0,a=e.length;r!==a;++r){let o=e[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(t,c.value,s)}}static seqWithValue(t,e){let n=[];for(let s=0,r=t.length;s!==r;++s){let a=t[s];a.id in e&&n.push(a)}return n}};function Xu(i,t,e){let n=i.createShader(t);return i.shaderSource(n,e),i.compileShader(n),n}var M_=37297,S_=0;function b_(i,t){let e=i.split(`
`),n=[],s=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}function E_(i){let t=ke.getPrimaries(ke.workingColorSpace),e=ke.getPrimaries(i),n;switch(t===e?n="":t===aa&&e===oa?n="LinearDisplayP3ToLinearSRGB":t===oa&&e===aa&&(n="LinearSRGBToLinearDisplayP3"),i){case Ni:case Na:return[n,"LinearTransferOETF"];case nn:case Fl:return[n,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space:",i),[n,"LinearTransferOETF"]}}function Yu(i,t,e){let n=i.getShaderParameter(t,i.COMPILE_STATUS),s=i.getShaderInfoLog(t).trim();if(n&&s==="")return"";let r=/ERROR: 0:(\d+)/.exec(s);if(r){let a=parseInt(r[1]);return e.toUpperCase()+`

`+s+`

`+b_(i.getShaderSource(t),a)}else return s}function w_(i,t){let e=E_(t);return`vec4 ${i}( vec4 value ) { return ${e[0]}( ${e[1]}( value ) ); }`}function T_(i,t){let e;switch(t){case Dd:e="Linear";break;case Nd:e="Reinhard";break;case Fd:e="OptimizedCineon";break;case Ul:e="ACESFilmic";break;case Bd:e="AgX";break;case Od:e="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",t),e="Linear"}return"vec3 "+i+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}function A_(i){return[i.extensionDerivatives||i.envMapCubeUVHeight||i.bumpMap||i.normalMapTangentSpace||i.clearcoatNormalMap||i.flatShading||i.shaderID==="physical"?"#extension GL_OES_standard_derivatives : enable":"",(i.extensionFragDepth||i.logarithmicDepthBuffer)&&i.rendererExtensionFragDepth?"#extension GL_EXT_frag_depth : enable":"",i.extensionDrawBuffers&&i.rendererExtensionDrawBuffers?"#extension GL_EXT_draw_buffers : require":"",(i.extensionShaderTextureLOD||i.envMap||i.transmission)&&i.rendererExtensionShaderTextureLod?"#extension GL_EXT_shader_texture_lod : enable":""].filter(sr).join(`
`)}function R_(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":""].filter(sr).join(`
`)}function C_(i){let t=[];for(let e in i){let n=i[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function P_(i,t){let e={},n=i.getProgramParameter(t,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(t,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:i.getAttribLocation(t,a),locationSize:o}}return e}function sr(i){return i!==""}function qu(i,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return i.replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows)}function Zu(i,t){return i.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var I_=/^[ \t]*#include +<([\w\d./]+)>/gm;function el(i){return i.replace(I_,U_)}var L_=new Map([["encodings_fragment","colorspace_fragment"],["encodings_pars_fragment","colorspace_pars_fragment"],["output_fragment","opaque_fragment"]]);function U_(i,t){let e=xe[t];if(e===void 0){let n=L_.get(t);if(n!==void 0)e=xe[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',t,n);else throw new Error("Can not resolve #include <"+t+">")}return el(e)}var D_=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function $u(i){return i.replace(D_,N_)}function N_(i,t,e,n){let s="";for(let r=parseInt(t);r<parseInt(e);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Ju(i){let t="precision "+i.precision+` float;
precision `+i.precision+" int;";return i.precision==="highp"?t+=`
#define HIGH_PRECISION`:i.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}function F_(i){let t="SHADOWMAP_TYPE_BASIC";return i.shadowMapType===pf?t="SHADOWMAP_TYPE_PCF":i.shadowMapType===Ll?t="SHADOWMAP_TYPE_PCF_SOFT":i.shadowMapType===Ii&&(t="SHADOWMAP_TYPE_VSM"),t}function O_(i){let t="ENVMAP_TYPE_CUBE";if(i.envMap)switch(i.envMapMode){case hr:case ur:t="ENVMAP_TYPE_CUBE";break;case Da:t="ENVMAP_TYPE_CUBE_UV";break}return t}function B_(i){let t="ENVMAP_MODE_REFLECTION";return i.envMap&&i.envMapMode===ur&&(t="ENVMAP_MODE_REFRACTION"),t}function z_(i){let t="ENVMAP_BLENDING_NONE";if(i.envMap)switch(i.combine){case mf:t="ENVMAP_BLENDING_MULTIPLY";break;case Ld:t="ENVMAP_BLENDING_MIX";break;case Ud:t="ENVMAP_BLENDING_ADD";break}return t}function k_(i){let t=i.envMapCubeUVHeight;if(t===null)return null;let e=Math.log2(t)-2,n=1/t;return{texelWidth:1/(3*Math.max(Math.pow(2,e),112)),texelHeight:n,maxMip:e}}function H_(i,t,e,n){let s=i.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,c=F_(e),l=O_(e),h=B_(e),f=z_(e),d=k_(e),m=e.isWebGL2?"":A_(e),x=R_(e),S=C_(r),_=s.createProgram(),g,A,M=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(g=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S].filter(sr).join(`
`),g.length>0&&(g+=`
`),A=[m,"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S].filter(sr).join(`
`),A.length>0&&(A+=`
`)):(g=[Ju(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors&&e.isWebGL2?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_TEXTURE":"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0&&e.isWebGL2?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.useLegacyLights?"#define LEGACY_LIGHTS":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.logarithmicDepthBuffer&&e.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#if ( defined( USE_MORPHTARGETS ) && ! defined( MORPHTARGETS_TEXTURE ) )","	attribute vec3 morphTarget0;","	attribute vec3 morphTarget1;","	attribute vec3 morphTarget2;","	attribute vec3 morphTarget3;","	#ifdef USE_MORPHNORMALS","		attribute vec3 morphNormal0;","		attribute vec3 morphNormal1;","		attribute vec3 morphNormal2;","		attribute vec3 morphNormal3;","	#else","		attribute vec3 morphTarget4;","		attribute vec3 morphTarget5;","		attribute vec3 morphTarget6;","		attribute vec3 morphTarget7;","	#endif","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(sr).join(`
`),A=[m,Ju(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,S,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+l:"",e.envMap?"#define "+h:"",e.envMap?"#define "+f:"",d?"#define CUBEUV_TEXEL_WIDTH "+d.texelWidth:"",d?"#define CUBEUV_TEXEL_HEIGHT "+d.texelHeight:"",d?"#define CUBEUV_MAX_MIP "+d.maxMip+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.useLegacyLights?"#define LEGACY_LIGHTS":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.logarithmicDepthBuffer&&e.rendererExtensionFragDepth?"#define USE_LOGDEPTHBUF_EXT":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==ji?"#define TONE_MAPPING":"",e.toneMapping!==ji?xe.tonemapping_pars_fragment:"",e.toneMapping!==ji?T_("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",xe.colorspace_pars_fragment,w_("linearToOutputTexel",e.outputColorSpace),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(sr).join(`
`)),a=el(a),a=qu(a,e),a=Zu(a,e),o=el(o),o=qu(o,e),o=Zu(o,e),a=$u(a),o=$u(o),e.isWebGL2&&e.isRawShaderMaterial!==!0&&(M=`#version 300 es
`,g=[x,"precision mediump sampler2DArray;","#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,A=["precision mediump sampler2DArray;","#define varying in",e.glslVersion===mu?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===mu?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+A);let N=M+g+a,W=M+A+o,F=Xu(s,s.VERTEX_SHADER,N),z=Xu(s,s.FRAGMENT_SHADER,W);s.attachShader(_,F),s.attachShader(_,z),e.index0AttributeName!==void 0?s.bindAttribLocation(_,0,e.index0AttributeName):e.morphTargets===!0&&s.bindAttribLocation(_,0,"position"),s.linkProgram(_);function K(ot){if(i.debug.checkShaderErrors){let yt=s.getProgramInfoLog(_).trim(),X=s.getShaderInfoLog(F).trim(),j=s.getShaderInfoLog(z).trim(),tt=!0,nt=!0;if(s.getProgramParameter(_,s.LINK_STATUS)===!1)if(tt=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,_,F,z);else{let ft=Yu(s,F,"vertex"),it=Yu(s,z,"fragment");console.error("THREE.WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(_,s.VALIDATE_STATUS)+`

Program Info Log: `+yt+`
`+ft+`
`+it)}else yt!==""?console.warn("THREE.WebGLProgram: Program Info Log:",yt):(X===""||j==="")&&(nt=!1);nt&&(ot.diagnostics={runnable:tt,programLog:yt,vertexShader:{log:X,prefix:g},fragmentShader:{log:j,prefix:A}})}s.deleteShader(F),s.deleteShader(z),w=new cr(s,_),U=P_(s,_)}let w;this.getUniforms=function(){return w===void 0&&K(this),w};let U;this.getAttributes=function(){return U===void 0&&K(this),U};let $=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return $===!1&&($=s.getProgramParameter(_,M_)),$},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(_),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=S_++,this.cacheKey=t,this.usedTimes=1,this.program=_,this.vertexShader=F,this.fragmentShader=z,this}var G_=0,nl=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t){let e=t.vertexShader,n=t.fragmentShader,s=this._getShaderStage(e),r=this._getShaderStage(n),a=this._getShaderCacheForMaterial(t);return a.has(s)===!1&&(a.add(s),s.usedTimes++),a.has(r)===!1&&(a.add(r),r.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderID(t){return this._getShaderStage(t.vertexShader).id}getFragmentShaderID(t){return this._getShaderStage(t.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new il(t),e.set(t,n)),n}},il=class{constructor(t){this.id=G_++,this.code=t,this.usedTimes=0}};function V_(i,t,e,n,s,r,a){let o=new $r,c=new nl,l=[],h=s.isWebGL2,f=s.logarithmicDepthBuffer,d=s.vertexTextures,m=s.precision,x={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function S(w){return w===0?"uv":`uv${w}`}function _(w,U,$,ot,yt){let X=ot.fog,j=yt.geometry,tt=w.isMeshStandardMaterial?ot.environment:null,nt=(w.isMeshStandardMaterial?e:t).get(w.envMap||tt),ft=nt&&nt.mapping===Da?nt.image.height:null,it=x[w.type];w.precision!==null&&(m=s.getMaxPrecision(w.precision),m!==w.precision&&console.warn("THREE.WebGLProgram.getParameters:",w.precision,"not supported, using",m,"instead."));let ct=j.morphAttributes.position||j.morphAttributes.normal||j.morphAttributes.color,lt=ct!==void 0?ct.length:0,Dt=0;j.morphAttributes.position!==void 0&&(Dt=1),j.morphAttributes.normal!==void 0&&(Dt=2),j.morphAttributes.color!==void 0&&(Dt=3);let st,ut,Nt,Ot;if(it){let _n=yi[it];st=_n.vertexShader,ut=_n.fragmentShader}else st=w.vertexShader,ut=w.fragmentShader,c.update(w),Nt=c.getVertexShaderID(w),Ot=c.getFragmentShaderID(w);let Bt=i.getRenderTarget(),se=yt.isInstancedMesh===!0,Jt=yt.isBatchedMesh===!0,Vt=!!w.map,ce=!!w.matcap,k=!!nt,Tt=!!w.aoMap,rt=!!w.lightMap,bt=!!w.bumpMap,ht=!!w.normalMap,Yt=!!w.displacementMap,It=!!w.emissiveMap,C=!!w.metalnessMap,E=!!w.roughnessMap,Y=w.anisotropy>0,vt=w.clearcoat>0,gt=w.iridescence>0,_t=w.sheen>0,Ht=w.transmission>0,Lt=Y&&!!w.anisotropyMap,At=vt&&!!w.clearcoatMap,ee=vt&&!!w.clearcoatNormalMap,pe=vt&&!!w.clearcoatRoughnessMap,pt=gt&&!!w.iridescenceMap,Pe=gt&&!!w.iridescenceThicknessMap,Ee=_t&&!!w.sheenColorMap,qt=_t&&!!w.sheenRoughnessMap,Kt=!!w.specularMap,zt=!!w.specularColorMap,ae=!!w.specularIntensityMap,Ue=Ht&&!!w.transmissionMap,qe=Ht&&!!w.thicknessMap,Qt=!!w.gradientMap,wt=!!w.alphaMap,V=w.alphaTest>0,Rt=!!w.alphaHash,Ut=!!w.extensions,re=!!j.attributes.uv1,jt=!!j.attributes.uv2,Fe=!!j.attributes.uv3,Be=ji;return w.toneMapped&&(Bt===null||Bt.isXRRenderTarget===!0)&&(Be=i.toneMapping),{isWebGL2:h,shaderID:it,shaderType:w.type,shaderName:w.name,vertexShader:st,fragmentShader:ut,defines:w.defines,customVertexShaderID:Nt,customFragmentShaderID:Ot,isRawShaderMaterial:w.isRawShaderMaterial===!0,glslVersion:w.glslVersion,precision:m,batching:Jt,instancing:se,instancingColor:se&&yt.instanceColor!==null,supportsVertexTextures:d,outputColorSpace:Bt===null?i.outputColorSpace:Bt.isXRRenderTarget===!0?Bt.texture.colorSpace:Ni,map:Vt,matcap:ce,envMap:k,envMapMode:k&&nt.mapping,envMapCubeUVHeight:ft,aoMap:Tt,lightMap:rt,bumpMap:bt,normalMap:ht,displacementMap:d&&Yt,emissiveMap:It,normalMapObjectSpace:ht&&w.normalMapType===Nl,normalMapTangentSpace:ht&&w.normalMapType===wf,metalnessMap:C,roughnessMap:E,anisotropy:Y,anisotropyMap:Lt,clearcoat:vt,clearcoatMap:At,clearcoatNormalMap:ee,clearcoatRoughnessMap:pe,iridescence:gt,iridescenceMap:pt,iridescenceThicknessMap:Pe,sheen:_t,sheenColorMap:Ee,sheenRoughnessMap:qt,specularMap:Kt,specularColorMap:zt,specularIntensityMap:ae,transmission:Ht,transmissionMap:Ue,thicknessMap:qe,gradientMap:Qt,opaque:w.transparent===!1&&w.blending===or,alphaMap:wt,alphaTest:V,alphaHash:Rt,combine:w.combine,mapUv:Vt&&S(w.map.channel),aoMapUv:Tt&&S(w.aoMap.channel),lightMapUv:rt&&S(w.lightMap.channel),bumpMapUv:bt&&S(w.bumpMap.channel),normalMapUv:ht&&S(w.normalMap.channel),displacementMapUv:Yt&&S(w.displacementMap.channel),emissiveMapUv:It&&S(w.emissiveMap.channel),metalnessMapUv:C&&S(w.metalnessMap.channel),roughnessMapUv:E&&S(w.roughnessMap.channel),anisotropyMapUv:Lt&&S(w.anisotropyMap.channel),clearcoatMapUv:At&&S(w.clearcoatMap.channel),clearcoatNormalMapUv:ee&&S(w.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:pe&&S(w.clearcoatRoughnessMap.channel),iridescenceMapUv:pt&&S(w.iridescenceMap.channel),iridescenceThicknessMapUv:Pe&&S(w.iridescenceThicknessMap.channel),sheenColorMapUv:Ee&&S(w.sheenColorMap.channel),sheenRoughnessMapUv:qt&&S(w.sheenRoughnessMap.channel),specularMapUv:Kt&&S(w.specularMap.channel),specularColorMapUv:zt&&S(w.specularColorMap.channel),specularIntensityMapUv:ae&&S(w.specularIntensityMap.channel),transmissionMapUv:Ue&&S(w.transmissionMap.channel),thicknessMapUv:qe&&S(w.thicknessMap.channel),alphaMapUv:wt&&S(w.alphaMap.channel),vertexTangents:!!j.attributes.tangent&&(ht||Y),vertexColors:w.vertexColors,vertexAlphas:w.vertexColors===!0&&!!j.attributes.color&&j.attributes.color.itemSize===4,vertexUv1s:re,vertexUv2s:jt,vertexUv3s:Fe,pointsUvs:yt.isPoints===!0&&!!j.attributes.uv&&(Vt||wt),fog:!!X,useFog:w.fog===!0,fogExp2:X&&X.isFogExp2,flatShading:w.flatShading===!0,sizeAttenuation:w.sizeAttenuation===!0,logarithmicDepthBuffer:f,skinning:yt.isSkinnedMesh===!0,morphTargets:j.morphAttributes.position!==void 0,morphNormals:j.morphAttributes.normal!==void 0,morphColors:j.morphAttributes.color!==void 0,morphTargetsCount:lt,morphTextureStride:Dt,numDirLights:U.directional.length,numPointLights:U.point.length,numSpotLights:U.spot.length,numSpotLightMaps:U.spotLightMap.length,numRectAreaLights:U.rectArea.length,numHemiLights:U.hemi.length,numDirLightShadows:U.directionalShadowMap.length,numPointLightShadows:U.pointShadowMap.length,numSpotLightShadows:U.spotShadowMap.length,numSpotLightShadowsWithMaps:U.numSpotLightShadowsWithMaps,numLightProbes:U.numLightProbes,numClippingPlanes:a.numPlanes,numClipIntersection:a.numIntersection,dithering:w.dithering,shadowMapEnabled:i.shadowMap.enabled&&$.length>0,shadowMapType:i.shadowMap.type,toneMapping:Be,useLegacyLights:i._useLegacyLights,decodeVideoTexture:Vt&&w.map.isVideoTexture===!0&&ke.getTransfer(w.map.colorSpace)===Ye,premultipliedAlpha:w.premultipliedAlpha,doubleSided:w.side===ln,flipSided:w.side===wn,useDepthPacking:w.depthPacking>=0,depthPacking:w.depthPacking||0,index0AttributeName:w.index0AttributeName,extensionDerivatives:Ut&&w.extensions.derivatives===!0,extensionFragDepth:Ut&&w.extensions.fragDepth===!0,extensionDrawBuffers:Ut&&w.extensions.drawBuffers===!0,extensionShaderTextureLOD:Ut&&w.extensions.shaderTextureLOD===!0,extensionClipCullDistance:Ut&&w.extensions.clipCullDistance&&n.has("WEBGL_clip_cull_distance"),rendererExtensionFragDepth:h||n.has("EXT_frag_depth"),rendererExtensionDrawBuffers:h||n.has("WEBGL_draw_buffers"),rendererExtensionShaderTextureLod:h||n.has("EXT_shader_texture_lod"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:w.customProgramCacheKey()}}function g(w){let U=[];if(w.shaderID?U.push(w.shaderID):(U.push(w.customVertexShaderID),U.push(w.customFragmentShaderID)),w.defines!==void 0)for(let $ in w.defines)U.push($),U.push(w.defines[$]);return w.isRawShaderMaterial===!1&&(A(U,w),M(U,w),U.push(i.outputColorSpace)),U.push(w.customProgramCacheKey),U.join()}function A(w,U){w.push(U.precision),w.push(U.outputColorSpace),w.push(U.envMapMode),w.push(U.envMapCubeUVHeight),w.push(U.mapUv),w.push(U.alphaMapUv),w.push(U.lightMapUv),w.push(U.aoMapUv),w.push(U.bumpMapUv),w.push(U.normalMapUv),w.push(U.displacementMapUv),w.push(U.emissiveMapUv),w.push(U.metalnessMapUv),w.push(U.roughnessMapUv),w.push(U.anisotropyMapUv),w.push(U.clearcoatMapUv),w.push(U.clearcoatNormalMapUv),w.push(U.clearcoatRoughnessMapUv),w.push(U.iridescenceMapUv),w.push(U.iridescenceThicknessMapUv),w.push(U.sheenColorMapUv),w.push(U.sheenRoughnessMapUv),w.push(U.specularMapUv),w.push(U.specularColorMapUv),w.push(U.specularIntensityMapUv),w.push(U.transmissionMapUv),w.push(U.thicknessMapUv),w.push(U.combine),w.push(U.fogExp2),w.push(U.sizeAttenuation),w.push(U.morphTargetsCount),w.push(U.morphAttributeCount),w.push(U.numDirLights),w.push(U.numPointLights),w.push(U.numSpotLights),w.push(U.numSpotLightMaps),w.push(U.numHemiLights),w.push(U.numRectAreaLights),w.push(U.numDirLightShadows),w.push(U.numPointLightShadows),w.push(U.numSpotLightShadows),w.push(U.numSpotLightShadowsWithMaps),w.push(U.numLightProbes),w.push(U.shadowMapType),w.push(U.toneMapping),w.push(U.numClippingPlanes),w.push(U.numClipIntersection),w.push(U.depthPacking)}function M(w,U){o.disableAll(),U.isWebGL2&&o.enable(0),U.supportsVertexTextures&&o.enable(1),U.instancing&&o.enable(2),U.instancingColor&&o.enable(3),U.matcap&&o.enable(4),U.envMap&&o.enable(5),U.normalMapObjectSpace&&o.enable(6),U.normalMapTangentSpace&&o.enable(7),U.clearcoat&&o.enable(8),U.iridescence&&o.enable(9),U.alphaTest&&o.enable(10),U.vertexColors&&o.enable(11),U.vertexAlphas&&o.enable(12),U.vertexUv1s&&o.enable(13),U.vertexUv2s&&o.enable(14),U.vertexUv3s&&o.enable(15),U.vertexTangents&&o.enable(16),U.anisotropy&&o.enable(17),U.alphaHash&&o.enable(18),U.batching&&o.enable(19),w.push(o.mask),o.disableAll(),U.fog&&o.enable(0),U.useFog&&o.enable(1),U.flatShading&&o.enable(2),U.logarithmicDepthBuffer&&o.enable(3),U.skinning&&o.enable(4),U.morphTargets&&o.enable(5),U.morphNormals&&o.enable(6),U.morphColors&&o.enable(7),U.premultipliedAlpha&&o.enable(8),U.shadowMapEnabled&&o.enable(9),U.useLegacyLights&&o.enable(10),U.doubleSided&&o.enable(11),U.flipSided&&o.enable(12),U.useDepthPacking&&o.enable(13),U.dithering&&o.enable(14),U.transmission&&o.enable(15),U.sheen&&o.enable(16),U.opaque&&o.enable(17),U.pointsUvs&&o.enable(18),U.decodeVideoTexture&&o.enable(19),w.push(o.mask)}function N(w){let U=x[w.type],$;if(U){let ot=yi[U];$=Bl.clone(ot.uniforms)}else $=w.uniforms;return $}function W(w,U){let $;for(let ot=0,yt=l.length;ot<yt;ot++){let X=l[ot];if(X.cacheKey===U){$=X,++$.usedTimes;break}}return $===void 0&&($=new H_(i,U,w,r),l.push($)),$}function F(w){if(--w.usedTimes===0){let U=l.indexOf(w);l[U]=l[l.length-1],l.pop(),w.destroy()}}function z(w){c.remove(w)}function K(){c.dispose()}return{getParameters:_,getProgramCacheKey:g,getUniforms:N,acquireProgram:W,releaseProgram:F,releaseShaderCache:z,programs:l,dispose:K}}function W_(){let i=new WeakMap;function t(r){let a=i.get(r);return a===void 0&&(a={},i.set(r,a)),a}function e(r){i.delete(r)}function n(r,a,o){i.get(r)[a]=o}function s(){i=new WeakMap}return{get:t,remove:e,update:n,dispose:s}}function X_(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.material.id!==t.material.id?i.material.id-t.material.id:i.z!==t.z?i.z-t.z:i.id-t.id}function Ku(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.z!==t.z?t.z-i.z:i.id-t.id}function ju(){let i=[],t=0,e=[],n=[],s=[];function r(){t=0,e.length=0,n.length=0,s.length=0}function a(f,d,m,x,S,_){let g=i[t];return g===void 0?(g={id:f.id,object:f,geometry:d,material:m,groupOrder:x,renderOrder:f.renderOrder,z:S,group:_},i[t]=g):(g.id=f.id,g.object=f,g.geometry=d,g.material=m,g.groupOrder=x,g.renderOrder=f.renderOrder,g.z=S,g.group=_),t++,g}function o(f,d,m,x,S,_){let g=a(f,d,m,x,S,_);m.transmission>0?n.push(g):m.transparent===!0?s.push(g):e.push(g)}function c(f,d,m,x,S,_){let g=a(f,d,m,x,S,_);m.transmission>0?n.unshift(g):m.transparent===!0?s.unshift(g):e.unshift(g)}function l(f,d){e.length>1&&e.sort(f||X_),n.length>1&&n.sort(d||Ku),s.length>1&&s.sort(d||Ku)}function h(){for(let f=t,d=i.length;f<d;f++){let m=i[f];if(m.id===null)break;m.id=null,m.object=null,m.geometry=null,m.material=null,m.group=null}}return{opaque:e,transmissive:n,transparent:s,init:r,push:o,unshift:c,finish:h,sort:l}}function Y_(){let i=new WeakMap;function t(n,s){let r=i.get(n),a;return r===void 0?(a=new ju,i.set(n,[a])):s>=r.length?(a=new ju,r.push(a)):a=r[s],a}function e(){i=new WeakMap}return{get:t,dispose:e}}function q_(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={direction:new O,color:new fe};break;case"SpotLight":e={position:new O,direction:new O,color:new fe,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new O,color:new fe,distance:0,decay:0};break;case"HemisphereLight":e={direction:new O,skyColor:new fe,groundColor:new fe};break;case"RectAreaLight":e={color:new fe,position:new O,halfWidth:new O,halfHeight:new O};break}return i[t.id]=e,e}}}function Z_(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Mt};break;case"SpotLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Mt};break;case"PointLight":e={shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Mt,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[t.id]=e,e}}}var $_=0;function J_(i,t){return(t.castShadow?2:0)-(i.castShadow?2:0)+(t.map?1:0)-(i.map?1:0)}function K_(i,t){let e=new q_,n=Z_(),s={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let h=0;h<9;h++)s.probe.push(new O);let r=new O,a=new Ne,o=new Ne;function c(h,f){let d=0,m=0,x=0;for(let ot=0;ot<9;ot++)s.probe[ot].set(0,0,0);let S=0,_=0,g=0,A=0,M=0,N=0,W=0,F=0,z=0,K=0,w=0;h.sort(J_);let U=f===!0?Math.PI:1;for(let ot=0,yt=h.length;ot<yt;ot++){let X=h[ot],j=X.color,tt=X.intensity,nt=X.distance,ft=X.shadow&&X.shadow.map?X.shadow.map.texture:null;if(X.isAmbientLight)d+=j.r*tt*U,m+=j.g*tt*U,x+=j.b*tt*U;else if(X.isLightProbe){for(let it=0;it<9;it++)s.probe[it].addScaledVector(X.sh.coefficients[it],tt);w++}else if(X.isDirectionalLight){let it=e.get(X);if(it.color.copy(X.color).multiplyScalar(X.intensity*U),X.castShadow){let ct=X.shadow,lt=n.get(X);lt.shadowBias=ct.bias,lt.shadowNormalBias=ct.normalBias,lt.shadowRadius=ct.radius,lt.shadowMapSize=ct.mapSize,s.directionalShadow[S]=lt,s.directionalShadowMap[S]=ft,s.directionalShadowMatrix[S]=X.shadow.matrix,N++}s.directional[S]=it,S++}else if(X.isSpotLight){let it=e.get(X);it.position.setFromMatrixPosition(X.matrixWorld),it.color.copy(j).multiplyScalar(tt*U),it.distance=nt,it.coneCos=Math.cos(X.angle),it.penumbraCos=Math.cos(X.angle*(1-X.penumbra)),it.decay=X.decay,s.spot[g]=it;let ct=X.shadow;if(X.map&&(s.spotLightMap[z]=X.map,z++,ct.updateMatrices(X),X.castShadow&&K++),s.spotLightMatrix[g]=ct.matrix,X.castShadow){let lt=n.get(X);lt.shadowBias=ct.bias,lt.shadowNormalBias=ct.normalBias,lt.shadowRadius=ct.radius,lt.shadowMapSize=ct.mapSize,s.spotShadow[g]=lt,s.spotShadowMap[g]=ft,F++}g++}else if(X.isRectAreaLight){let it=e.get(X);it.color.copy(j).multiplyScalar(tt),it.halfWidth.set(X.width*.5,0,0),it.halfHeight.set(0,X.height*.5,0),s.rectArea[A]=it,A++}else if(X.isPointLight){let it=e.get(X);if(it.color.copy(X.color).multiplyScalar(X.intensity*U),it.distance=X.distance,it.decay=X.decay,X.castShadow){let ct=X.shadow,lt=n.get(X);lt.shadowBias=ct.bias,lt.shadowNormalBias=ct.normalBias,lt.shadowRadius=ct.radius,lt.shadowMapSize=ct.mapSize,lt.shadowCameraNear=ct.camera.near,lt.shadowCameraFar=ct.camera.far,s.pointShadow[_]=lt,s.pointShadowMap[_]=ft,s.pointShadowMatrix[_]=X.shadow.matrix,W++}s.point[_]=it,_++}else if(X.isHemisphereLight){let it=e.get(X);it.skyColor.copy(X.color).multiplyScalar(tt*U),it.groundColor.copy(X.groundColor).multiplyScalar(tt*U),s.hemi[M]=it,M++}}A>0&&(t.isWebGL2?i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Pt.LTC_FLOAT_1,s.rectAreaLTC2=Pt.LTC_FLOAT_2):(s.rectAreaLTC1=Pt.LTC_HALF_1,s.rectAreaLTC2=Pt.LTC_HALF_2):i.has("OES_texture_float_linear")===!0?(s.rectAreaLTC1=Pt.LTC_FLOAT_1,s.rectAreaLTC2=Pt.LTC_FLOAT_2):i.has("OES_texture_half_float_linear")===!0?(s.rectAreaLTC1=Pt.LTC_HALF_1,s.rectAreaLTC2=Pt.LTC_HALF_2):console.error("THREE.WebGLRenderer: Unable to use RectAreaLight. Missing WebGL extensions.")),s.ambient[0]=d,s.ambient[1]=m,s.ambient[2]=x;let $=s.hash;($.directionalLength!==S||$.pointLength!==_||$.spotLength!==g||$.rectAreaLength!==A||$.hemiLength!==M||$.numDirectionalShadows!==N||$.numPointShadows!==W||$.numSpotShadows!==F||$.numSpotMaps!==z||$.numLightProbes!==w)&&(s.directional.length=S,s.spot.length=g,s.rectArea.length=A,s.point.length=_,s.hemi.length=M,s.directionalShadow.length=N,s.directionalShadowMap.length=N,s.pointShadow.length=W,s.pointShadowMap.length=W,s.spotShadow.length=F,s.spotShadowMap.length=F,s.directionalShadowMatrix.length=N,s.pointShadowMatrix.length=W,s.spotLightMatrix.length=F+z-K,s.spotLightMap.length=z,s.numSpotLightShadowsWithMaps=K,s.numLightProbes=w,$.directionalLength=S,$.pointLength=_,$.spotLength=g,$.rectAreaLength=A,$.hemiLength=M,$.numDirectionalShadows=N,$.numPointShadows=W,$.numSpotShadows=F,$.numSpotMaps=z,$.numLightProbes=w,s.version=$_++)}function l(h,f){let d=0,m=0,x=0,S=0,_=0,g=f.matrixWorldInverse;for(let A=0,M=h.length;A<M;A++){let N=h[A];if(N.isDirectionalLight){let W=s.directional[d];W.direction.setFromMatrixPosition(N.matrixWorld),r.setFromMatrixPosition(N.target.matrixWorld),W.direction.sub(r),W.direction.transformDirection(g),d++}else if(N.isSpotLight){let W=s.spot[x];W.position.setFromMatrixPosition(N.matrixWorld),W.position.applyMatrix4(g),W.direction.setFromMatrixPosition(N.matrixWorld),r.setFromMatrixPosition(N.target.matrixWorld),W.direction.sub(r),W.direction.transformDirection(g),x++}else if(N.isRectAreaLight){let W=s.rectArea[S];W.position.setFromMatrixPosition(N.matrixWorld),W.position.applyMatrix4(g),o.identity(),a.copy(N.matrixWorld),a.premultiply(g),o.extractRotation(a),W.halfWidth.set(N.width*.5,0,0),W.halfHeight.set(0,N.height*.5,0),W.halfWidth.applyMatrix4(o),W.halfHeight.applyMatrix4(o),S++}else if(N.isPointLight){let W=s.point[m];W.position.setFromMatrixPosition(N.matrixWorld),W.position.applyMatrix4(g),m++}else if(N.isHemisphereLight){let W=s.hemi[_];W.direction.setFromMatrixPosition(N.matrixWorld),W.direction.transformDirection(g),_++}}}return{setup:c,setupView:l,state:s}}function Qu(i,t){let e=new K_(i,t),n=[],s=[];function r(){n.length=0,s.length=0}function a(f){n.push(f)}function o(f){s.push(f)}function c(f){e.setup(n,f)}function l(f){e.setupView(n,f)}return{init:r,state:{lightsArray:n,shadowsArray:s,lights:e},setupLights:c,setupLightsView:l,pushLight:a,pushShadow:o}}function j_(i,t){let e=new WeakMap;function n(r,a=0){let o=e.get(r),c;return o===void 0?(c=new Qu(i,t),e.set(r,[c])):a>=o.length?(c=new Qu(i,t),o.push(c)):c=o[a],c}function s(){e=new WeakMap}return{get:n,dispose:s}}var sl=class extends Mi{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Zd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},rl=class extends Mi{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}},Q_=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,tx=`uniform sampler2D shadow_pass;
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
}`;function ex(i,t,e){let n=new Jr,s=new Mt,r=new Mt,a=new Ke,o=new sl({depthPacking:$d}),c=new rl,l={},h=e.maxTextureSize,f={[es]:wn,[wn]:es,[ln]:ln},d=new Mn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Mt},radius:{value:4}},vertexShader:Q_,fragmentShader:tx}),m=d.clone();m.defines.HORIZONTAL_PASS=1;let x=new je;x.setAttribute("position",new yn(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let S=new De(x,d),_=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=pf;let g=this.type;this.render=function(F,z,K){if(_.enabled===!1||_.autoUpdate===!1&&_.needsUpdate===!1||F.length===0)return;let w=i.getRenderTarget(),U=i.getActiveCubeFace(),$=i.getActiveMipmapLevel(),ot=i.state;ot.setBlending(Ki),ot.buffers.color.setClear(1,1,1,1),ot.buffers.depth.setTest(!0),ot.setScissorTest(!1);let yt=g!==Ii&&this.type===Ii,X=g===Ii&&this.type!==Ii;for(let j=0,tt=F.length;j<tt;j++){let nt=F[j],ft=nt.shadow;if(ft===void 0){console.warn("THREE.WebGLShadowMap:",nt,"has no shadow.");continue}if(ft.autoUpdate===!1&&ft.needsUpdate===!1)continue;s.copy(ft.mapSize);let it=ft.getFrameExtents();if(s.multiply(it),r.copy(ft.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/it.x),s.x=r.x*it.x,ft.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/it.y),s.y=r.y*it.y,ft.mapSize.y=r.y)),ft.map===null||yt===!0||X===!0){let lt=this.type!==Ii?{minFilter:Ln,magFilter:Ln}:{};ft.map!==null&&ft.map.dispose(),ft.map=new Fi(s.x,s.y,lt),ft.map.texture.name=nt.name+".shadowMap",ft.camera.updateProjectionMatrix()}i.setRenderTarget(ft.map),i.clear();let ct=ft.getViewportCount();for(let lt=0;lt<ct;lt++){let Dt=ft.getViewport(lt);a.set(r.x*Dt.x,r.y*Dt.y,r.x*Dt.z,r.y*Dt.w),ot.viewport(a),ft.updateMatrices(nt,lt),n=ft.getFrustum(),N(z,K,ft.camera,nt,this.type)}ft.isPointLightShadow!==!0&&this.type===Ii&&A(ft,K),ft.needsUpdate=!1}g=this.type,_.needsUpdate=!1,i.setRenderTarget(w,U,$)};function A(F,z){let K=t.update(S);d.defines.VSM_SAMPLES!==F.blurSamples&&(d.defines.VSM_SAMPLES=F.blurSamples,m.defines.VSM_SAMPLES=F.blurSamples,d.needsUpdate=!0,m.needsUpdate=!0),F.mapPass===null&&(F.mapPass=new Fi(s.x,s.y)),d.uniforms.shadow_pass.value=F.map.texture,d.uniforms.resolution.value=F.mapSize,d.uniforms.radius.value=F.radius,i.setRenderTarget(F.mapPass),i.clear(),i.renderBufferDirect(z,null,K,d,S,null),m.uniforms.shadow_pass.value=F.mapPass.texture,m.uniforms.resolution.value=F.mapSize,m.uniforms.radius.value=F.radius,i.setRenderTarget(F.map),i.clear(),i.renderBufferDirect(z,null,K,m,S,null)}function M(F,z,K,w){let U=null,$=K.isPointLight===!0?F.customDistanceMaterial:F.customDepthMaterial;if($!==void 0)U=$;else if(U=K.isPointLight===!0?c:o,i.localClippingEnabled&&z.clipShadows===!0&&Array.isArray(z.clippingPlanes)&&z.clippingPlanes.length!==0||z.displacementMap&&z.displacementScale!==0||z.alphaMap&&z.alphaTest>0||z.map&&z.alphaTest>0){let ot=U.uuid,yt=z.uuid,X=l[ot];X===void 0&&(X={},l[ot]=X);let j=X[yt];j===void 0&&(j=U.clone(),X[yt]=j,z.addEventListener("dispose",W)),U=j}if(U.visible=z.visible,U.wireframe=z.wireframe,w===Ii?U.side=z.shadowSide!==null?z.shadowSide:z.side:U.side=z.shadowSide!==null?z.shadowSide:f[z.side],U.alphaMap=z.alphaMap,U.alphaTest=z.alphaTest,U.map=z.map,U.clipShadows=z.clipShadows,U.clippingPlanes=z.clippingPlanes,U.clipIntersection=z.clipIntersection,U.displacementMap=z.displacementMap,U.displacementScale=z.displacementScale,U.displacementBias=z.displacementBias,U.wireframeLinewidth=z.wireframeLinewidth,U.linewidth=z.linewidth,K.isPointLight===!0&&U.isMeshDistanceMaterial===!0){let ot=i.properties.get(U);ot.light=K}return U}function N(F,z,K,w,U){if(F.visible===!1)return;if(F.layers.test(z.layers)&&(F.isMesh||F.isLine||F.isPoints)&&(F.castShadow||F.receiveShadow&&U===Ii)&&(!F.frustumCulled||n.intersectsObject(F))){F.modelViewMatrix.multiplyMatrices(K.matrixWorldInverse,F.matrixWorld);let yt=t.update(F),X=F.material;if(Array.isArray(X)){let j=yt.groups;for(let tt=0,nt=j.length;tt<nt;tt++){let ft=j[tt],it=X[ft.materialIndex];if(it&&it.visible){let ct=M(F,it,w,U);F.onBeforeShadow(i,F,z,K,yt,ct,ft),i.renderBufferDirect(K,null,yt,ct,F,ft),F.onAfterShadow(i,F,z,K,yt,ct,ft)}}}else if(X.visible){let j=M(F,X,w,U);F.onBeforeShadow(i,F,z,K,yt,j,null),i.renderBufferDirect(K,null,yt,j,F,null),F.onAfterShadow(i,F,z,K,yt,j,null)}}let ot=F.children;for(let yt=0,X=ot.length;yt<X;yt++)N(ot[yt],z,K,w,U)}function W(F){F.target.removeEventListener("dispose",W);for(let K in l){let w=l[K],U=F.target.uuid;U in w&&(w[U].dispose(),delete w[U])}}}function nx(i,t,e){let n=e.isWebGL2;function s(){let V=!1,Rt=new Ke,Ut=null,re=new Ke(0,0,0,0);return{setMask:function(jt){Ut!==jt&&!V&&(i.colorMask(jt,jt,jt,jt),Ut=jt)},setLocked:function(jt){V=jt},setClear:function(jt,Fe,Be,sn,_n){_n===!0&&(jt*=sn,Fe*=sn,Be*=sn),Rt.set(jt,Fe,Be,sn),re.equals(Rt)===!1&&(i.clearColor(jt,Fe,Be,sn),re.copy(Rt))},reset:function(){V=!1,Ut=null,re.set(-1,0,0,0)}}}function r(){let V=!1,Rt=null,Ut=null,re=null;return{setTest:function(jt){jt?Jt(i.DEPTH_TEST):Vt(i.DEPTH_TEST)},setMask:function(jt){Rt!==jt&&!V&&(i.depthMask(jt),Rt=jt)},setFunc:function(jt){if(Ut!==jt){switch(jt){case wd:i.depthFunc(i.NEVER);break;case Td:i.depthFunc(i.ALWAYS);break;case Ad:i.depthFunc(i.LESS);break;case na:i.depthFunc(i.LEQUAL);break;case Rd:i.depthFunc(i.EQUAL);break;case Cd:i.depthFunc(i.GEQUAL);break;case Pd:i.depthFunc(i.GREATER);break;case Id:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}Ut=jt}},setLocked:function(jt){V=jt},setClear:function(jt){re!==jt&&(i.clearDepth(jt),re=jt)},reset:function(){V=!1,Rt=null,Ut=null,re=null}}}function a(){let V=!1,Rt=null,Ut=null,re=null,jt=null,Fe=null,Be=null,sn=null,_n=null;return{setTest:function(Ie){V||(Ie?Jt(i.STENCIL_TEST):Vt(i.STENCIL_TEST))},setMask:function(Ie){Rt!==Ie&&!V&&(i.stencilMask(Ie),Rt=Ie)},setFunc:function(Ie,fn,Vn){(Ut!==Ie||re!==fn||jt!==Vn)&&(i.stencilFunc(Ie,fn,Vn),Ut=Ie,re=fn,jt=Vn)},setOp:function(Ie,fn,Vn){(Fe!==Ie||Be!==fn||sn!==Vn)&&(i.stencilOp(Ie,fn,Vn),Fe=Ie,Be=fn,sn=Vn)},setLocked:function(Ie){V=Ie},setClear:function(Ie){_n!==Ie&&(i.clearStencil(Ie),_n=Ie)},reset:function(){V=!1,Rt=null,Ut=null,re=null,jt=null,Fe=null,Be=null,sn=null,_n=null}}}let o=new s,c=new r,l=new a,h=new WeakMap,f=new WeakMap,d={},m={},x=new WeakMap,S=[],_=null,g=!1,A=null,M=null,N=null,W=null,F=null,z=null,K=null,w=new fe(0,0,0),U=0,$=!1,ot=null,yt=null,X=null,j=null,tt=null,nt=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),ft=!1,it=0,ct=i.getParameter(i.VERSION);ct.indexOf("WebGL")!==-1?(it=parseFloat(/^WebGL (\d)/.exec(ct)[1]),ft=it>=1):ct.indexOf("OpenGL ES")!==-1&&(it=parseFloat(/^OpenGL ES (\d)/.exec(ct)[1]),ft=it>=2);let lt=null,Dt={},st=i.getParameter(i.SCISSOR_BOX),ut=i.getParameter(i.VIEWPORT),Nt=new Ke().fromArray(st),Ot=new Ke().fromArray(ut);function Bt(V,Rt,Ut,re){let jt=new Uint8Array(4),Fe=i.createTexture();i.bindTexture(V,Fe),i.texParameteri(V,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(V,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Be=0;Be<Ut;Be++)n&&(V===i.TEXTURE_3D||V===i.TEXTURE_2D_ARRAY)?i.texImage3D(Rt,0,i.RGBA,1,1,re,0,i.RGBA,i.UNSIGNED_BYTE,jt):i.texImage2D(Rt+Be,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,jt);return Fe}let se={};se[i.TEXTURE_2D]=Bt(i.TEXTURE_2D,i.TEXTURE_2D,1),se[i.TEXTURE_CUBE_MAP]=Bt(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),n&&(se[i.TEXTURE_2D_ARRAY]=Bt(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),se[i.TEXTURE_3D]=Bt(i.TEXTURE_3D,i.TEXTURE_3D,1,1)),o.setClear(0,0,0,1),c.setClear(1),l.setClear(0),Jt(i.DEPTH_TEST),c.setFunc(na),It(!1),C(Uh),Jt(i.CULL_FACE),ht(Ki);function Jt(V){d[V]!==!0&&(i.enable(V),d[V]=!0)}function Vt(V){d[V]!==!1&&(i.disable(V),d[V]=!1)}function ce(V,Rt){return m[V]!==Rt?(i.bindFramebuffer(V,Rt),m[V]=Rt,n&&(V===i.DRAW_FRAMEBUFFER&&(m[i.FRAMEBUFFER]=Rt),V===i.FRAMEBUFFER&&(m[i.DRAW_FRAMEBUFFER]=Rt)),!0):!1}function k(V,Rt){let Ut=S,re=!1;if(V)if(Ut=x.get(Rt),Ut===void 0&&(Ut=[],x.set(Rt,Ut)),V.isWebGLMultipleRenderTargets){let jt=V.texture;if(Ut.length!==jt.length||Ut[0]!==i.COLOR_ATTACHMENT0){for(let Fe=0,Be=jt.length;Fe<Be;Fe++)Ut[Fe]=i.COLOR_ATTACHMENT0+Fe;Ut.length=jt.length,re=!0}}else Ut[0]!==i.COLOR_ATTACHMENT0&&(Ut[0]=i.COLOR_ATTACHMENT0,re=!0);else Ut[0]!==i.BACK&&(Ut[0]=i.BACK,re=!0);re&&(e.isWebGL2?i.drawBuffers(Ut):t.get("WEBGL_draw_buffers").drawBuffersWEBGL(Ut))}function Tt(V){return _!==V?(i.useProgram(V),_=V,!0):!1}let rt={[ys]:i.FUNC_ADD,[hd]:i.FUNC_SUBTRACT,[ud]:i.FUNC_REVERSE_SUBTRACT};if(n)rt[Fh]=i.MIN,rt[Oh]=i.MAX;else{let V=t.get("EXT_blend_minmax");V!==null&&(rt[Fh]=V.MIN_EXT,rt[Oh]=V.MAX_EXT)}let bt={[fd]:i.ZERO,[dd]:i.ONE,[pd]:i.SRC_COLOR,[Hc]:i.SRC_ALPHA,[yd]:i.SRC_ALPHA_SATURATE,[xd]:i.DST_COLOR,[gd]:i.DST_ALPHA,[md]:i.ONE_MINUS_SRC_COLOR,[Gc]:i.ONE_MINUS_SRC_ALPHA,[vd]:i.ONE_MINUS_DST_COLOR,[_d]:i.ONE_MINUS_DST_ALPHA,[Md]:i.CONSTANT_COLOR,[Sd]:i.ONE_MINUS_CONSTANT_COLOR,[bd]:i.CONSTANT_ALPHA,[Ed]:i.ONE_MINUS_CONSTANT_ALPHA};function ht(V,Rt,Ut,re,jt,Fe,Be,sn,_n,Ie){if(V===Ki){g===!0&&(Vt(i.BLEND),g=!1);return}if(g===!1&&(Jt(i.BLEND),g=!0),V!==ld){if(V!==A||Ie!==$){if((M!==ys||F!==ys)&&(i.blendEquation(i.FUNC_ADD),M=ys,F=ys),Ie)switch(V){case or:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case lr:i.blendFunc(i.ONE,i.ONE);break;case Dh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Nh:i.blendFuncSeparate(i.ZERO,i.SRC_COLOR,i.ZERO,i.SRC_ALPHA);break;default:console.error("THREE.WebGLState: Invalid blending: ",V);break}else switch(V){case or:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case lr:i.blendFunc(i.SRC_ALPHA,i.ONE);break;case Dh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Nh:i.blendFunc(i.ZERO,i.SRC_COLOR);break;default:console.error("THREE.WebGLState: Invalid blending: ",V);break}N=null,W=null,z=null,K=null,w.set(0,0,0),U=0,A=V,$=Ie}return}jt=jt||Rt,Fe=Fe||Ut,Be=Be||re,(Rt!==M||jt!==F)&&(i.blendEquationSeparate(rt[Rt],rt[jt]),M=Rt,F=jt),(Ut!==N||re!==W||Fe!==z||Be!==K)&&(i.blendFuncSeparate(bt[Ut],bt[re],bt[Fe],bt[Be]),N=Ut,W=re,z=Fe,K=Be),(sn.equals(w)===!1||_n!==U)&&(i.blendColor(sn.r,sn.g,sn.b,_n),w.copy(sn),U=_n),A=V,$=!1}function Yt(V,Rt){V.side===ln?Vt(i.CULL_FACE):Jt(i.CULL_FACE);let Ut=V.side===wn;Rt&&(Ut=!Ut),It(Ut),V.blending===or&&V.transparent===!1?ht(Ki):ht(V.blending,V.blendEquation,V.blendSrc,V.blendDst,V.blendEquationAlpha,V.blendSrcAlpha,V.blendDstAlpha,V.blendColor,V.blendAlpha,V.premultipliedAlpha),c.setFunc(V.depthFunc),c.setTest(V.depthTest),c.setMask(V.depthWrite),o.setMask(V.colorWrite);let re=V.stencilWrite;l.setTest(re),re&&(l.setMask(V.stencilWriteMask),l.setFunc(V.stencilFunc,V.stencilRef,V.stencilFuncMask),l.setOp(V.stencilFail,V.stencilZFail,V.stencilZPass)),Y(V.polygonOffset,V.polygonOffsetFactor,V.polygonOffsetUnits),V.alphaToCoverage===!0?Jt(i.SAMPLE_ALPHA_TO_COVERAGE):Vt(i.SAMPLE_ALPHA_TO_COVERAGE)}function It(V){ot!==V&&(V?i.frontFace(i.CW):i.frontFace(i.CCW),ot=V)}function C(V){V!==ad?(Jt(i.CULL_FACE),V!==yt&&(V===Uh?i.cullFace(i.BACK):V===cd?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Vt(i.CULL_FACE),yt=V}function E(V){V!==X&&(ft&&i.lineWidth(V),X=V)}function Y(V,Rt,Ut){V?(Jt(i.POLYGON_OFFSET_FILL),(j!==Rt||tt!==Ut)&&(i.polygonOffset(Rt,Ut),j=Rt,tt=Ut)):Vt(i.POLYGON_OFFSET_FILL)}function vt(V){V?Jt(i.SCISSOR_TEST):Vt(i.SCISSOR_TEST)}function gt(V){V===void 0&&(V=i.TEXTURE0+nt-1),lt!==V&&(i.activeTexture(V),lt=V)}function _t(V,Rt,Ut){Ut===void 0&&(lt===null?Ut=i.TEXTURE0+nt-1:Ut=lt);let re=Dt[Ut];re===void 0&&(re={type:void 0,texture:void 0},Dt[Ut]=re),(re.type!==V||re.texture!==Rt)&&(lt!==Ut&&(i.activeTexture(Ut),lt=Ut),i.bindTexture(V,Rt||se[V]),re.type=V,re.texture=Rt)}function Ht(){let V=Dt[lt];V!==void 0&&V.type!==void 0&&(i.bindTexture(V.type,null),V.type=void 0,V.texture=void 0)}function Lt(){try{i.compressedTexImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function At(){try{i.compressedTexImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ee(){try{i.texSubImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function pe(){try{i.texSubImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function pt(){try{i.compressedTexSubImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Pe(){try{i.compressedTexSubImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Ee(){try{i.texStorage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function qt(){try{i.texStorage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function Kt(){try{i.texImage2D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function zt(){try{i.texImage3D.apply(i,arguments)}catch(V){console.error("THREE.WebGLState:",V)}}function ae(V){Nt.equals(V)===!1&&(i.scissor(V.x,V.y,V.z,V.w),Nt.copy(V))}function Ue(V){Ot.equals(V)===!1&&(i.viewport(V.x,V.y,V.z,V.w),Ot.copy(V))}function qe(V,Rt){let Ut=f.get(Rt);Ut===void 0&&(Ut=new WeakMap,f.set(Rt,Ut));let re=Ut.get(V);re===void 0&&(re=i.getUniformBlockIndex(Rt,V.name),Ut.set(V,re))}function Qt(V,Rt){let re=f.get(Rt).get(V);h.get(Rt)!==re&&(i.uniformBlockBinding(Rt,re,V.__bindingPointIndex),h.set(Rt,re))}function wt(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),n===!0&&(i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null)),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),d={},lt=null,Dt={},m={},x=new WeakMap,S=[],_=null,g=!1,A=null,M=null,N=null,W=null,F=null,z=null,K=null,w=new fe(0,0,0),U=0,$=!1,ot=null,yt=null,X=null,j=null,tt=null,Nt.set(0,0,i.canvas.width,i.canvas.height),Ot.set(0,0,i.canvas.width,i.canvas.height),o.reset(),c.reset(),l.reset()}return{buffers:{color:o,depth:c,stencil:l},enable:Jt,disable:Vt,bindFramebuffer:ce,drawBuffers:k,useProgram:Tt,setBlending:ht,setMaterial:Yt,setFlipSided:It,setCullFace:C,setLineWidth:E,setPolygonOffset:Y,setScissorTest:vt,activeTexture:gt,bindTexture:_t,unbindTexture:Ht,compressedTexImage2D:Lt,compressedTexImage3D:At,texImage2D:Kt,texImage3D:zt,updateUBOMapping:qe,uniformBlockBinding:Qt,texStorage2D:Ee,texStorage3D:qt,texSubImage2D:ee,texSubImage3D:pe,compressedTexSubImage2D:pt,compressedTexSubImage3D:Pe,scissor:ae,viewport:Ue,reset:wt}}function ix(i,t,e,n,s,r,a){let o=s.isWebGL2,c=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),h=new WeakMap,f,d=new WeakMap,m=!1;try{m=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function x(C,E){return m?new OffscreenCanvas(C,E):qr("canvas")}function S(C,E,Y,vt){let gt=1;if((C.width>vt||C.height>vt)&&(gt=vt/Math.max(C.width,C.height)),gt<1||E===!0)if(typeof HTMLImageElement<"u"&&C instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&C instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&C instanceof ImageBitmap){let _t=E?la:Math.floor,Ht=_t(gt*C.width),Lt=_t(gt*C.height);f===void 0&&(f=x(Ht,Lt));let At=Y?x(Ht,Lt):f;return At.width=Ht,At.height=Lt,At.getContext("2d").drawImage(C,0,0,Ht,Lt),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+C.width+"x"+C.height+") to ("+Ht+"x"+Lt+")."),At}else return"data"in C&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+C.width+"x"+C.height+")."),C;return C}function _(C){return qc(C.width)&&qc(C.height)}function g(C){return o?!1:C.wrapS!==Un||C.wrapT!==Un||C.minFilter!==Ln&&C.minFilter!==Qn}function A(C,E){return C.generateMipmaps&&E&&C.minFilter!==Ln&&C.minFilter!==Qn}function M(C){i.generateMipmap(C)}function N(C,E,Y,vt,gt=!1){if(o===!1)return E;if(C!==null){if(i[C]!==void 0)return i[C];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+C+"'")}let _t=E;if(E===i.RED&&(Y===i.FLOAT&&(_t=i.R32F),Y===i.HALF_FLOAT&&(_t=i.R16F),Y===i.UNSIGNED_BYTE&&(_t=i.R8)),E===i.RED_INTEGER&&(Y===i.UNSIGNED_BYTE&&(_t=i.R8UI),Y===i.UNSIGNED_SHORT&&(_t=i.R16UI),Y===i.UNSIGNED_INT&&(_t=i.R32UI),Y===i.BYTE&&(_t=i.R8I),Y===i.SHORT&&(_t=i.R16I),Y===i.INT&&(_t=i.R32I)),E===i.RG&&(Y===i.FLOAT&&(_t=i.RG32F),Y===i.HALF_FLOAT&&(_t=i.RG16F),Y===i.UNSIGNED_BYTE&&(_t=i.RG8)),E===i.RGBA){let Ht=gt?ra:ke.getTransfer(vt);Y===i.FLOAT&&(_t=i.RGBA32F),Y===i.HALF_FLOAT&&(_t=i.RGBA16F),Y===i.UNSIGNED_BYTE&&(_t=Ht===Ye?i.SRGB8_ALPHA8:i.RGBA8),Y===i.UNSIGNED_SHORT_4_4_4_4&&(_t=i.RGBA4),Y===i.UNSIGNED_SHORT_5_5_5_1&&(_t=i.RGB5_A1)}return(_t===i.R16F||_t===i.R32F||_t===i.RG16F||_t===i.RG32F||_t===i.RGBA16F||_t===i.RGBA32F)&&t.get("EXT_color_buffer_float"),_t}function W(C,E,Y){return A(C,Y)===!0||C.isFramebufferTexture&&C.minFilter!==Ln&&C.minFilter!==Qn?Math.log2(Math.max(E.width,E.height))+1:C.mipmaps!==void 0&&C.mipmaps.length>0?C.mipmaps.length:C.isCompressedTexture&&Array.isArray(C.image)?E.mipmaps.length:1}function F(C){return C===Ln||C===Bh||C===ac?i.NEAREST:i.LINEAR}function z(C){let E=C.target;E.removeEventListener("dispose",z),w(E),E.isVideoTexture&&h.delete(E)}function K(C){let E=C.target;E.removeEventListener("dispose",K),$(E)}function w(C){let E=n.get(C);if(E.__webglInit===void 0)return;let Y=C.source,vt=d.get(Y);if(vt){let gt=vt[E.__cacheKey];gt.usedTimes--,gt.usedTimes===0&&U(C),Object.keys(vt).length===0&&d.delete(Y)}n.remove(C)}function U(C){let E=n.get(C);i.deleteTexture(E.__webglTexture);let Y=C.source,vt=d.get(Y);delete vt[E.__cacheKey],a.memory.textures--}function $(C){let E=C.texture,Y=n.get(C),vt=n.get(E);if(vt.__webglTexture!==void 0&&(i.deleteTexture(vt.__webglTexture),a.memory.textures--),C.depthTexture&&C.depthTexture.dispose(),C.isWebGLCubeRenderTarget)for(let gt=0;gt<6;gt++){if(Array.isArray(Y.__webglFramebuffer[gt]))for(let _t=0;_t<Y.__webglFramebuffer[gt].length;_t++)i.deleteFramebuffer(Y.__webglFramebuffer[gt][_t]);else i.deleteFramebuffer(Y.__webglFramebuffer[gt]);Y.__webglDepthbuffer&&i.deleteRenderbuffer(Y.__webglDepthbuffer[gt])}else{if(Array.isArray(Y.__webglFramebuffer))for(let gt=0;gt<Y.__webglFramebuffer.length;gt++)i.deleteFramebuffer(Y.__webglFramebuffer[gt]);else i.deleteFramebuffer(Y.__webglFramebuffer);if(Y.__webglDepthbuffer&&i.deleteRenderbuffer(Y.__webglDepthbuffer),Y.__webglMultisampledFramebuffer&&i.deleteFramebuffer(Y.__webglMultisampledFramebuffer),Y.__webglColorRenderbuffer)for(let gt=0;gt<Y.__webglColorRenderbuffer.length;gt++)Y.__webglColorRenderbuffer[gt]&&i.deleteRenderbuffer(Y.__webglColorRenderbuffer[gt]);Y.__webglDepthRenderbuffer&&i.deleteRenderbuffer(Y.__webglDepthRenderbuffer)}if(C.isWebGLMultipleRenderTargets)for(let gt=0,_t=E.length;gt<_t;gt++){let Ht=n.get(E[gt]);Ht.__webglTexture&&(i.deleteTexture(Ht.__webglTexture),a.memory.textures--),n.remove(E[gt])}n.remove(E),n.remove(C)}let ot=0;function yt(){ot=0}function X(){let C=ot;return C>=s.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+C+" texture units while this GPU supports only "+s.maxTextures),ot+=1,C}function j(C){let E=[];return E.push(C.wrapS),E.push(C.wrapT),E.push(C.wrapR||0),E.push(C.magFilter),E.push(C.minFilter),E.push(C.anisotropy),E.push(C.internalFormat),E.push(C.format),E.push(C.type),E.push(C.generateMipmaps),E.push(C.premultiplyAlpha),E.push(C.flipY),E.push(C.unpackAlignment),E.push(C.colorSpace),E.join()}function tt(C,E){let Y=n.get(C);if(C.isVideoTexture&&Yt(C),C.isRenderTargetTexture===!1&&C.version>0&&Y.__version!==C.version){let vt=C.image;if(vt===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(vt.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{Nt(Y,C,E);return}}e.bindTexture(i.TEXTURE_2D,Y.__webglTexture,i.TEXTURE0+E)}function nt(C,E){let Y=n.get(C);if(C.version>0&&Y.__version!==C.version){Nt(Y,C,E);return}e.bindTexture(i.TEXTURE_2D_ARRAY,Y.__webglTexture,i.TEXTURE0+E)}function ft(C,E){let Y=n.get(C);if(C.version>0&&Y.__version!==C.version){Nt(Y,C,E);return}e.bindTexture(i.TEXTURE_3D,Y.__webglTexture,i.TEXTURE0+E)}function it(C,E){let Y=n.get(C);if(C.version>0&&Y.__version!==C.version){Ot(Y,C,E);return}e.bindTexture(i.TEXTURE_CUBE_MAP,Y.__webglTexture,i.TEXTURE0+E)}let ct={[ws]:i.REPEAT,[Un]:i.CLAMP_TO_EDGE,[Xc]:i.MIRRORED_REPEAT},lt={[Ln]:i.NEAREST,[Bh]:i.NEAREST_MIPMAP_NEAREST,[ac]:i.NEAREST_MIPMAP_LINEAR,[Qn]:i.LINEAR,[zd]:i.LINEAR_MIPMAP_NEAREST,[Wr]:i.LINEAR_MIPMAP_LINEAR},Dt={[Jd]:i.NEVER,[np]:i.ALWAYS,[Kd]:i.LESS,[Tf]:i.LEQUAL,[jd]:i.EQUAL,[ep]:i.GEQUAL,[Qd]:i.GREATER,[tp]:i.NOTEQUAL};function st(C,E,Y){if(Y?(i.texParameteri(C,i.TEXTURE_WRAP_S,ct[E.wrapS]),i.texParameteri(C,i.TEXTURE_WRAP_T,ct[E.wrapT]),(C===i.TEXTURE_3D||C===i.TEXTURE_2D_ARRAY)&&i.texParameteri(C,i.TEXTURE_WRAP_R,ct[E.wrapR]),i.texParameteri(C,i.TEXTURE_MAG_FILTER,lt[E.magFilter]),i.texParameteri(C,i.TEXTURE_MIN_FILTER,lt[E.minFilter])):(i.texParameteri(C,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(C,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE),(C===i.TEXTURE_3D||C===i.TEXTURE_2D_ARRAY)&&i.texParameteri(C,i.TEXTURE_WRAP_R,i.CLAMP_TO_EDGE),(E.wrapS!==Un||E.wrapT!==Un)&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.wrapS and Texture.wrapT should be set to THREE.ClampToEdgeWrapping."),i.texParameteri(C,i.TEXTURE_MAG_FILTER,F(E.magFilter)),i.texParameteri(C,i.TEXTURE_MIN_FILTER,F(E.minFilter)),E.minFilter!==Ln&&E.minFilter!==Qn&&console.warn("THREE.WebGLRenderer: Texture is not power of two. Texture.minFilter should be set to THREE.NearestFilter or THREE.LinearFilter.")),E.compareFunction&&(i.texParameteri(C,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(C,i.TEXTURE_COMPARE_FUNC,Dt[E.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){let vt=t.get("EXT_texture_filter_anisotropic");if(E.magFilter===Ln||E.minFilter!==ac&&E.minFilter!==Wr||E.type===Ji&&t.has("OES_texture_float_linear")===!1||o===!1&&E.type===Xr&&t.has("OES_texture_half_float_linear")===!1)return;(E.anisotropy>1||n.get(E).__currentAnisotropy)&&(i.texParameterf(C,vt.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(E.anisotropy,s.getMaxAnisotropy())),n.get(E).__currentAnisotropy=E.anisotropy)}}function ut(C,E){let Y=!1;C.__webglInit===void 0&&(C.__webglInit=!0,E.addEventListener("dispose",z));let vt=E.source,gt=d.get(vt);gt===void 0&&(gt={},d.set(vt,gt));let _t=j(E);if(_t!==C.__cacheKey){gt[_t]===void 0&&(gt[_t]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,Y=!0),gt[_t].usedTimes++;let Ht=gt[C.__cacheKey];Ht!==void 0&&(gt[C.__cacheKey].usedTimes--,Ht.usedTimes===0&&U(E)),C.__cacheKey=_t,C.__webglTexture=gt[_t].texture}return Y}function Nt(C,E,Y){let vt=i.TEXTURE_2D;(E.isDataArrayTexture||E.isCompressedArrayTexture)&&(vt=i.TEXTURE_2D_ARRAY),E.isData3DTexture&&(vt=i.TEXTURE_3D);let gt=ut(C,E),_t=E.source;e.bindTexture(vt,C.__webglTexture,i.TEXTURE0+Y);let Ht=n.get(_t);if(_t.version!==Ht.__version||gt===!0){e.activeTexture(i.TEXTURE0+Y);let Lt=ke.getPrimaries(ke.workingColorSpace),At=E.colorSpace===ti?null:ke.getPrimaries(E.colorSpace),ee=E.colorSpace===ti||Lt===At?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,ee);let pe=g(E)&&_(E.image)===!1,pt=S(E.image,pe,!1,s.maxTextureSize);pt=It(E,pt);let Pe=_(pt)||o,Ee=r.convert(E.format,E.colorSpace),qt=r.convert(E.type),Kt=N(E.internalFormat,Ee,qt,E.colorSpace,E.isVideoTexture);st(vt,E,Pe);let zt,ae=E.mipmaps,Ue=o&&E.isVideoTexture!==!0&&Kt!==bf,qe=Ht.__version===void 0||gt===!0,Qt=W(E,pt,Pe);if(E.isDepthTexture)Kt=i.DEPTH_COMPONENT,o?E.type===Ji?Kt=i.DEPTH_COMPONENT32F:E.type===$i?Kt=i.DEPTH_COMPONENT24:E.type===Ss?Kt=i.DEPTH24_STENCIL8:Kt=i.DEPTH_COMPONENT16:E.type===Ji&&console.error("WebGLRenderer: Floating point depth texture requires WebGL2."),E.format===bs&&Kt===i.DEPTH_COMPONENT&&E.type!==Dl&&E.type!==$i&&(console.warn("THREE.WebGLRenderer: Use UnsignedShortType or UnsignedIntType for DepthFormat DepthTexture."),E.type=$i,qt=r.convert(E.type)),E.format===fr&&Kt===i.DEPTH_COMPONENT&&(Kt=i.DEPTH_STENCIL,E.type!==Ss&&(console.warn("THREE.WebGLRenderer: Use UnsignedInt248Type for DepthStencilFormat DepthTexture."),E.type=Ss,qt=r.convert(E.type))),qe&&(Ue?e.texStorage2D(i.TEXTURE_2D,1,Kt,pt.width,pt.height):e.texImage2D(i.TEXTURE_2D,0,Kt,pt.width,pt.height,0,Ee,qt,null));else if(E.isDataTexture)if(ae.length>0&&Pe){Ue&&qe&&e.texStorage2D(i.TEXTURE_2D,Qt,Kt,ae[0].width,ae[0].height);for(let wt=0,V=ae.length;wt<V;wt++)zt=ae[wt],Ue?e.texSubImage2D(i.TEXTURE_2D,wt,0,0,zt.width,zt.height,Ee,qt,zt.data):e.texImage2D(i.TEXTURE_2D,wt,Kt,zt.width,zt.height,0,Ee,qt,zt.data);E.generateMipmaps=!1}else Ue?(qe&&e.texStorage2D(i.TEXTURE_2D,Qt,Kt,pt.width,pt.height),e.texSubImage2D(i.TEXTURE_2D,0,0,0,pt.width,pt.height,Ee,qt,pt.data)):e.texImage2D(i.TEXTURE_2D,0,Kt,pt.width,pt.height,0,Ee,qt,pt.data);else if(E.isCompressedTexture)if(E.isCompressedArrayTexture){Ue&&qe&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Qt,Kt,ae[0].width,ae[0].height,pt.depth);for(let wt=0,V=ae.length;wt<V;wt++)zt=ae[wt],E.format!==fi?Ee!==null?Ue?e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,wt,0,0,0,zt.width,zt.height,pt.depth,Ee,zt.data,0,0):e.compressedTexImage3D(i.TEXTURE_2D_ARRAY,wt,Kt,zt.width,zt.height,pt.depth,0,zt.data,0,0):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Ue?e.texSubImage3D(i.TEXTURE_2D_ARRAY,wt,0,0,0,zt.width,zt.height,pt.depth,Ee,qt,zt.data):e.texImage3D(i.TEXTURE_2D_ARRAY,wt,Kt,zt.width,zt.height,pt.depth,0,Ee,qt,zt.data)}else{Ue&&qe&&e.texStorage2D(i.TEXTURE_2D,Qt,Kt,ae[0].width,ae[0].height);for(let wt=0,V=ae.length;wt<V;wt++)zt=ae[wt],E.format!==fi?Ee!==null?Ue?e.compressedTexSubImage2D(i.TEXTURE_2D,wt,0,0,zt.width,zt.height,Ee,zt.data):e.compressedTexImage2D(i.TEXTURE_2D,wt,Kt,zt.width,zt.height,0,zt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Ue?e.texSubImage2D(i.TEXTURE_2D,wt,0,0,zt.width,zt.height,Ee,qt,zt.data):e.texImage2D(i.TEXTURE_2D,wt,Kt,zt.width,zt.height,0,Ee,qt,zt.data)}else if(E.isDataArrayTexture)Ue?(qe&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Qt,Kt,pt.width,pt.height,pt.depth),e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,pt.width,pt.height,pt.depth,Ee,qt,pt.data)):e.texImage3D(i.TEXTURE_2D_ARRAY,0,Kt,pt.width,pt.height,pt.depth,0,Ee,qt,pt.data);else if(E.isData3DTexture)Ue?(qe&&e.texStorage3D(i.TEXTURE_3D,Qt,Kt,pt.width,pt.height,pt.depth),e.texSubImage3D(i.TEXTURE_3D,0,0,0,0,pt.width,pt.height,pt.depth,Ee,qt,pt.data)):e.texImage3D(i.TEXTURE_3D,0,Kt,pt.width,pt.height,pt.depth,0,Ee,qt,pt.data);else if(E.isFramebufferTexture){if(qe)if(Ue)e.texStorage2D(i.TEXTURE_2D,Qt,Kt,pt.width,pt.height);else{let wt=pt.width,V=pt.height;for(let Rt=0;Rt<Qt;Rt++)e.texImage2D(i.TEXTURE_2D,Rt,Kt,wt,V,0,Ee,qt,null),wt>>=1,V>>=1}}else if(ae.length>0&&Pe){Ue&&qe&&e.texStorage2D(i.TEXTURE_2D,Qt,Kt,ae[0].width,ae[0].height);for(let wt=0,V=ae.length;wt<V;wt++)zt=ae[wt],Ue?e.texSubImage2D(i.TEXTURE_2D,wt,0,0,Ee,qt,zt):e.texImage2D(i.TEXTURE_2D,wt,Kt,Ee,qt,zt);E.generateMipmaps=!1}else Ue?(qe&&e.texStorage2D(i.TEXTURE_2D,Qt,Kt,pt.width,pt.height),e.texSubImage2D(i.TEXTURE_2D,0,0,0,Ee,qt,pt)):e.texImage2D(i.TEXTURE_2D,0,Kt,Ee,qt,pt);A(E,Pe)&&M(vt),Ht.__version=_t.version,E.onUpdate&&E.onUpdate(E)}C.__version=E.version}function Ot(C,E,Y){if(E.image.length!==6)return;let vt=ut(C,E),gt=E.source;e.bindTexture(i.TEXTURE_CUBE_MAP,C.__webglTexture,i.TEXTURE0+Y);let _t=n.get(gt);if(gt.version!==_t.__version||vt===!0){e.activeTexture(i.TEXTURE0+Y);let Ht=ke.getPrimaries(ke.workingColorSpace),Lt=E.colorSpace===ti?null:ke.getPrimaries(E.colorSpace),At=E.colorSpace===ti||Ht===Lt?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,At);let ee=E.isCompressedTexture||E.image[0].isCompressedTexture,pe=E.image[0]&&E.image[0].isDataTexture,pt=[];for(let wt=0;wt<6;wt++)!ee&&!pe?pt[wt]=S(E.image[wt],!1,!0,s.maxCubemapSize):pt[wt]=pe?E.image[wt].image:E.image[wt],pt[wt]=It(E,pt[wt]);let Pe=pt[0],Ee=_(Pe)||o,qt=r.convert(E.format,E.colorSpace),Kt=r.convert(E.type),zt=N(E.internalFormat,qt,Kt,E.colorSpace),ae=o&&E.isVideoTexture!==!0,Ue=_t.__version===void 0||vt===!0,qe=W(E,Pe,Ee);st(i.TEXTURE_CUBE_MAP,E,Ee);let Qt;if(ee){ae&&Ue&&e.texStorage2D(i.TEXTURE_CUBE_MAP,qe,zt,Pe.width,Pe.height);for(let wt=0;wt<6;wt++){Qt=pt[wt].mipmaps;for(let V=0;V<Qt.length;V++){let Rt=Qt[V];E.format!==fi?qt!==null?ae?e.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V,0,0,Rt.width,Rt.height,qt,Rt.data):e.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V,zt,Rt.width,Rt.height,0,Rt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):ae?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V,0,0,Rt.width,Rt.height,qt,Kt,Rt.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V,zt,Rt.width,Rt.height,0,qt,Kt,Rt.data)}}}else{Qt=E.mipmaps,ae&&Ue&&(Qt.length>0&&qe++,e.texStorage2D(i.TEXTURE_CUBE_MAP,qe,zt,pt[0].width,pt[0].height));for(let wt=0;wt<6;wt++)if(pe){ae?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,0,0,0,pt[wt].width,pt[wt].height,qt,Kt,pt[wt].data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,0,zt,pt[wt].width,pt[wt].height,0,qt,Kt,pt[wt].data);for(let V=0;V<Qt.length;V++){let Ut=Qt[V].image[wt].image;ae?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V+1,0,0,Ut.width,Ut.height,qt,Kt,Ut.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V+1,zt,Ut.width,Ut.height,0,qt,Kt,Ut.data)}}else{ae?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,0,0,0,qt,Kt,pt[wt]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,0,zt,qt,Kt,pt[wt]);for(let V=0;V<Qt.length;V++){let Rt=Qt[V];ae?e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V+1,0,0,qt,Kt,Rt.image[wt]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+wt,V+1,zt,qt,Kt,Rt.image[wt])}}}A(E,Ee)&&M(i.TEXTURE_CUBE_MAP),_t.__version=gt.version,E.onUpdate&&E.onUpdate(E)}C.__version=E.version}function Bt(C,E,Y,vt,gt,_t){let Ht=r.convert(Y.format,Y.colorSpace),Lt=r.convert(Y.type),At=N(Y.internalFormat,Ht,Lt,Y.colorSpace);if(!n.get(E).__hasExternalTextures){let pe=Math.max(1,E.width>>_t),pt=Math.max(1,E.height>>_t);gt===i.TEXTURE_3D||gt===i.TEXTURE_2D_ARRAY?e.texImage3D(gt,_t,At,pe,pt,E.depth,0,Ht,Lt,null):e.texImage2D(gt,_t,At,pe,pt,0,Ht,Lt,null)}e.bindFramebuffer(i.FRAMEBUFFER,C),ht(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,vt,gt,n.get(Y).__webglTexture,0,bt(E)):(gt===i.TEXTURE_2D||gt>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&gt<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,vt,gt,n.get(Y).__webglTexture,_t),e.bindFramebuffer(i.FRAMEBUFFER,null)}function se(C,E,Y){if(i.bindRenderbuffer(i.RENDERBUFFER,C),E.depthBuffer&&!E.stencilBuffer){let vt=o===!0?i.DEPTH_COMPONENT24:i.DEPTH_COMPONENT16;if(Y||ht(E)){let gt=E.depthTexture;gt&&gt.isDepthTexture&&(gt.type===Ji?vt=i.DEPTH_COMPONENT32F:gt.type===$i&&(vt=i.DEPTH_COMPONENT24));let _t=bt(E);ht(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,_t,vt,E.width,E.height):i.renderbufferStorageMultisample(i.RENDERBUFFER,_t,vt,E.width,E.height)}else i.renderbufferStorage(i.RENDERBUFFER,vt,E.width,E.height);i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.RENDERBUFFER,C)}else if(E.depthBuffer&&E.stencilBuffer){let vt=bt(E);Y&&ht(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,vt,i.DEPTH24_STENCIL8,E.width,E.height):ht(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,vt,i.DEPTH24_STENCIL8,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,i.DEPTH_STENCIL,E.width,E.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.RENDERBUFFER,C)}else{let vt=E.isWebGLMultipleRenderTargets===!0?E.texture:[E.texture];for(let gt=0;gt<vt.length;gt++){let _t=vt[gt],Ht=r.convert(_t.format,_t.colorSpace),Lt=r.convert(_t.type),At=N(_t.internalFormat,Ht,Lt,_t.colorSpace),ee=bt(E);Y&&ht(E)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,ee,At,E.width,E.height):ht(E)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,ee,At,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,At,E.width,E.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Jt(C,E){if(E&&E.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(e.bindFramebuffer(i.FRAMEBUFFER,C),!(E.depthTexture&&E.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");(!n.get(E.depthTexture).__webglTexture||E.depthTexture.image.width!==E.width||E.depthTexture.image.height!==E.height)&&(E.depthTexture.image.width=E.width,E.depthTexture.image.height=E.height,E.depthTexture.needsUpdate=!0),tt(E.depthTexture,0);let vt=n.get(E.depthTexture).__webglTexture,gt=bt(E);if(E.depthTexture.format===bs)ht(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,vt,0,gt):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,vt,0);else if(E.depthTexture.format===fr)ht(E)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,vt,0,gt):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,vt,0);else throw new Error("Unknown depthTexture format")}function Vt(C){let E=n.get(C),Y=C.isWebGLCubeRenderTarget===!0;if(C.depthTexture&&!E.__autoAllocateDepthBuffer){if(Y)throw new Error("target.depthTexture not supported in Cube render targets");Jt(E.__webglFramebuffer,C)}else if(Y){E.__webglDepthbuffer=[];for(let vt=0;vt<6;vt++)e.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer[vt]),E.__webglDepthbuffer[vt]=i.createRenderbuffer(),se(E.__webglDepthbuffer[vt],C,!1)}else e.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer),E.__webglDepthbuffer=i.createRenderbuffer(),se(E.__webglDepthbuffer,C,!1);e.bindFramebuffer(i.FRAMEBUFFER,null)}function ce(C,E,Y){let vt=n.get(C);E!==void 0&&Bt(vt.__webglFramebuffer,C,C.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),Y!==void 0&&Vt(C)}function k(C){let E=C.texture,Y=n.get(C),vt=n.get(E);C.addEventListener("dispose",K),C.isWebGLMultipleRenderTargets!==!0&&(vt.__webglTexture===void 0&&(vt.__webglTexture=i.createTexture()),vt.__version=E.version,a.memory.textures++);let gt=C.isWebGLCubeRenderTarget===!0,_t=C.isWebGLMultipleRenderTargets===!0,Ht=_(C)||o;if(gt){Y.__webglFramebuffer=[];for(let Lt=0;Lt<6;Lt++)if(o&&E.mipmaps&&E.mipmaps.length>0){Y.__webglFramebuffer[Lt]=[];for(let At=0;At<E.mipmaps.length;At++)Y.__webglFramebuffer[Lt][At]=i.createFramebuffer()}else Y.__webglFramebuffer[Lt]=i.createFramebuffer()}else{if(o&&E.mipmaps&&E.mipmaps.length>0){Y.__webglFramebuffer=[];for(let Lt=0;Lt<E.mipmaps.length;Lt++)Y.__webglFramebuffer[Lt]=i.createFramebuffer()}else Y.__webglFramebuffer=i.createFramebuffer();if(_t)if(s.drawBuffers){let Lt=C.texture;for(let At=0,ee=Lt.length;At<ee;At++){let pe=n.get(Lt[At]);pe.__webglTexture===void 0&&(pe.__webglTexture=i.createTexture(),a.memory.textures++)}}else console.warn("THREE.WebGLRenderer: WebGLMultipleRenderTargets can only be used with WebGL2 or WEBGL_draw_buffers extension.");if(o&&C.samples>0&&ht(C)===!1){let Lt=_t?E:[E];Y.__webglMultisampledFramebuffer=i.createFramebuffer(),Y.__webglColorRenderbuffer=[],e.bindFramebuffer(i.FRAMEBUFFER,Y.__webglMultisampledFramebuffer);for(let At=0;At<Lt.length;At++){let ee=Lt[At];Y.__webglColorRenderbuffer[At]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,Y.__webglColorRenderbuffer[At]);let pe=r.convert(ee.format,ee.colorSpace),pt=r.convert(ee.type),Pe=N(ee.internalFormat,pe,pt,ee.colorSpace,C.isXRRenderTarget===!0),Ee=bt(C);i.renderbufferStorageMultisample(i.RENDERBUFFER,Ee,Pe,C.width,C.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+At,i.RENDERBUFFER,Y.__webglColorRenderbuffer[At])}i.bindRenderbuffer(i.RENDERBUFFER,null),C.depthBuffer&&(Y.__webglDepthRenderbuffer=i.createRenderbuffer(),se(Y.__webglDepthRenderbuffer,C,!0)),e.bindFramebuffer(i.FRAMEBUFFER,null)}}if(gt){e.bindTexture(i.TEXTURE_CUBE_MAP,vt.__webglTexture),st(i.TEXTURE_CUBE_MAP,E,Ht);for(let Lt=0;Lt<6;Lt++)if(o&&E.mipmaps&&E.mipmaps.length>0)for(let At=0;At<E.mipmaps.length;At++)Bt(Y.__webglFramebuffer[Lt][At],C,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Lt,At);else Bt(Y.__webglFramebuffer[Lt],C,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Lt,0);A(E,Ht)&&M(i.TEXTURE_CUBE_MAP),e.unbindTexture()}else if(_t){let Lt=C.texture;for(let At=0,ee=Lt.length;At<ee;At++){let pe=Lt[At],pt=n.get(pe);e.bindTexture(i.TEXTURE_2D,pt.__webglTexture),st(i.TEXTURE_2D,pe,Ht),Bt(Y.__webglFramebuffer,C,pe,i.COLOR_ATTACHMENT0+At,i.TEXTURE_2D,0),A(pe,Ht)&&M(i.TEXTURE_2D)}e.unbindTexture()}else{let Lt=i.TEXTURE_2D;if((C.isWebGL3DRenderTarget||C.isWebGLArrayRenderTarget)&&(o?Lt=C.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY:console.error("THREE.WebGLTextures: THREE.Data3DTexture and THREE.DataArrayTexture only supported with WebGL2.")),e.bindTexture(Lt,vt.__webglTexture),st(Lt,E,Ht),o&&E.mipmaps&&E.mipmaps.length>0)for(let At=0;At<E.mipmaps.length;At++)Bt(Y.__webglFramebuffer[At],C,E,i.COLOR_ATTACHMENT0,Lt,At);else Bt(Y.__webglFramebuffer,C,E,i.COLOR_ATTACHMENT0,Lt,0);A(E,Ht)&&M(Lt),e.unbindTexture()}C.depthBuffer&&Vt(C)}function Tt(C){let E=_(C)||o,Y=C.isWebGLMultipleRenderTargets===!0?C.texture:[C.texture];for(let vt=0,gt=Y.length;vt<gt;vt++){let _t=Y[vt];if(A(_t,E)){let Ht=C.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:i.TEXTURE_2D,Lt=n.get(_t).__webglTexture;e.bindTexture(Ht,Lt),M(Ht),e.unbindTexture()}}}function rt(C){if(o&&C.samples>0&&ht(C)===!1){let E=C.isWebGLMultipleRenderTargets?C.texture:[C.texture],Y=C.width,vt=C.height,gt=i.COLOR_BUFFER_BIT,_t=[],Ht=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,Lt=n.get(C),At=C.isWebGLMultipleRenderTargets===!0;if(At)for(let ee=0;ee<E.length;ee++)e.bindFramebuffer(i.FRAMEBUFFER,Lt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ee,i.RENDERBUFFER,null),e.bindFramebuffer(i.FRAMEBUFFER,Lt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ee,i.TEXTURE_2D,null,0);e.bindFramebuffer(i.READ_FRAMEBUFFER,Lt.__webglMultisampledFramebuffer),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,Lt.__webglFramebuffer);for(let ee=0;ee<E.length;ee++){_t.push(i.COLOR_ATTACHMENT0+ee),C.depthBuffer&&_t.push(Ht);let pe=Lt.__ignoreDepthValues!==void 0?Lt.__ignoreDepthValues:!1;if(pe===!1&&(C.depthBuffer&&(gt|=i.DEPTH_BUFFER_BIT),C.stencilBuffer&&(gt|=i.STENCIL_BUFFER_BIT)),At&&i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,Lt.__webglColorRenderbuffer[ee]),pe===!0&&(i.invalidateFramebuffer(i.READ_FRAMEBUFFER,[Ht]),i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[Ht])),At){let pt=n.get(E[ee]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,pt,0)}i.blitFramebuffer(0,0,Y,vt,0,0,Y,vt,gt,i.NEAREST),l&&i.invalidateFramebuffer(i.READ_FRAMEBUFFER,_t)}if(e.bindFramebuffer(i.READ_FRAMEBUFFER,null),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),At)for(let ee=0;ee<E.length;ee++){e.bindFramebuffer(i.FRAMEBUFFER,Lt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ee,i.RENDERBUFFER,Lt.__webglColorRenderbuffer[ee]);let pe=n.get(E[ee]).__webglTexture;e.bindFramebuffer(i.FRAMEBUFFER,Lt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ee,i.TEXTURE_2D,pe,0)}e.bindFramebuffer(i.DRAW_FRAMEBUFFER,Lt.__webglMultisampledFramebuffer)}}function bt(C){return Math.min(s.maxSamples,C.samples)}function ht(C){let E=n.get(C);return o&&C.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&E.__useRenderToTexture!==!1}function Yt(C){let E=a.render.frame;h.get(C)!==E&&(h.set(C,E),C.update())}function It(C,E){let Y=C.colorSpace,vt=C.format,gt=C.type;return C.isCompressedTexture===!0||C.isVideoTexture===!0||C.format===Yc||Y!==Ni&&Y!==ti&&(ke.getTransfer(Y)===Ye?o===!1?t.has("EXT_sRGB")===!0&&vt===fi?(C.format=Yc,C.minFilter=Qn,C.generateMipmaps=!1):E=ha.sRGBToLinear(E):(vt!==fi||gt!==Qi)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",Y)),E}this.allocateTextureUnit=X,this.resetTextureUnits=yt,this.setTexture2D=tt,this.setTexture2DArray=nt,this.setTexture3D=ft,this.setTextureCube=it,this.rebindTextures=ce,this.setupRenderTarget=k,this.updateRenderTargetMipmap=Tt,this.updateMultisampleRenderTarget=rt,this.setupDepthRenderbuffer=Vt,this.setupFrameBufferTexture=Bt,this.useMultisampledRTT=ht}function sx(i,t,e){let n=e.isWebGL2;function s(r,a=ti){let o,c=ke.getTransfer(a);if(r===Qi)return i.UNSIGNED_BYTE;if(r===xf)return i.UNSIGNED_SHORT_4_4_4_4;if(r===vf)return i.UNSIGNED_SHORT_5_5_5_1;if(r===kd)return i.BYTE;if(r===Hd)return i.SHORT;if(r===Dl)return i.UNSIGNED_SHORT;if(r===_f)return i.INT;if(r===$i)return i.UNSIGNED_INT;if(r===Ji)return i.FLOAT;if(r===Xr)return n?i.HALF_FLOAT:(o=t.get("OES_texture_half_float"),o!==null?o.HALF_FLOAT_OES:null);if(r===Gd)return i.ALPHA;if(r===fi)return i.RGBA;if(r===Vd)return i.LUMINANCE;if(r===Wd)return i.LUMINANCE_ALPHA;if(r===bs)return i.DEPTH_COMPONENT;if(r===fr)return i.DEPTH_STENCIL;if(r===Yc)return o=t.get("EXT_sRGB"),o!==null?o.SRGB_ALPHA_EXT:null;if(r===Xd)return i.RED;if(r===yf)return i.RED_INTEGER;if(r===Yd)return i.RG;if(r===Mf)return i.RG_INTEGER;if(r===Sf)return i.RGBA_INTEGER;if(r===cc||r===lc||r===hc||r===uc)if(c===Ye)if(o=t.get("WEBGL_compressed_texture_s3tc_srgb"),o!==null){if(r===cc)return o.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(r===lc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(r===hc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(r===uc)return o.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(o=t.get("WEBGL_compressed_texture_s3tc"),o!==null){if(r===cc)return o.COMPRESSED_RGB_S3TC_DXT1_EXT;if(r===lc)return o.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(r===hc)return o.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(r===uc)return o.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(r===zh||r===kh||r===Hh||r===Gh)if(o=t.get("WEBGL_compressed_texture_pvrtc"),o!==null){if(r===zh)return o.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(r===kh)return o.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(r===Hh)return o.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(r===Gh)return o.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(r===bf)return o=t.get("WEBGL_compressed_texture_etc1"),o!==null?o.COMPRESSED_RGB_ETC1_WEBGL:null;if(r===Vh||r===Wh)if(o=t.get("WEBGL_compressed_texture_etc"),o!==null){if(r===Vh)return c===Ye?o.COMPRESSED_SRGB8_ETC2:o.COMPRESSED_RGB8_ETC2;if(r===Wh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:o.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(r===Xh||r===Yh||r===qh||r===Zh||r===$h||r===Jh||r===Kh||r===jh||r===Qh||r===tu||r===eu||r===nu||r===iu||r===su)if(o=t.get("WEBGL_compressed_texture_astc"),o!==null){if(r===Xh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:o.COMPRESSED_RGBA_ASTC_4x4_KHR;if(r===Yh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:o.COMPRESSED_RGBA_ASTC_5x4_KHR;if(r===qh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:o.COMPRESSED_RGBA_ASTC_5x5_KHR;if(r===Zh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:o.COMPRESSED_RGBA_ASTC_6x5_KHR;if(r===$h)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:o.COMPRESSED_RGBA_ASTC_6x6_KHR;if(r===Jh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:o.COMPRESSED_RGBA_ASTC_8x5_KHR;if(r===Kh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:o.COMPRESSED_RGBA_ASTC_8x6_KHR;if(r===jh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:o.COMPRESSED_RGBA_ASTC_8x8_KHR;if(r===Qh)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:o.COMPRESSED_RGBA_ASTC_10x5_KHR;if(r===tu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:o.COMPRESSED_RGBA_ASTC_10x6_KHR;if(r===eu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:o.COMPRESSED_RGBA_ASTC_10x8_KHR;if(r===nu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:o.COMPRESSED_RGBA_ASTC_10x10_KHR;if(r===iu)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:o.COMPRESSED_RGBA_ASTC_12x10_KHR;if(r===su)return c===Ye?o.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:o.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(r===fc||r===ru||r===ou)if(o=t.get("EXT_texture_compression_bptc"),o!==null){if(r===fc)return c===Ye?o.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:o.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(r===ru)return o.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(r===ou)return o.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(r===qd||r===au||r===cu||r===lu)if(o=t.get("EXT_texture_compression_rgtc"),o!==null){if(r===fc)return o.COMPRESSED_RED_RGTC1_EXT;if(r===au)return o.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(r===cu)return o.COMPRESSED_RED_GREEN_RGTC2_EXT;if(r===lu)return o.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return r===Ss?n?i.UNSIGNED_INT_24_8:(o=t.get("WEBGL_depth_texture"),o!==null?o.UNSIGNED_INT_24_8_WEBGL:null):i[r]!==void 0?i[r]:null}return{convert:s}}var ol=class extends En{constructor(t=[]){super(),this.isArrayCamera=!0,this.cameras=t}},Di=class extends Tn{constructor(){super(),this.isGroup=!0,this.type="Group"}},rx={type:"move"},Hr=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Di,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Di,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new O,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new O),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Di,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new O,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new O),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let s=null,r=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(l&&t.hand){a=!0;for(let S of t.hand.values()){let _=e.getJointPose(S,n),g=this._getHandJoint(l,S);_!==null&&(g.matrix.fromArray(_.transform.matrix),g.matrix.decompose(g.position,g.rotation,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=_.radius),g.visible=_!==null}let h=l.joints["index-finger-tip"],f=l.joints["thumb-tip"],d=h.position.distanceTo(f.position),m=.02,x=.005;l.inputState.pinching&&d>m+x?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!l.inputState.pinching&&d<=m-x&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else c!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.rotation,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1));o!==null&&(s=e.getPose(t.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(rx)))}return o!==null&&(o.visible=s!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new Di;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},al=class extends ns{constructor(t,e){super();let n=this,s=null,r=1,a=null,o="local-floor",c=1,l=null,h=null,f=null,d=null,m=null,x=null,S=e.getContextAttributes(),_=null,g=null,A=[],M=[],N=new Mt,W=null,F=new En;F.layers.enable(1),F.viewport=new Ke;let z=new En;z.layers.enable(2),z.viewport=new Ke;let K=[F,z],w=new ol;w.layers.enable(1),w.layers.enable(2);let U=null,$=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(st){let ut=A[st];return ut===void 0&&(ut=new Hr,A[st]=ut),ut.getTargetRaySpace()},this.getControllerGrip=function(st){let ut=A[st];return ut===void 0&&(ut=new Hr,A[st]=ut),ut.getGripSpace()},this.getHand=function(st){let ut=A[st];return ut===void 0&&(ut=new Hr,A[st]=ut),ut.getHandSpace()};function ot(st){let ut=M.indexOf(st.inputSource);if(ut===-1)return;let Nt=A[ut];Nt!==void 0&&(Nt.update(st.inputSource,st.frame,l||a),Nt.dispatchEvent({type:st.type,data:st.inputSource}))}function yt(){s.removeEventListener("select",ot),s.removeEventListener("selectstart",ot),s.removeEventListener("selectend",ot),s.removeEventListener("squeeze",ot),s.removeEventListener("squeezestart",ot),s.removeEventListener("squeezeend",ot),s.removeEventListener("end",yt),s.removeEventListener("inputsourceschange",X);for(let st=0;st<A.length;st++){let ut=M[st];ut!==null&&(M[st]=null,A[st].disconnect(ut))}U=null,$=null,t.setRenderTarget(_),m=null,d=null,f=null,s=null,g=null,Dt.stop(),n.isPresenting=!1,t.setPixelRatio(W),t.setSize(N.width,N.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(st){r=st,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(st){o=st,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(st){l=st},this.getBaseLayer=function(){return d!==null?d:m},this.getBinding=function(){return f},this.getFrame=function(){return x},this.getSession=function(){return s},this.setSession=async function(st){if(s=st,s!==null){if(_=t.getRenderTarget(),s.addEventListener("select",ot),s.addEventListener("selectstart",ot),s.addEventListener("selectend",ot),s.addEventListener("squeeze",ot),s.addEventListener("squeezestart",ot),s.addEventListener("squeezeend",ot),s.addEventListener("end",yt),s.addEventListener("inputsourceschange",X),S.xrCompatible!==!0&&await e.makeXRCompatible(),W=t.getPixelRatio(),t.getSize(N),s.renderState.layers===void 0||t.capabilities.isWebGL2===!1){let ut={antialias:s.renderState.layers===void 0?S.antialias:!0,alpha:!0,depth:S.depth,stencil:S.stencil,framebufferScaleFactor:r};m=new XRWebGLLayer(s,e,ut),s.updateRenderState({baseLayer:m}),t.setPixelRatio(1),t.setSize(m.framebufferWidth,m.framebufferHeight,!1),g=new Fi(m.framebufferWidth,m.framebufferHeight,{format:fi,type:Qi,colorSpace:t.outputColorSpace,stencilBuffer:S.stencil})}else{let ut=null,Nt=null,Ot=null;S.depth&&(Ot=S.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,ut=S.stencil?fr:bs,Nt=S.stencil?Ss:$i);let Bt={colorFormat:e.RGBA8,depthFormat:Ot,scaleFactor:r};f=new XRWebGLBinding(s,e),d=f.createProjectionLayer(Bt),s.updateRenderState({layers:[d]}),t.setPixelRatio(1),t.setSize(d.textureWidth,d.textureHeight,!1),g=new Fi(d.textureWidth,d.textureHeight,{format:fi,type:Qi,depthTexture:new xa(d.textureWidth,d.textureHeight,Nt,void 0,void 0,void 0,void 0,void 0,void 0,ut),stencilBuffer:S.stencil,colorSpace:t.outputColorSpace,samples:S.antialias?4:0});let se=t.properties.get(g);se.__ignoreDepthValues=d.ignoreDepthValues}g.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await s.requestReferenceSpace(o),Dt.setContext(s),Dt.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode};function X(st){for(let ut=0;ut<st.removed.length;ut++){let Nt=st.removed[ut],Ot=M.indexOf(Nt);Ot>=0&&(M[Ot]=null,A[Ot].disconnect(Nt))}for(let ut=0;ut<st.added.length;ut++){let Nt=st.added[ut],Ot=M.indexOf(Nt);if(Ot===-1){for(let se=0;se<A.length;se++)if(se>=M.length){M.push(Nt),Ot=se;break}else if(M[se]===null){M[se]=Nt,Ot=se;break}if(Ot===-1)break}let Bt=A[Ot];Bt&&Bt.connect(Nt)}}let j=new O,tt=new O;function nt(st,ut,Nt){j.setFromMatrixPosition(ut.matrixWorld),tt.setFromMatrixPosition(Nt.matrixWorld);let Ot=j.distanceTo(tt),Bt=ut.projectionMatrix.elements,se=Nt.projectionMatrix.elements,Jt=Bt[14]/(Bt[10]-1),Vt=Bt[14]/(Bt[10]+1),ce=(Bt[9]+1)/Bt[5],k=(Bt[9]-1)/Bt[5],Tt=(Bt[8]-1)/Bt[0],rt=(se[8]+1)/se[0],bt=Jt*Tt,ht=Jt*rt,Yt=Ot/(-Tt+rt),It=Yt*-Tt;ut.matrixWorld.decompose(st.position,st.quaternion,st.scale),st.translateX(It),st.translateZ(Yt),st.matrixWorld.compose(st.position,st.quaternion,st.scale),st.matrixWorldInverse.copy(st.matrixWorld).invert();let C=Jt+Yt,E=Vt+Yt,Y=bt-It,vt=ht+(Ot-It),gt=ce*Vt/E*C,_t=k*Vt/E*C;st.projectionMatrix.makePerspective(Y,vt,gt,_t,C,E),st.projectionMatrixInverse.copy(st.projectionMatrix).invert()}function ft(st,ut){ut===null?st.matrixWorld.copy(st.matrix):st.matrixWorld.multiplyMatrices(ut.matrixWorld,st.matrix),st.matrixWorldInverse.copy(st.matrixWorld).invert()}this.updateCamera=function(st){if(s===null)return;w.near=z.near=F.near=st.near,w.far=z.far=F.far=st.far,(U!==w.near||$!==w.far)&&(s.updateRenderState({depthNear:w.near,depthFar:w.far}),U=w.near,$=w.far);let ut=st.parent,Nt=w.cameras;ft(w,ut);for(let Ot=0;Ot<Nt.length;Ot++)ft(Nt[Ot],ut);Nt.length===2?nt(w,F,z):w.projectionMatrix.copy(F.projectionMatrix),it(st,w,ut)};function it(st,ut,Nt){Nt===null?st.matrix.copy(ut.matrixWorld):(st.matrix.copy(Nt.matrixWorld),st.matrix.invert(),st.matrix.multiply(ut.matrixWorld)),st.matrix.decompose(st.position,st.quaternion,st.scale),st.updateMatrixWorld(!0),st.projectionMatrix.copy(ut.projectionMatrix),st.projectionMatrixInverse.copy(ut.projectionMatrixInverse),st.isPerspectiveCamera&&(st.fov=Yr*2*Math.atan(1/st.projectionMatrix.elements[5]),st.zoom=1)}this.getCamera=function(){return w},this.getFoveation=function(){if(!(d===null&&m===null))return c},this.setFoveation=function(st){c=st,d!==null&&(d.fixedFoveation=st),m!==null&&m.fixedFoveation!==void 0&&(m.fixedFoveation=st)};let ct=null;function lt(st,ut){if(h=ut.getViewerPose(l||a),x=ut,h!==null){let Nt=h.views;m!==null&&(t.setRenderTargetFramebuffer(g,m.framebuffer),t.setRenderTarget(g));let Ot=!1;Nt.length!==w.cameras.length&&(w.cameras.length=0,Ot=!0);for(let Bt=0;Bt<Nt.length;Bt++){let se=Nt[Bt],Jt=null;if(m!==null)Jt=m.getViewport(se);else{let ce=f.getViewSubImage(d,se);Jt=ce.viewport,Bt===0&&(t.setRenderTargetTextures(g,ce.colorTexture,d.ignoreDepthValues?void 0:ce.depthStencilTexture),t.setRenderTarget(g))}let Vt=K[Bt];Vt===void 0&&(Vt=new En,Vt.layers.enable(Bt),Vt.viewport=new Ke,K[Bt]=Vt),Vt.matrix.fromArray(se.transform.matrix),Vt.matrix.decompose(Vt.position,Vt.quaternion,Vt.scale),Vt.projectionMatrix.fromArray(se.projectionMatrix),Vt.projectionMatrixInverse.copy(Vt.projectionMatrix).invert(),Vt.viewport.set(Jt.x,Jt.y,Jt.width,Jt.height),Bt===0&&(w.matrix.copy(Vt.matrix),w.matrix.decompose(w.position,w.quaternion,w.scale)),Ot===!0&&w.cameras.push(Vt)}}for(let Nt=0;Nt<A.length;Nt++){let Ot=M[Nt],Bt=A[Nt];Ot!==null&&Bt!==void 0&&Bt.update(Ot,ut,l||a)}ct&&ct(st,ut),ut.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ut}),x=null}let Dt=new Pf;Dt.setAnimationLoop(lt),this.setAnimationLoop=function(st){ct=st},this.dispose=function(){}}};function ox(i,t){function e(_,g){_.matrixAutoUpdate===!0&&_.updateMatrix(),g.value.copy(_.matrix)}function n(_,g){g.color.getRGB(_.fogColor.value,Cf(i)),g.isFog?(_.fogNear.value=g.near,_.fogFar.value=g.far):g.isFogExp2&&(_.fogDensity.value=g.density)}function s(_,g,A,M,N){g.isMeshBasicMaterial||g.isMeshLambertMaterial?r(_,g):g.isMeshToonMaterial?(r(_,g),f(_,g)):g.isMeshPhongMaterial?(r(_,g),h(_,g)):g.isMeshStandardMaterial?(r(_,g),d(_,g),g.isMeshPhysicalMaterial&&m(_,g,N)):g.isMeshMatcapMaterial?(r(_,g),x(_,g)):g.isMeshDepthMaterial?r(_,g):g.isMeshDistanceMaterial?(r(_,g),S(_,g)):g.isMeshNormalMaterial?r(_,g):g.isLineBasicMaterial?(a(_,g),g.isLineDashedMaterial&&o(_,g)):g.isPointsMaterial?c(_,g,A,M):g.isSpriteMaterial?l(_,g):g.isShadowMaterial?(_.color.value.copy(g.color),_.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(_,g){_.opacity.value=g.opacity,g.color&&_.diffuse.value.copy(g.color),g.emissive&&_.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(_.map.value=g.map,e(g.map,_.mapTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.bumpMap&&(_.bumpMap.value=g.bumpMap,e(g.bumpMap,_.bumpMapTransform),_.bumpScale.value=g.bumpScale,g.side===wn&&(_.bumpScale.value*=-1)),g.normalMap&&(_.normalMap.value=g.normalMap,e(g.normalMap,_.normalMapTransform),_.normalScale.value.copy(g.normalScale),g.side===wn&&_.normalScale.value.negate()),g.displacementMap&&(_.displacementMap.value=g.displacementMap,e(g.displacementMap,_.displacementMapTransform),_.displacementScale.value=g.displacementScale,_.displacementBias.value=g.displacementBias),g.emissiveMap&&(_.emissiveMap.value=g.emissiveMap,e(g.emissiveMap,_.emissiveMapTransform)),g.specularMap&&(_.specularMap.value=g.specularMap,e(g.specularMap,_.specularMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest);let A=t.get(g).envMap;if(A&&(_.envMap.value=A,_.flipEnvMap.value=A.isCubeTexture&&A.isRenderTargetTexture===!1?-1:1,_.reflectivity.value=g.reflectivity,_.ior.value=g.ior,_.refractionRatio.value=g.refractionRatio),g.lightMap){_.lightMap.value=g.lightMap;let M=i._useLegacyLights===!0?Math.PI:1;_.lightMapIntensity.value=g.lightMapIntensity*M,e(g.lightMap,_.lightMapTransform)}g.aoMap&&(_.aoMap.value=g.aoMap,_.aoMapIntensity.value=g.aoMapIntensity,e(g.aoMap,_.aoMapTransform))}function a(_,g){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,g.map&&(_.map.value=g.map,e(g.map,_.mapTransform))}function o(_,g){_.dashSize.value=g.dashSize,_.totalSize.value=g.dashSize+g.gapSize,_.scale.value=g.scale}function c(_,g,A,M){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,_.size.value=g.size*A,_.scale.value=M*.5,g.map&&(_.map.value=g.map,e(g.map,_.uvTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest)}function l(_,g){_.diffuse.value.copy(g.color),_.opacity.value=g.opacity,_.rotation.value=g.rotation,g.map&&(_.map.value=g.map,e(g.map,_.mapTransform)),g.alphaMap&&(_.alphaMap.value=g.alphaMap,e(g.alphaMap,_.alphaMapTransform)),g.alphaTest>0&&(_.alphaTest.value=g.alphaTest)}function h(_,g){_.specular.value.copy(g.specular),_.shininess.value=Math.max(g.shininess,1e-4)}function f(_,g){g.gradientMap&&(_.gradientMap.value=g.gradientMap)}function d(_,g){_.metalness.value=g.metalness,g.metalnessMap&&(_.metalnessMap.value=g.metalnessMap,e(g.metalnessMap,_.metalnessMapTransform)),_.roughness.value=g.roughness,g.roughnessMap&&(_.roughnessMap.value=g.roughnessMap,e(g.roughnessMap,_.roughnessMapTransform)),t.get(g).envMap&&(_.envMapIntensity.value=g.envMapIntensity)}function m(_,g,A){_.ior.value=g.ior,g.sheen>0&&(_.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),_.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(_.sheenColorMap.value=g.sheenColorMap,e(g.sheenColorMap,_.sheenColorMapTransform)),g.sheenRoughnessMap&&(_.sheenRoughnessMap.value=g.sheenRoughnessMap,e(g.sheenRoughnessMap,_.sheenRoughnessMapTransform))),g.clearcoat>0&&(_.clearcoat.value=g.clearcoat,_.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(_.clearcoatMap.value=g.clearcoatMap,e(g.clearcoatMap,_.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(_.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,e(g.clearcoatRoughnessMap,_.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(_.clearcoatNormalMap.value=g.clearcoatNormalMap,e(g.clearcoatNormalMap,_.clearcoatNormalMapTransform),_.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===wn&&_.clearcoatNormalScale.value.negate())),g.iridescence>0&&(_.iridescence.value=g.iridescence,_.iridescenceIOR.value=g.iridescenceIOR,_.iridescenceThicknessMinimum.value=g.iridescenceThicknessRange[0],_.iridescenceThicknessMaximum.value=g.iridescenceThicknessRange[1],g.iridescenceMap&&(_.iridescenceMap.value=g.iridescenceMap,e(g.iridescenceMap,_.iridescenceMapTransform)),g.iridescenceThicknessMap&&(_.iridescenceThicknessMap.value=g.iridescenceThicknessMap,e(g.iridescenceThicknessMap,_.iridescenceThicknessMapTransform))),g.transmission>0&&(_.transmission.value=g.transmission,_.transmissionSamplerMap.value=A.texture,_.transmissionSamplerSize.value.set(A.width,A.height),g.transmissionMap&&(_.transmissionMap.value=g.transmissionMap,e(g.transmissionMap,_.transmissionMapTransform)),_.thickness.value=g.thickness,g.thicknessMap&&(_.thicknessMap.value=g.thicknessMap,e(g.thicknessMap,_.thicknessMapTransform)),_.attenuationDistance.value=g.attenuationDistance,_.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(_.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(_.anisotropyMap.value=g.anisotropyMap,e(g.anisotropyMap,_.anisotropyMapTransform))),_.specularIntensity.value=g.specularIntensity,_.specularColor.value.copy(g.specularColor),g.specularColorMap&&(_.specularColorMap.value=g.specularColorMap,e(g.specularColorMap,_.specularColorMapTransform)),g.specularIntensityMap&&(_.specularIntensityMap.value=g.specularIntensityMap,e(g.specularIntensityMap,_.specularIntensityMapTransform))}function x(_,g){g.matcap&&(_.matcap.value=g.matcap)}function S(_,g){let A=t.get(g).light;_.referencePosition.value.setFromMatrixPosition(A.matrixWorld),_.nearDistance.value=A.shadow.camera.near,_.farDistance.value=A.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function ax(i,t,e,n){let s={},r={},a=[],o=e.isWebGL2?i.getParameter(i.MAX_UNIFORM_BUFFER_BINDINGS):0;function c(A,M){let N=M.program;n.uniformBlockBinding(A,N)}function l(A,M){let N=s[A.id];N===void 0&&(x(A),N=h(A),s[A.id]=N,A.addEventListener("dispose",_));let W=M.program;n.updateUBOMapping(A,W);let F=t.render.frame;r[A.id]!==F&&(d(A),r[A.id]=F)}function h(A){let M=f();A.__bindingPointIndex=M;let N=i.createBuffer(),W=A.__size,F=A.usage;return i.bindBuffer(i.UNIFORM_BUFFER,N),i.bufferData(i.UNIFORM_BUFFER,W,F),i.bindBuffer(i.UNIFORM_BUFFER,null),i.bindBufferBase(i.UNIFORM_BUFFER,M,N),N}function f(){for(let A=0;A<o;A++)if(a.indexOf(A)===-1)return a.push(A),A;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function d(A){let M=s[A.id],N=A.uniforms,W=A.__cache;i.bindBuffer(i.UNIFORM_BUFFER,M);for(let F=0,z=N.length;F<z;F++){let K=Array.isArray(N[F])?N[F]:[N[F]];for(let w=0,U=K.length;w<U;w++){let $=K[w];if(m($,F,w,W)===!0){let ot=$.__offset,yt=Array.isArray($.value)?$.value:[$.value],X=0;for(let j=0;j<yt.length;j++){let tt=yt[j],nt=S(tt);typeof tt=="number"||typeof tt=="boolean"?($.__data[0]=tt,i.bufferSubData(i.UNIFORM_BUFFER,ot+X,$.__data)):tt.isMatrix3?($.__data[0]=tt.elements[0],$.__data[1]=tt.elements[1],$.__data[2]=tt.elements[2],$.__data[3]=0,$.__data[4]=tt.elements[3],$.__data[5]=tt.elements[4],$.__data[6]=tt.elements[5],$.__data[7]=0,$.__data[8]=tt.elements[6],$.__data[9]=tt.elements[7],$.__data[10]=tt.elements[8],$.__data[11]=0):(tt.toArray($.__data,X),X+=nt.storage/Float32Array.BYTES_PER_ELEMENT)}i.bufferSubData(i.UNIFORM_BUFFER,ot,$.__data)}}}i.bindBuffer(i.UNIFORM_BUFFER,null)}function m(A,M,N,W){let F=A.value,z=M+"_"+N;if(W[z]===void 0)return typeof F=="number"||typeof F=="boolean"?W[z]=F:W[z]=F.clone(),!0;{let K=W[z];if(typeof F=="number"||typeof F=="boolean"){if(K!==F)return W[z]=F,!0}else if(K.equals(F)===!1)return K.copy(F),!0}return!1}function x(A){let M=A.uniforms,N=0,W=16;for(let z=0,K=M.length;z<K;z++){let w=Array.isArray(M[z])?M[z]:[M[z]];for(let U=0,$=w.length;U<$;U++){let ot=w[U],yt=Array.isArray(ot.value)?ot.value:[ot.value];for(let X=0,j=yt.length;X<j;X++){let tt=yt[X],nt=S(tt),ft=N%W;ft!==0&&W-ft<nt.boundary&&(N+=W-ft),ot.__data=new Float32Array(nt.storage/Float32Array.BYTES_PER_ELEMENT),ot.__offset=N,N+=nt.storage}}}let F=N%W;return F>0&&(N+=W-F),A.__size=N,A.__cache={},this}function S(A){let M={boundary:0,storage:0};return typeof A=="number"||typeof A=="boolean"?(M.boundary=4,M.storage=4):A.isVector2?(M.boundary=8,M.storage=8):A.isVector3||A.isColor?(M.boundary=16,M.storage=12):A.isVector4?(M.boundary=16,M.storage=16):A.isMatrix3?(M.boundary=48,M.storage=48):A.isMatrix4?(M.boundary=64,M.storage=64):A.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",A),M}function _(A){let M=A.target;M.removeEventListener("dispose",_);let N=a.indexOf(M.__bindingPointIndex);a.splice(N,1),i.deleteBuffer(s[M.id]),delete s[M.id],delete r[M.id]}function g(){for(let A in s)i.deleteBuffer(s[A]);a=[],s={},r={}}return{bind:c,update:l,dispose:g}}var Kr=class{constructor(t={}){let{canvas:e=_p(),context:n=null,depth:s=!0,stencil:r=!0,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:f=!1}=t;this.isWebGLRenderer=!0;let d;n!==null?d=n.getContextAttributes().alpha:d=a;let m=new Uint32Array(4),x=new Int32Array(4),S=null,_=null,g=[],A=[];this.domElement=e,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this._outputColorSpace=nn,this._useLegacyLights=!1,this.toneMapping=ji,this.toneMappingExposure=1;let M=this,N=!1,W=0,F=0,z=null,K=-1,w=null,U=new Ke,$=new Ke,ot=null,yt=new fe(0),X=0,j=e.width,tt=e.height,nt=1,ft=null,it=null,ct=new Ke(0,0,j,tt),lt=new Ke(0,0,j,tt),Dt=!1,st=new Jr,ut=!1,Nt=!1,Ot=null,Bt=new Ne,se=new Mt,Jt=new O,Vt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0};function ce(){return z===null?nt:1}let k=n;function Tt(P,Z){for(let Q=0;Q<P.length;Q++){let et=P[Q],q=e.getContext(et,Z);if(q!==null)return q}return null}try{let P={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:h,failIfMajorPerformanceCaveat:f};if("setAttribute"in e&&e.setAttribute("data-engine","three.js r160"),e.addEventListener("webglcontextlost",wt,!1),e.addEventListener("webglcontextrestored",V,!1),e.addEventListener("webglcontextcreationerror",Rt,!1),k===null){let Z=["webgl2","webgl","experimental-webgl"];if(M.isWebGL1Renderer===!0&&Z.shift(),k=Tt(Z,P),k===null)throw Tt(Z)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}typeof WebGLRenderingContext<"u"&&k instanceof WebGLRenderingContext&&console.warn("THREE.WebGLRenderer: WebGL 1 support was deprecated in r153 and will be removed in r163."),k.getShaderPrecisionFormat===void 0&&(k.getShaderPrecisionFormat=function(){return{rangeMin:1,rangeMax:1,precision:1}})}catch(P){throw console.error("THREE.WebGLRenderer: "+P.message),P}let rt,bt,ht,Yt,It,C,E,Y,vt,gt,_t,Ht,Lt,At,ee,pe,pt,Pe,Ee,qt,Kt,zt,ae,Ue;function qe(){rt=new Tg(k),bt=new yg(k,rt,t),rt.init(bt),zt=new sx(k,rt,bt),ht=new nx(k,rt,bt),Yt=new Cg(k),It=new W_,C=new ix(k,rt,ht,It,bt,zt,Yt),E=new Sg(M),Y=new wg(M),vt=new Op(k,bt),ae=new xg(k,rt,vt,bt),gt=new Ag(k,vt,Yt,ae),_t=new Ug(k,gt,vt,Yt),Ee=new Lg(k,bt,C),pe=new Mg(It),Ht=new V_(M,E,Y,rt,bt,ae,pe),Lt=new ox(M,It),At=new Y_,ee=new j_(rt,bt),Pe=new _g(M,E,Y,ht,_t,d,c),pt=new ex(M,_t,bt),Ue=new ax(k,Yt,bt,ht),qt=new vg(k,rt,Yt,bt),Kt=new Rg(k,rt,Yt,bt),Yt.programs=Ht.programs,M.capabilities=bt,M.extensions=rt,M.properties=It,M.renderLists=At,M.shadowMap=pt,M.state=ht,M.info=Yt}qe();let Qt=new al(M,k);this.xr=Qt,this.getContext=function(){return k},this.getContextAttributes=function(){return k.getContextAttributes()},this.forceContextLoss=function(){let P=rt.get("WEBGL_lose_context");P&&P.loseContext()},this.forceContextRestore=function(){let P=rt.get("WEBGL_lose_context");P&&P.restoreContext()},this.getPixelRatio=function(){return nt},this.setPixelRatio=function(P){P!==void 0&&(nt=P,this.setSize(j,tt,!1))},this.getSize=function(P){return P.set(j,tt)},this.setSize=function(P,Z,Q=!0){if(Qt.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}j=P,tt=Z,e.width=Math.floor(P*nt),e.height=Math.floor(Z*nt),Q===!0&&(e.style.width=P+"px",e.style.height=Z+"px"),this.setViewport(0,0,P,Z)},this.getDrawingBufferSize=function(P){return P.set(j*nt,tt*nt).floor()},this.setDrawingBufferSize=function(P,Z,Q){j=P,tt=Z,nt=Q,e.width=Math.floor(P*Q),e.height=Math.floor(Z*Q),this.setViewport(0,0,P,Z)},this.getCurrentViewport=function(P){return P.copy(U)},this.getViewport=function(P){return P.copy(ct)},this.setViewport=function(P,Z,Q,et){P.isVector4?ct.set(P.x,P.y,P.z,P.w):ct.set(P,Z,Q,et),ht.viewport(U.copy(ct).multiplyScalar(nt).floor())},this.getScissor=function(P){return P.copy(lt)},this.setScissor=function(P,Z,Q,et){P.isVector4?lt.set(P.x,P.y,P.z,P.w):lt.set(P,Z,Q,et),ht.scissor($.copy(lt).multiplyScalar(nt).floor())},this.getScissorTest=function(){return Dt},this.setScissorTest=function(P){ht.setScissorTest(Dt=P)},this.setOpaqueSort=function(P){ft=P},this.setTransparentSort=function(P){it=P},this.getClearColor=function(P){return P.copy(Pe.getClearColor())},this.setClearColor=function(){Pe.setClearColor.apply(Pe,arguments)},this.getClearAlpha=function(){return Pe.getClearAlpha()},this.setClearAlpha=function(){Pe.setClearAlpha.apply(Pe,arguments)},this.clear=function(P=!0,Z=!0,Q=!0){let et=0;if(P){let q=!1;if(z!==null){let R=z.texture.format;q=R===Sf||R===Mf||R===yf}if(q){let R=z.texture.type,Wt=R===Qi||R===$i||R===Dl||R===Ss||R===xf||R===vf,te=Pe.getClearColor(),ie=Pe.getClearAlpha(),me=te.r,ue=te.g,ge=te.b;Wt?(m[0]=me,m[1]=ue,m[2]=ge,m[3]=ie,k.clearBufferuiv(k.COLOR,0,m)):(x[0]=me,x[1]=ue,x[2]=ge,x[3]=ie,k.clearBufferiv(k.COLOR,0,x))}else et|=k.COLOR_BUFFER_BIT}Z&&(et|=k.DEPTH_BUFFER_BIT),Q&&(et|=k.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),k.clear(et)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){e.removeEventListener("webglcontextlost",wt,!1),e.removeEventListener("webglcontextrestored",V,!1),e.removeEventListener("webglcontextcreationerror",Rt,!1),At.dispose(),ee.dispose(),It.dispose(),E.dispose(),Y.dispose(),_t.dispose(),ae.dispose(),Ue.dispose(),Ht.dispose(),Qt.dispose(),Qt.removeEventListener("sessionstart",_n),Qt.removeEventListener("sessionend",Ie),Ot&&(Ot.dispose(),Ot=null),fn.stop()};function wt(P){P.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),N=!0}function V(){console.log("THREE.WebGLRenderer: Context Restored."),N=!1;let P=Yt.autoReset,Z=pt.enabled,Q=pt.autoUpdate,et=pt.needsUpdate,q=pt.type;qe(),Yt.autoReset=P,pt.enabled=Z,pt.autoUpdate=Q,pt.needsUpdate=et,pt.type=q}function Rt(P){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",P.statusMessage)}function Ut(P){let Z=P.target;Z.removeEventListener("dispose",Ut),re(Z)}function re(P){jt(P),It.remove(P)}function jt(P){let Z=It.get(P).programs;Z!==void 0&&(Z.forEach(function(Q){Ht.releaseProgram(Q)}),P.isShaderMaterial&&Ht.releaseShaderCache(P))}this.renderBufferDirect=function(P,Z,Q,et,q,R){Z===null&&(Z=Vt);let Wt=q.isMesh&&q.matrixWorld.determinant()<0,te=He(P,Z,Q,et,q);ht.setMaterial(et,Wt);let ie=Q.index,me=1;if(et.wireframe===!0){if(ie=gt.getWireframeAttribute(Q),ie===void 0)return;me=2}let ue=Q.drawRange,ge=Q.attributes.position,Oe=ue.start*me,St=(ue.start+ue.count)*me;R!==null&&(Oe=Math.max(Oe,R.start*me),St=Math.min(St,(R.start+R.count)*me)),ie!==null?(Oe=Math.max(Oe,0),St=Math.min(St,ie.count)):ge!=null&&(Oe=Math.max(Oe,0),St=Math.min(St,ge.count));let Ft=St-Oe;if(Ft<0||Ft===1/0)return;ae.setup(q,et,te,Q,ie);let Zt,Ce=qt;if(ie!==null&&(Zt=vt.get(ie),Ce=Kt,Ce.setIndex(Zt)),q.isMesh)et.wireframe===!0?(ht.setLineWidth(et.wireframeLinewidth*ce()),Ce.setMode(k.LINES)):Ce.setMode(k.TRIANGLES);else if(q.isLine){let Me=et.linewidth;Me===void 0&&(Me=1),ht.setLineWidth(Me*ce()),q.isLineSegments?Ce.setMode(k.LINES):q.isLineLoop?Ce.setMode(k.LINE_LOOP):Ce.setMode(k.LINE_STRIP)}else q.isPoints?Ce.setMode(k.POINTS):q.isSprite&&Ce.setMode(k.TRIANGLES);if(q.isBatchedMesh)Ce.renderMultiDraw(q._multiDrawStarts,q._multiDrawCounts,q._multiDrawCount);else if(q.isInstancedMesh)Ce.renderInstances(Oe,Ft,q.count);else if(Q.isInstancedBufferGeometry){let Me=Q._maxInstanceCount!==void 0?Q._maxInstanceCount:1/0,Xn=Math.min(Q.instanceCount,Me);Ce.renderInstances(Oe,Ft,Xn)}else Ce.render(Oe,Ft)};function Fe(P,Z,Q){P.transparent===!0&&P.side===ln&&P.forceSinglePass===!1?(P.side=wn,P.needsUpdate=!0,Ns(P,Z,Q),P.side=es,P.needsUpdate=!0,Ns(P,Z,Q),P.side=ln):Ns(P,Z,Q)}this.compile=function(P,Z,Q=null){Q===null&&(Q=P),_=ee.get(Q),_.init(),A.push(_),Q.traverseVisible(function(q){q.isLight&&q.layers.test(Z.layers)&&(_.pushLight(q),q.castShadow&&_.pushShadow(q))}),P!==Q&&P.traverseVisible(function(q){q.isLight&&q.layers.test(Z.layers)&&(_.pushLight(q),q.castShadow&&_.pushShadow(q))}),_.setupLights(M._useLegacyLights);let et=new Set;return P.traverse(function(q){let R=q.material;if(R)if(Array.isArray(R))for(let Wt=0;Wt<R.length;Wt++){let te=R[Wt];Fe(te,Q,q),et.add(te)}else Fe(R,Q,q),et.add(R)}),A.pop(),_=null,et},this.compileAsync=function(P,Z,Q=null){let et=this.compile(P,Z,Q);return new Promise(q=>{function R(){if(et.forEach(function(Wt){It.get(Wt).currentProgram.isReady()&&et.delete(Wt)}),et.size===0){q(P);return}setTimeout(R,10)}rt.get("KHR_parallel_shader_compile")!==null?R():setTimeout(R,10)})};let Be=null;function sn(P){Be&&Be(P)}function _n(){fn.stop()}function Ie(){fn.start()}let fn=new Pf;fn.setAnimationLoop(sn),typeof self<"u"&&fn.setContext(self),this.setAnimationLoop=function(P){Be=P,Qt.setAnimationLoop(P),P===null?fn.stop():fn.start()},Qt.addEventListener("sessionstart",_n),Qt.addEventListener("sessionend",Ie),this.render=function(P,Z){if(Z!==void 0&&Z.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(N===!0)return;P.matrixWorldAutoUpdate===!0&&P.updateMatrixWorld(),Z.parent===null&&Z.matrixWorldAutoUpdate===!0&&Z.updateMatrixWorld(),Qt.enabled===!0&&Qt.isPresenting===!0&&(Qt.cameraAutoUpdate===!0&&Qt.updateCamera(Z),Z=Qt.getCamera()),P.isScene===!0&&P.onBeforeRender(M,P,Z,z),_=ee.get(P,A.length),_.init(),A.push(_),Bt.multiplyMatrices(Z.projectionMatrix,Z.matrixWorldInverse),st.setFromProjectionMatrix(Bt),Nt=this.localClippingEnabled,ut=pe.init(this.clippingPlanes,Nt),S=At.get(P,g.length),S.init(),g.push(S),Vn(P,Z,0,M.sortObjects),S.finish(),M.sortObjects===!0&&S.sort(ft,it),this.info.render.frame++,ut===!0&&pe.beginShadows();let Q=_.state.shadowsArray;if(pt.render(Q,P,Z),ut===!0&&pe.endShadows(),this.info.autoReset===!0&&this.info.reset(),Pe.render(S,P),_.setupLights(M._useLegacyLights),Z.isArrayCamera){let et=Z.cameras;for(let q=0,R=et.length;q<R;q++){let Wt=et[q];cs(S,P,Wt,Wt.viewport)}}else cs(S,P,Z);z!==null&&(C.updateMultisampleRenderTarget(z),C.updateRenderTargetMipmap(z)),P.isScene===!0&&P.onAfterRender(M,P,Z),ae.resetDefaultState(),K=-1,w=null,A.pop(),A.length>0?_=A[A.length-1]:_=null,g.pop(),g.length>0?S=g[g.length-1]:S=null};function Vn(P,Z,Q,et){if(P.visible===!1)return;if(P.layers.test(Z.layers)){if(P.isGroup)Q=P.renderOrder;else if(P.isLOD)P.autoUpdate===!0&&P.update(Z);else if(P.isLight)_.pushLight(P),P.castShadow&&_.pushShadow(P);else if(P.isSprite){if(!P.frustumCulled||st.intersectsSprite(P)){et&&Jt.setFromMatrixPosition(P.matrixWorld).applyMatrix4(Bt);let Wt=_t.update(P),te=P.material;te.visible&&S.push(P,Wt,te,Q,Jt.z,null)}}else if((P.isMesh||P.isLine||P.isPoints)&&(!P.frustumCulled||st.intersectsObject(P))){let Wt=_t.update(P),te=P.material;if(et&&(P.boundingSphere!==void 0?(P.boundingSphere===null&&P.computeBoundingSphere(),Jt.copy(P.boundingSphere.center)):(Wt.boundingSphere===null&&Wt.computeBoundingSphere(),Jt.copy(Wt.boundingSphere.center)),Jt.applyMatrix4(P.matrixWorld).applyMatrix4(Bt)),Array.isArray(te)){let ie=Wt.groups;for(let me=0,ue=ie.length;me<ue;me++){let ge=ie[me],Oe=te[ge.materialIndex];Oe&&Oe.visible&&S.push(P,Wt,Oe,Q,Jt.z,ge)}}else te.visible&&S.push(P,Wt,te,Q,Jt.z,null)}}let R=P.children;for(let Wt=0,te=R.length;Wt<te;Wt++)Vn(R[Wt],Z,Q,et)}function cs(P,Z,Q,et){let q=P.opaque,R=P.transmissive,Wt=P.transparent;_.setupLightsView(Q),ut===!0&&pe.setGlobalState(M.clippingPlanes,Q),R.length>0&&za(q,R,Z,Q),et&&ht.viewport(U.copy(et)),q.length>0&&Si(q,Z,Q),R.length>0&&Si(R,Z,Q),Wt.length>0&&Si(Wt,Z,Q),ht.buffers.depth.setTest(!0),ht.buffers.depth.setMask(!0),ht.buffers.color.setMask(!0),ht.setPolygonOffset(!1)}function za(P,Z,Q,et){if((Q.isScene===!0?Q.overrideMaterial:null)!==null)return;let R=bt.isWebGL2;Ot===null&&(Ot=new Fi(1,1,{generateMipmaps:!0,type:rt.has("EXT_color_buffer_half_float")?Xr:Qi,minFilter:Wr,samples:R?4:0})),M.getDrawingBufferSize(se),R?Ot.setSize(se.x,se.y):Ot.setSize(la(se.x),la(se.y));let Wt=M.getRenderTarget();M.setRenderTarget(Ot),M.getClearColor(yt),X=M.getClearAlpha(),X<1&&M.setClearColor(16777215,.5),M.clear();let te=M.toneMapping;M.toneMapping=ji,Si(P,Q,et),C.updateMultisampleRenderTarget(Ot),C.updateRenderTargetMipmap(Ot);let ie=!1;for(let me=0,ue=Z.length;me<ue;me++){let ge=Z[me],Oe=ge.object,St=ge.geometry,Ft=ge.material,Zt=ge.group;if(Ft.side===ln&&Oe.layers.test(et.layers)){let Ce=Ft.side;Ft.side=wn,Ft.needsUpdate=!0,ls(Oe,Q,et,St,Ft,Zt),Ft.side=Ce,Ft.needsUpdate=!0,ie=!0}}ie===!0&&(C.updateMultisampleRenderTarget(Ot),C.updateRenderTargetMipmap(Ot)),M.setRenderTarget(Wt),M.setClearColor(yt,X),M.toneMapping=te}function Si(P,Z,Q){let et=Z.isScene===!0?Z.overrideMaterial:null;for(let q=0,R=P.length;q<R;q++){let Wt=P[q],te=Wt.object,ie=Wt.geometry,me=et===null?Wt.material:et,ue=Wt.group;te.layers.test(Q.layers)&&ls(te,Z,Q,ie,me,ue)}}function ls(P,Z,Q,et,q,R){P.onBeforeRender(M,Z,Q,et,q,R),P.modelViewMatrix.multiplyMatrices(Q.matrixWorldInverse,P.matrixWorld),P.normalMatrix.getNormalMatrix(P.modelViewMatrix),q.onBeforeRender(M,Z,Q,et,P,R),q.transparent===!0&&q.side===ln&&q.forceSinglePass===!1?(q.side=wn,q.needsUpdate=!0,M.renderBufferDirect(Q,Z,et,q,P,R),q.side=es,q.needsUpdate=!0,M.renderBufferDirect(Q,Z,et,q,P,R),q.side=ln):M.renderBufferDirect(Q,Z,et,q,P,R),P.onAfterRender(M,Z,Q,et,q,R)}function Ns(P,Z,Q){Z.isScene!==!0&&(Z=Vt);let et=It.get(P),q=_.state.lights,R=_.state.shadowsArray,Wt=q.state.version,te=Ht.getParameters(P,q.state,R,Z,Q),ie=Ht.getProgramCacheKey(te),me=et.programs;et.environment=P.isMeshStandardMaterial?Z.environment:null,et.fog=Z.fog,et.envMap=(P.isMeshStandardMaterial?Y:E).get(P.envMap||et.environment),me===void 0&&(P.addEventListener("dispose",Ut),me=new Map,et.programs=me);let ue=me.get(ie);if(ue!==void 0){if(et.currentProgram===ue&&et.lightsStateVersion===Wt)return po(P,te),ue}else te.uniforms=Ht.getUniforms(P),P.onBuild(Q,te,M),P.onBeforeCompile(te,M),ue=Ht.acquireProgram(te,ie),me.set(ie,ue),et.uniforms=te.uniforms;let ge=et.uniforms;return(!P.isShaderMaterial&&!P.isRawShaderMaterial||P.clipping===!0)&&(ge.clippingPlanes=pe.uniform),po(P,te),et.needsLights=mo(P),et.lightsStateVersion=Wt,et.needsLights&&(ge.ambientLightColor.value=q.state.ambient,ge.lightProbe.value=q.state.probe,ge.directionalLights.value=q.state.directional,ge.directionalLightShadows.value=q.state.directionalShadow,ge.spotLights.value=q.state.spot,ge.spotLightShadows.value=q.state.spotShadow,ge.rectAreaLights.value=q.state.rectArea,ge.ltc_1.value=q.state.rectAreaLTC1,ge.ltc_2.value=q.state.rectAreaLTC2,ge.pointLights.value=q.state.point,ge.pointLightShadows.value=q.state.pointShadow,ge.hemisphereLights.value=q.state.hemi,ge.directionalShadowMap.value=q.state.directionalShadowMap,ge.directionalShadowMatrix.value=q.state.directionalShadowMatrix,ge.spotShadowMap.value=q.state.spotShadowMap,ge.spotLightMatrix.value=q.state.spotLightMatrix,ge.spotLightMap.value=q.state.spotLightMap,ge.pointShadowMap.value=q.state.pointShadowMap,ge.pointShadowMatrix.value=q.state.pointShadowMatrix),et.currentProgram=ue,et.uniformsList=null,ue}function bi(P){if(P.uniformsList===null){let Z=P.currentProgram.getUniforms();P.uniformsList=cr.seqWithValue(Z.seq,P.uniforms)}return P.uniformsList}function po(P,Z){let Q=It.get(P);Q.outputColorSpace=Z.outputColorSpace,Q.batching=Z.batching,Q.instancing=Z.instancing,Q.instancingColor=Z.instancingColor,Q.skinning=Z.skinning,Q.morphTargets=Z.morphTargets,Q.morphNormals=Z.morphNormals,Q.morphColors=Z.morphColors,Q.morphTargetsCount=Z.morphTargetsCount,Q.numClippingPlanes=Z.numClippingPlanes,Q.numIntersection=Z.numClipIntersection,Q.vertexAlphas=Z.vertexAlphas,Q.vertexTangents=Z.vertexTangents,Q.toneMapping=Z.toneMapping}function He(P,Z,Q,et,q){Z.isScene!==!0&&(Z=Vt),C.resetTextureUnits();let R=Z.fog,Wt=et.isMeshStandardMaterial?Z.environment:null,te=z===null?M.outputColorSpace:z.isXRRenderTarget===!0?z.texture.colorSpace:Ni,ie=(et.isMeshStandardMaterial?Y:E).get(et.envMap||Wt),me=et.vertexColors===!0&&!!Q.attributes.color&&Q.attributes.color.itemSize===4,ue=!!Q.attributes.tangent&&(!!et.normalMap||et.anisotropy>0),ge=!!Q.morphAttributes.position,Oe=!!Q.morphAttributes.normal,St=!!Q.morphAttributes.color,Ft=ji;et.toneMapped&&(z===null||z.isXRRenderTarget===!0)&&(Ft=M.toneMapping);let Zt=Q.morphAttributes.position||Q.morphAttributes.normal||Q.morphAttributes.color,Ce=Zt!==void 0?Zt.length:0,Me=It.get(et),Xn=_.state.lights;if(ut===!0&&(Nt===!0||P!==w)){let xn=P===w&&et.id===K;pe.setState(et,P,xn)}let Ae=!1;et.version===Me.__version?(Me.needsLights&&Me.lightsStateVersion!==Xn.state.version||Me.outputColorSpace!==te||q.isBatchedMesh&&Me.batching===!1||!q.isBatchedMesh&&Me.batching===!0||q.isInstancedMesh&&Me.instancing===!1||!q.isInstancedMesh&&Me.instancing===!0||q.isSkinnedMesh&&Me.skinning===!1||!q.isSkinnedMesh&&Me.skinning===!0||q.isInstancedMesh&&Me.instancingColor===!0&&q.instanceColor===null||q.isInstancedMesh&&Me.instancingColor===!1&&q.instanceColor!==null||Me.envMap!==ie||et.fog===!0&&Me.fog!==R||Me.numClippingPlanes!==void 0&&(Me.numClippingPlanes!==pe.numPlanes||Me.numIntersection!==pe.numIntersection)||Me.vertexAlphas!==me||Me.vertexTangents!==ue||Me.morphTargets!==ge||Me.morphNormals!==Oe||Me.morphColors!==St||Me.toneMapping!==Ft||bt.isWebGL2===!0&&Me.morphTargetsCount!==Ce)&&(Ae=!0):(Ae=!0,Me.__version=et.version);let An=Me.currentProgram;Ae===!0&&(An=Ns(et,Z,q));let yr=!1,si=!1,hs=!1,an=An.getUniforms(),Rn=Me.uniforms;if(ht.useProgram(An.program)&&(yr=!0,si=!0,hs=!0),et.id!==K&&(K=et.id,si=!0),yr||w!==P){an.setValue(k,"projectionMatrix",P.projectionMatrix),an.setValue(k,"viewMatrix",P.matrixWorldInverse);let xn=an.map.cameraPosition;xn!==void 0&&xn.setValue(k,Jt.setFromMatrixPosition(P.matrixWorld)),bt.logarithmicDepthBuffer&&an.setValue(k,"logDepthBufFC",2/(Math.log(P.far+1)/Math.LN2)),(et.isMeshPhongMaterial||et.isMeshToonMaterial||et.isMeshLambertMaterial||et.isMeshBasicMaterial||et.isMeshStandardMaterial||et.isShaderMaterial)&&an.setValue(k,"isOrthographic",P.isOrthographicCamera===!0),w!==P&&(w=P,si=!0,hs=!0)}if(q.isSkinnedMesh){an.setOptional(k,q,"bindMatrix"),an.setOptional(k,q,"bindMatrixInverse");let xn=q.skeleton;xn&&(bt.floatVertexTextures?(xn.boneTexture===null&&xn.computeBoneTexture(),an.setValue(k,"boneTexture",xn.boneTexture,C)):console.warn("THREE.WebGLRenderer: SkinnedMesh can only be used with WebGL 2. With WebGL 1 OES_texture_float and vertex textures support is required."))}q.isBatchedMesh&&(an.setOptional(k,q,"batchingTexture"),an.setValue(k,"batchingTexture",q._matricesTexture,C));let us=Q.morphAttributes;if((us.position!==void 0||us.normal!==void 0||us.color!==void 0&&bt.isWebGL2===!0)&&Ee.update(q,Q,An),(si||Me.receiveShadow!==q.receiveShadow)&&(Me.receiveShadow=q.receiveShadow,an.setValue(k,"receiveShadow",q.receiveShadow)),et.isMeshGouraudMaterial&&et.envMap!==null&&(Rn.envMap.value=ie,Rn.flipEnvMap.value=ie.isCubeTexture&&ie.isRenderTargetTexture===!1?-1:1),si&&(an.setValue(k,"toneMappingExposure",M.toneMappingExposure),Me.needsLights&&Wn(Rn,hs),R&&et.fog===!0&&Lt.refreshFogUniforms(Rn,R),Lt.refreshMaterialUniforms(Rn,et,nt,tt,Ot),cr.upload(k,bi(Me),Rn,C)),et.isShaderMaterial&&et.uniformsNeedUpdate===!0&&(cr.upload(k,bi(Me),Rn,C),et.uniformsNeedUpdate=!1),et.isSpriteMaterial&&an.setValue(k,"center",q.center),an.setValue(k,"modelViewMatrix",q.modelViewMatrix),an.setValue(k,"normalMatrix",q.normalMatrix),an.setValue(k,"modelMatrix",q.matrixWorld),et.isShaderMaterial||et.isRawShaderMaterial){let xn=et.uniformsGroups;for(let Gi=0,Xe=xn.length;Gi<Xe;Gi++)if(bt.isWebGL2){let Yn=xn[Gi];Ue.update(Yn,An),Ue.bind(Yn,An)}else console.warn("THREE.WebGLRenderer: Uniform Buffer Objects can only be used with WebGL 2.")}return An}function Wn(P,Z){P.ambientLightColor.needsUpdate=Z,P.lightProbe.needsUpdate=Z,P.directionalLights.needsUpdate=Z,P.directionalLightShadows.needsUpdate=Z,P.pointLights.needsUpdate=Z,P.pointLightShadows.needsUpdate=Z,P.spotLights.needsUpdate=Z,P.spotLightShadows.needsUpdate=Z,P.rectAreaLights.needsUpdate=Z,P.hemisphereLights.needsUpdate=Z}function mo(P){return P.isMeshLambertMaterial||P.isMeshToonMaterial||P.isMeshPhongMaterial||P.isMeshStandardMaterial||P.isShadowMaterial||P.isShaderMaterial&&P.lights===!0}this.getActiveCubeFace=function(){return W},this.getActiveMipmapLevel=function(){return F},this.getRenderTarget=function(){return z},this.setRenderTargetTextures=function(P,Z,Q){It.get(P.texture).__webglTexture=Z,It.get(P.depthTexture).__webglTexture=Q;let et=It.get(P);et.__hasExternalTextures=!0,et.__hasExternalTextures&&(et.__autoAllocateDepthBuffer=Q===void 0,et.__autoAllocateDepthBuffer||rt.has("WEBGL_multisampled_render_to_texture")===!0&&(console.warn("THREE.WebGLRenderer: Render-to-texture extension was disabled because an external texture was provided"),et.__useRenderToTexture=!1))},this.setRenderTargetFramebuffer=function(P,Z){let Q=It.get(P);Q.__webglFramebuffer=Z,Q.__useDefaultFramebuffer=Z===void 0},this.setRenderTarget=function(P,Z=0,Q=0){z=P,W=Z,F=Q;let et=!0,q=null,R=!1,Wt=!1;if(P){let ie=It.get(P);ie.__useDefaultFramebuffer!==void 0?(ht.bindFramebuffer(k.FRAMEBUFFER,null),et=!1):ie.__webglFramebuffer===void 0?C.setupRenderTarget(P):ie.__hasExternalTextures&&C.rebindTextures(P,It.get(P.texture).__webglTexture,It.get(P.depthTexture).__webglTexture);let me=P.texture;(me.isData3DTexture||me.isDataArrayTexture||me.isCompressedArrayTexture)&&(Wt=!0);let ue=It.get(P).__webglFramebuffer;P.isWebGLCubeRenderTarget?(Array.isArray(ue[Z])?q=ue[Z][Q]:q=ue[Z],R=!0):bt.isWebGL2&&P.samples>0&&C.useMultisampledRTT(P)===!1?q=It.get(P).__webglMultisampledFramebuffer:Array.isArray(ue)?q=ue[Q]:q=ue,U.copy(P.viewport),$.copy(P.scissor),ot=P.scissorTest}else U.copy(ct).multiplyScalar(nt).floor(),$.copy(lt).multiplyScalar(nt).floor(),ot=Dt;if(ht.bindFramebuffer(k.FRAMEBUFFER,q)&&bt.drawBuffers&&et&&ht.drawBuffers(P,q),ht.viewport(U),ht.scissor($),ht.setScissorTest(ot),R){let ie=It.get(P.texture);k.framebufferTexture2D(k.FRAMEBUFFER,k.COLOR_ATTACHMENT0,k.TEXTURE_CUBE_MAP_POSITIVE_X+Z,ie.__webglTexture,Q)}else if(Wt){let ie=It.get(P.texture),me=Z||0;k.framebufferTextureLayer(k.FRAMEBUFFER,k.COLOR_ATTACHMENT0,ie.__webglTexture,Q||0,me)}K=-1},this.readRenderTargetPixels=function(P,Z,Q,et,q,R,Wt){if(!(P&&P.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let te=It.get(P).__webglFramebuffer;if(P.isWebGLCubeRenderTarget&&Wt!==void 0&&(te=te[Wt]),te){ht.bindFramebuffer(k.FRAMEBUFFER,te);try{let ie=P.texture,me=ie.format,ue=ie.type;if(me!==fi&&zt.convert(me)!==k.getParameter(k.IMPLEMENTATION_COLOR_READ_FORMAT)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}let ge=ue===Xr&&(rt.has("EXT_color_buffer_half_float")||bt.isWebGL2&&rt.has("EXT_color_buffer_float"));if(ue!==Qi&&zt.convert(ue)!==k.getParameter(k.IMPLEMENTATION_COLOR_READ_TYPE)&&!(ue===Ji&&(bt.isWebGL2||rt.has("OES_texture_float")||rt.has("WEBGL_color_buffer_float")))&&!ge){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}Z>=0&&Z<=P.width-et&&Q>=0&&Q<=P.height-q&&k.readPixels(Z,Q,et,q,zt.convert(me),zt.convert(ue),R)}finally{let ie=z!==null?It.get(z).__webglFramebuffer:null;ht.bindFramebuffer(k.FRAMEBUFFER,ie)}}},this.copyFramebufferToTexture=function(P,Z,Q=0){let et=Math.pow(2,-Q),q=Math.floor(Z.image.width*et),R=Math.floor(Z.image.height*et);C.setTexture2D(Z,0),k.copyTexSubImage2D(k.TEXTURE_2D,Q,0,0,P.x,P.y,q,R),ht.unbindTexture()},this.copyTextureToTexture=function(P,Z,Q,et=0){let q=Z.image.width,R=Z.image.height,Wt=zt.convert(Q.format),te=zt.convert(Q.type);C.setTexture2D(Q,0),k.pixelStorei(k.UNPACK_FLIP_Y_WEBGL,Q.flipY),k.pixelStorei(k.UNPACK_PREMULTIPLY_ALPHA_WEBGL,Q.premultiplyAlpha),k.pixelStorei(k.UNPACK_ALIGNMENT,Q.unpackAlignment),Z.isDataTexture?k.texSubImage2D(k.TEXTURE_2D,et,P.x,P.y,q,R,Wt,te,Z.image.data):Z.isCompressedTexture?k.compressedTexSubImage2D(k.TEXTURE_2D,et,P.x,P.y,Z.mipmaps[0].width,Z.mipmaps[0].height,Wt,Z.mipmaps[0].data):k.texSubImage2D(k.TEXTURE_2D,et,P.x,P.y,Wt,te,Z.image),et===0&&Q.generateMipmaps&&k.generateMipmap(k.TEXTURE_2D),ht.unbindTexture()},this.copyTextureToTexture3D=function(P,Z,Q,et,q=0){if(M.isWebGL1Renderer){console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: can only be used with WebGL2.");return}let R=P.max.x-P.min.x+1,Wt=P.max.y-P.min.y+1,te=P.max.z-P.min.z+1,ie=zt.convert(et.format),me=zt.convert(et.type),ue;if(et.isData3DTexture)C.setTexture3D(et,0),ue=k.TEXTURE_3D;else if(et.isDataArrayTexture||et.isCompressedArrayTexture)C.setTexture2DArray(et,0),ue=k.TEXTURE_2D_ARRAY;else{console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: only supports THREE.DataTexture3D and THREE.DataTexture2DArray.");return}k.pixelStorei(k.UNPACK_FLIP_Y_WEBGL,et.flipY),k.pixelStorei(k.UNPACK_PREMULTIPLY_ALPHA_WEBGL,et.premultiplyAlpha),k.pixelStorei(k.UNPACK_ALIGNMENT,et.unpackAlignment);let ge=k.getParameter(k.UNPACK_ROW_LENGTH),Oe=k.getParameter(k.UNPACK_IMAGE_HEIGHT),St=k.getParameter(k.UNPACK_SKIP_PIXELS),Ft=k.getParameter(k.UNPACK_SKIP_ROWS),Zt=k.getParameter(k.UNPACK_SKIP_IMAGES),Ce=Q.isCompressedTexture?Q.mipmaps[q]:Q.image;k.pixelStorei(k.UNPACK_ROW_LENGTH,Ce.width),k.pixelStorei(k.UNPACK_IMAGE_HEIGHT,Ce.height),k.pixelStorei(k.UNPACK_SKIP_PIXELS,P.min.x),k.pixelStorei(k.UNPACK_SKIP_ROWS,P.min.y),k.pixelStorei(k.UNPACK_SKIP_IMAGES,P.min.z),Q.isDataTexture||Q.isData3DTexture?k.texSubImage3D(ue,q,Z.x,Z.y,Z.z,R,Wt,te,ie,me,Ce.data):Q.isCompressedArrayTexture?(console.warn("THREE.WebGLRenderer.copyTextureToTexture3D: untested support for compressed srcTexture."),k.compressedTexSubImage3D(ue,q,Z.x,Z.y,Z.z,R,Wt,te,ie,Ce.data)):k.texSubImage3D(ue,q,Z.x,Z.y,Z.z,R,Wt,te,ie,me,Ce),k.pixelStorei(k.UNPACK_ROW_LENGTH,ge),k.pixelStorei(k.UNPACK_IMAGE_HEIGHT,Oe),k.pixelStorei(k.UNPACK_SKIP_PIXELS,St),k.pixelStorei(k.UNPACK_SKIP_ROWS,Ft),k.pixelStorei(k.UNPACK_SKIP_IMAGES,Zt),q===0&&et.generateMipmaps&&k.generateMipmap(ue),ht.unbindTexture()},this.initTexture=function(P){P.isCubeTexture?C.setTextureCube(P,0):P.isData3DTexture?C.setTexture3D(P,0):P.isDataArrayTexture||P.isCompressedArrayTexture?C.setTexture2DArray(P,0):C.setTexture2D(P,0),ht.unbindTexture()},this.resetState=function(){W=0,F=0,z=null,ht.reset(),ae.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Ui}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=t===Fl?"display-p3":"srgb",e.unpackColorSpace=ke.workingColorSpace===Na?"display-p3":"srgb"}get outputEncoding(){return console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace===nn?Es:Ef}set outputEncoding(t){console.warn("THREE.WebGLRenderer: Property .outputEncoding has been removed. Use .outputColorSpace instead."),this.outputColorSpace=t===Es?nn:Ni}get useLegacyLights(){return console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights}set useLegacyLights(t){console.warn("THREE.WebGLRenderer: The property .useLegacyLights has been deprecated. Migrate your lighting according to the following guide: https://discourse.threejs.org/t/updates-to-lighting-in-three-js-r155/53733."),this._useLegacyLights=t}},cl=class extends Kr{};cl.prototype.isWebGL1Renderer=!0;var va=class i{constructor(t,e=25e-5){this.isFogExp2=!0,this.name="",this.color=new fe(t),this.density=e}clone(){return new i(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}};var jr=class extends Tn{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),t.background!==null&&(this.background=t.background.clone()),t.environment!==null&&(this.environment=t.environment.clone()),t.fog!==null&&(this.fog=t.fog.clone()),this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,t.overrideMaterial!==null&&(this.overrideMaterial=t.overrideMaterial.clone()),this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(e.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(e.object.backgroundIntensity=this.backgroundIntensity),e}};var Bi=class extends yn{constructor(t,e,n,s=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},tr=new Ne,tf=new Ne,$o=[],ef=new Oi,cx=new Ne,Nr=new De,Fr=new is,Qr=class extends De{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new Bi(new Float32Array(n*16),16),this.instanceColor=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<n;s++)this.setMatrixAt(s,cx)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new Oi),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,tr),ef.copy(t.boundingBox).applyMatrix4(tr),this.boundingBox.union(ef)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new is),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,tr),Fr.copy(t.boundingSphere).applyMatrix4(tr),this.boundingSphere.union(Fr)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),t.instanceColor!==null&&(this.instanceColor=t.instanceColor.clone()),this.count=t.count,t.boundingBox!==null&&(this.boundingBox=t.boundingBox.clone()),t.boundingSphere!==null&&(this.boundingSphere=t.boundingSphere.clone()),this}getColorAt(t,e){e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){e.fromArray(this.instanceMatrix.array,t*16)}raycast(t,e){let n=this.matrixWorld,s=this.count;if(Nr.geometry=this.geometry,Nr.material=this.material,Nr.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Fr.copy(this.boundingSphere),Fr.applyMatrix4(n),t.ray.intersectsSphere(Fr)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,tr),tf.multiplyMatrices(n,tr),Nr.matrixWorld=tf,Nr.raycast(t,$o);for(let a=0,o=$o.length;a<o;a++){let c=$o[a];c.instanceId=r,c.object=this,e.push(c)}$o.length=0}}setColorAt(t,e){this.instanceColor===null&&(this.instanceColor=new Bi(new Float32Array(this.instanceMatrix.count*3),3)),e.toArray(this.instanceColor.array,t*3)}setMatrixAt(t,e){e.toArray(this.instanceMatrix.array,t*16)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"})}};var to=class extends Mi{constructor(t){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new fe(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.alphaMap=t.alphaMap,this.size=t.size,this.sizeAttenuation=t.sizeAttenuation,this.fog=t.fog,this}},nf=new Ne,ll=new Zr,Jo=new is,Ko=new O,ya=class extends Tn{constructor(t=new je,e=new to){super(),this.isPoints=!0,this.type="Points",this.geometry=t,this.material=e,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}raycast(t,e){let n=this.geometry,s=this.matrixWorld,r=t.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Jo.copy(n.boundingSphere),Jo.applyMatrix4(s),Jo.radius+=r,t.ray.intersectsSphere(Jo)===!1)return;nf.copy(s).invert(),ll.copy(t.ray).applyMatrix4(nf);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),c=o*o,l=n.index,f=n.attributes.position;if(l!==null){let d=Math.max(0,a.start),m=Math.min(l.count,a.start+a.count);for(let x=d,S=m;x<S;x++){let _=l.getX(x);Ko.fromBufferAttribute(f,_),sf(Ko,_,c,s,t,e,this)}}else{let d=Math.max(0,a.start),m=Math.min(f.count,a.start+a.count);for(let x=d,S=m;x<S;x++)Ko.fromBufferAttribute(f,x),sf(Ko,x,c,s,t,e,this)}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function sf(i,t,e,n,s,r,a){let o=ll.distanceSqToPoint(i);if(o<e){let c=new O;ll.closestPointToPoint(i,c),c.applyMatrix4(n);let l=s.ray.origin.distanceTo(c);if(l<s.near||l>s.far)return;r.push({distance:l,distanceToRay:Math.sqrt(o),point:c,index:t,face:null,object:a})}}var Ma=class extends Hn{constructor(t,e,n,s,r,a,o,c,l){super(t,e,n,s,r,a,o,c,l),this.isCanvasTexture=!0,this.needsUpdate=!0}},ei=class{constructor(){this.type="Curve",this.arcLengthDivisions=200}getPoint(){return console.warn("THREE.Curve: .getPoint() not implemented."),null}getPointAt(t,e){let n=this.getUtoTmapping(t);return this.getPoint(n,e)}getPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return e}getSpacedPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPointAt(n/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],n,s=this.getPoint(0),r=0;e.push(0);for(let a=1;a<=t;a++)n=this.getPoint(a/t),r+=n.distanceTo(s),e.push(r),s=n;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e){let n=this.getLengths(),s=0,r=n.length,a;e?a=e:a=t*n[r-1];let o=0,c=r-1,l;for(;o<=c;)if(s=Math.floor(o+(c-o)/2),l=n[s]-a,l<0)o=s+1;else if(l>0)c=s-1;else{c=s;break}if(s=c,n[s]===a)return s/(r-1);let h=n[s],d=n[s+1]-h,m=(a-h)/d;return(s+m)/(r-1)}getTangent(t,e){let s=t-1e-4,r=t+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),c=e||(a.isVector2?new Mt:new O);return c.copy(o).sub(a).normalize(),c}getTangentAt(t,e){let n=this.getUtoTmapping(t);return this.getTangent(n,e)}computeFrenetFrames(t,e){let n=new O,s=[],r=[],a=[],o=new O,c=new Ne;for(let m=0;m<=t;m++){let x=m/t;s[m]=this.getTangentAt(x,new O)}r[0]=new O,a[0]=new O;let l=Number.MAX_VALUE,h=Math.abs(s[0].x),f=Math.abs(s[0].y),d=Math.abs(s[0].z);h<=l&&(l=h,n.set(1,0,0)),f<=l&&(l=f,n.set(0,1,0)),d<=l&&n.set(0,0,1),o.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let m=1;m<=t;m++){if(r[m]=r[m-1].clone(),a[m]=a[m-1].clone(),o.crossVectors(s[m-1],s[m]),o.length()>Number.EPSILON){o.normalize();let x=Math.acos(mn(s[m-1].dot(s[m]),-1,1));r[m].applyMatrix4(c.makeRotationAxis(o,x))}a[m].crossVectors(s[m],r[m])}if(e===!0){let m=Math.acos(mn(r[0].dot(r[t]),-1,1));m/=t,s[0].dot(o.crossVectors(r[0],r[t]))>0&&(m=-m);for(let x=1;x<=t;x++)r[x].applyMatrix4(c.makeRotationAxis(s[x],m*x)),a[x].crossVectors(s[x],r[x])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}toJSON(){let t={metadata:{version:4.6,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}},eo=class extends ei{constructor(t=0,e=0,n=1,s=1,r=0,a=Math.PI*2,o=!1,c=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=c}getPoint(t,e){let n=e||new Mt,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+t*r,c=this.aX+this.xRadius*Math.cos(o),l=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let h=Math.cos(this.aRotation),f=Math.sin(this.aRotation),d=c-this.aX,m=l-this.aY;c=d*h-m*f+this.aX,l=d*f+m*h+this.aY}return n.set(c,l)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},hl=class extends eo{constructor(t,e,n,s,r,a){super(t,e,n,n,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function kl(){let i=0,t=0,e=0,n=0;function s(r,a,o,c){i=r,t=o,e=-3*r+3*a-2*o-c,n=2*r-2*a+o+c}return{initCatmullRom:function(r,a,o,c,l){s(a,o,l*(o-r),l*(c-a))},initNonuniformCatmullRom:function(r,a,o,c,l,h,f){let d=(a-r)/l-(o-r)/(l+h)+(o-a)/h,m=(o-a)/h-(c-a)/(h+f)+(c-o)/f;d*=h,m*=h,s(a,o,d,m)},calc:function(r){let a=r*r,o=a*r;return i+t*r+e*a+n*o}}}var jo=new O,Fc=new kl,Oc=new kl,Bc=new kl,ul=class extends ei{constructor(t=[],e=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=n,this.tension=s}getPoint(t,e=new O){let n=e,s=this.points,r=s.length,a=(r-(this.closed?0:1))*t,o=Math.floor(a),c=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:c===0&&o===r-1&&(o=r-2,c=1);let l,h;this.closed||o>0?l=s[(o-1)%r]:(jo.subVectors(s[0],s[1]).add(s[0]),l=jo);let f=s[o%r],d=s[(o+1)%r];if(this.closed||o+2<r?h=s[(o+2)%r]:(jo.subVectors(s[r-1],s[r-2]).add(s[r-1]),h=jo),this.curveType==="centripetal"||this.curveType==="chordal"){let m=this.curveType==="chordal"?.5:.25,x=Math.pow(l.distanceToSquared(f),m),S=Math.pow(f.distanceToSquared(d),m),_=Math.pow(d.distanceToSquared(h),m);S<1e-4&&(S=1),x<1e-4&&(x=S),_<1e-4&&(_=S),Fc.initNonuniformCatmullRom(l.x,f.x,d.x,h.x,x,S,_),Oc.initNonuniformCatmullRom(l.y,f.y,d.y,h.y,x,S,_),Bc.initNonuniformCatmullRom(l.z,f.z,d.z,h.z,x,S,_)}else this.curveType==="catmullrom"&&(Fc.initCatmullRom(l.x,f.x,d.x,h.x,this.tension),Oc.initCatmullRom(l.y,f.y,d.y,h.y,this.tension),Bc.initCatmullRom(l.z,f.z,d.z,h.z,this.tension));return n.set(Fc.calc(c),Oc.calc(c),Bc.calc(c)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(s.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let s=this.points[e];t.points.push(s.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(new O().fromArray(s))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};function rf(i,t,e,n,s){let r=(n-t)*.5,a=(s-e)*.5,o=i*i,c=i*o;return(2*e-2*n+r+a)*c+(-3*e+3*n-2*r-a)*o+r*i+e}function lx(i,t){let e=1-i;return e*e*t}function hx(i,t){return 2*(1-i)*i*t}function ux(i,t){return i*i*t}function Gr(i,t,e,n){return lx(i,t)+hx(i,e)+ux(i,n)}function fx(i,t){let e=1-i;return e*e*e*t}function dx(i,t){let e=1-i;return 3*e*e*i*t}function px(i,t){return 3*(1-i)*i*i*t}function mx(i,t){return i*i*i*t}function Vr(i,t,e,n,s){return fx(i,t)+dx(i,e)+px(i,n)+mx(i,s)}var Sa=class extends ei{constructor(t=new Mt,e=new Mt,n=new Mt,s=new Mt){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=n,this.v3=s}getPoint(t,e=new Mt){let n=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Vr(t,s.x,r.x,a.x,o.x),Vr(t,s.y,r.y,a.y,o.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},fl=class extends ei{constructor(t=new O,e=new O,n=new O,s=new O){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=n,this.v3=s}getPoint(t,e=new O){let n=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Vr(t,s.x,r.x,a.x,o.x),Vr(t,s.y,r.y,a.y,o.y),Vr(t,s.z,r.z,a.z,o.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},ba=class extends ei{constructor(t=new Mt,e=new Mt){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new Mt){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new Mt){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},dl=class extends ei{constructor(t=new O,e=new O){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new O){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new O){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Ea=class extends ei{constructor(t=new Mt,e=new Mt,n=new Mt){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new Mt){let n=e,s=this.v0,r=this.v1,a=this.v2;return n.set(Gr(t,s.x,r.x,a.x),Gr(t,s.y,r.y,a.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},pl=class extends ei{constructor(t=new O,e=new O,n=new O){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new O){let n=e,s=this.v0,r=this.v1,a=this.v2;return n.set(Gr(t,s.x,r.x,a.x),Gr(t,s.y,r.y,a.y),Gr(t,s.z,r.z,a.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},wa=class extends ei{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new Mt){let n=e,s=this.points,r=(s.length-1)*t,a=Math.floor(r),o=r-a,c=s[a===0?a:a-1],l=s[a],h=s[a>s.length-2?s.length-1:a+1],f=s[a>s.length-3?s.length-1:a+2];return n.set(rf(o,c.x,l.x,h.x,f.x),rf(o,c.y,l.y,h.y,f.y)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let s=this.points[e];t.points.push(s.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let s=t.points[e];this.points.push(new Mt().fromArray(s))}return this}},ml=Object.freeze({__proto__:null,ArcCurve:hl,CatmullRomCurve3:ul,CubicBezierCurve:Sa,CubicBezierCurve3:fl,EllipseCurve:eo,LineCurve:ba,LineCurve3:dl,QuadraticBezierCurve:Ea,QuadraticBezierCurve3:pl,SplineCurve:wa}),gl=class extends ei{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let n=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new ml[n](e,t))}return this}getPoint(t,e){let n=t*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let a=s[r]-n,o=this.curves[r],c=o.getLength(),l=c===0?0:1-a/c;return o.getPointAt(l,e)}r++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let n=0,s=this.curves.length;n<s;n++)e+=this.curves[n].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],n;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?t*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?t*a.points.length:t,c=a.getPoints(o);for(let l=0;l<c.length;l++){let h=c[l];n&&n.equals(h)||(e.push(h),n=h)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let s=t.curves[e];this.curves.push(s.clone())}return this.autoClose=t.autoClose,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,n=this.curves.length;e<n;e++){let s=this.curves[e];t.curves.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let s=t.curves[e];this.curves.push(new ml[s.type]().fromJSON(s))}return this}},As=class extends gl{constructor(t){super(),this.type="Path",this.currentPoint=new Mt,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,n=t.length;e<n;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let n=new ba(this.currentPoint.clone(),new Mt(t,e));return this.curves.push(n),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,n,s){let r=new Ea(this.currentPoint.clone(),new Mt(t,e),new Mt(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(t,e,n,s,r,a){let o=new Sa(this.currentPoint.clone(),new Mt(t,e),new Mt(n,s),new Mt(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),n=new wa(e);return this.curves.push(n),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,n,s,r,a){let o=this.currentPoint.x,c=this.currentPoint.y;return this.absarc(t+o,e+c,n,s,r,a),this}absarc(t,e,n,s,r,a){return this.absellipse(t,e,n,n,s,r,a),this}ellipse(t,e,n,s,r,a,o,c){let l=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(t+l,e+h,n,s,r,a,o,c),this}absellipse(t,e,n,s,r,a,o,c){let l=new eo(t,e,n,s,r,a,o,c);if(this.curves.length>0){let f=l.getPoint(0);f.equals(this.currentPoint)||this.lineTo(f.x,f.y)}this.curves.push(l);let h=l.getPoint(1);return this.currentPoint.copy(h),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},Rs=class i extends je{constructor(t=[new Mt(0,-.5),new Mt(.5,0),new Mt(0,.5)],e=12,n=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:t,segments:e,phiStart:n,phiLength:s},e=Math.floor(e),s=mn(s,0,Math.PI*2);let r=[],a=[],o=[],c=[],l=[],h=1/e,f=new O,d=new Mt,m=new O,x=new O,S=new O,_=0,g=0;for(let A=0;A<=t.length-1;A++)switch(A){case 0:_=t[A+1].x-t[A].x,g=t[A+1].y-t[A].y,m.x=g*1,m.y=-_,m.z=g*0,S.copy(m),m.normalize(),c.push(m.x,m.y,m.z);break;case t.length-1:c.push(S.x,S.y,S.z);break;default:_=t[A+1].x-t[A].x,g=t[A+1].y-t[A].y,m.x=g*1,m.y=-_,m.z=g*0,x.copy(m),m.x+=S.x,m.y+=S.y,m.z+=S.z,m.normalize(),c.push(m.x,m.y,m.z),S.copy(x)}for(let A=0;A<=e;A++){let M=n+A*h*s,N=Math.sin(M),W=Math.cos(M);for(let F=0;F<=t.length-1;F++){f.x=t[F].x*N,f.y=t[F].y,f.z=t[F].x*W,a.push(f.x,f.y,f.z),d.x=A/e,d.y=F/(t.length-1),o.push(d.x,d.y);let z=c[3*F+0]*N,K=c[3*F+1],w=c[3*F+0]*W;l.push(z,K,w)}}for(let A=0;A<e;A++)for(let M=0;M<t.length-1;M++){let N=M+A*t.length,W=N,F=N+t.length,z=N+t.length+1,K=N+1;r.push(W,F,K),r.push(z,K,F)}this.setIndex(r),this.setAttribute("position",new de(a,3)),this.setAttribute("uv",new de(o,2)),this.setAttribute("normal",new de(l,3))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.points,t.segments,t.phiStart,t.phiLength)}},Cs=class i extends Rs{constructor(t=1,e=1,n=4,s=8){let r=new As;r.absarc(0,-e/2,t,Math.PI*1.5,0),r.absarc(0,e/2,t,0,Math.PI*.5),super(r.getPoints(n),s),this.type="CapsuleGeometry",this.parameters={radius:t,length:e,capSegments:n,radialSegments:s}}static fromJSON(t){return new i(t.radius,t.length,t.capSegments,t.radialSegments)}},mr=class i extends je{constructor(t=1,e=32,n=0,s=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:s},e=Math.max(3,e);let r=[],a=[],o=[],c=[],l=new O,h=new Mt;a.push(0,0,0),o.push(0,0,1),c.push(.5,.5);for(let f=0,d=3;f<=e;f++,d+=3){let m=n+f/e*s;l.x=t*Math.cos(m),l.y=t*Math.sin(m),a.push(l.x,l.y,l.z),o.push(0,0,1),h.x=(a[d]/t+1)/2,h.y=(a[d+1]/t+1)/2,c.push(h.x,h.y)}for(let f=1;f<=e;f++)r.push(f,f+1,0);this.setIndex(r),this.setAttribute("position",new de(a,3)),this.setAttribute("normal",new de(o,3)),this.setAttribute("uv",new de(c,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.segments,t.thetaStart,t.thetaLength)}},tn=class i extends je{constructor(t=1,e=1,n=1,s=32,r=1,a=!1,o=0,c=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:c};let l=this;s=Math.floor(s),r=Math.floor(r);let h=[],f=[],d=[],m=[],x=0,S=[],_=n/2,g=0;A(),a===!1&&(t>0&&M(!0),e>0&&M(!1)),this.setIndex(h),this.setAttribute("position",new de(f,3)),this.setAttribute("normal",new de(d,3)),this.setAttribute("uv",new de(m,2));function A(){let N=new O,W=new O,F=0,z=(e-t)/n;for(let K=0;K<=r;K++){let w=[],U=K/r,$=U*(e-t)+t;for(let ot=0;ot<=s;ot++){let yt=ot/s,X=yt*c+o,j=Math.sin(X),tt=Math.cos(X);W.x=$*j,W.y=-U*n+_,W.z=$*tt,f.push(W.x,W.y,W.z),N.set(j,z,tt).normalize(),d.push(N.x,N.y,N.z),m.push(yt,1-U),w.push(x++)}S.push(w)}for(let K=0;K<s;K++)for(let w=0;w<r;w++){let U=S[w][K],$=S[w+1][K],ot=S[w+1][K+1],yt=S[w][K+1];h.push(U,$,yt),h.push($,ot,yt),F+=6}l.addGroup(g,F,0),g+=F}function M(N){let W=x,F=new Mt,z=new O,K=0,w=N===!0?t:e,U=N===!0?1:-1;for(let ot=1;ot<=s;ot++)f.push(0,_*U,0),d.push(0,U,0),m.push(.5,.5),x++;let $=x;for(let ot=0;ot<=s;ot++){let X=ot/s*c+o,j=Math.cos(X),tt=Math.sin(X);z.x=w*tt,z.y=_*U,z.z=w*j,f.push(z.x,z.y,z.z),d.push(0,U,0),F.x=j*.5+.5,F.y=tt*.5*U+.5,m.push(F.x,F.y),x++}for(let ot=0;ot<s;ot++){let yt=W+ot,X=$+ot;N===!0?h.push(X,X+1,yt):h.push(X+1,X,yt),K+=3}l.addGroup(g,K,N===!0?1:2),g+=K}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},no=class i extends tn{constructor(t=1,e=1,n=32,s=1,r=!1,a=0,o=Math.PI*2){super(0,t,e,n,s,r,a,o),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:a,thetaLength:o}}static fromJSON(t){return new i(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},io=class i extends je{constructor(t=[],e=[],n=1,s=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:t,indices:e,radius:n,detail:s};let r=[],a=[];o(s),l(n),h(),this.setAttribute("position",new de(r,3)),this.setAttribute("normal",new de(r.slice(),3)),this.setAttribute("uv",new de(a,2)),s===0?this.computeVertexNormals():this.normalizeNormals();function o(A){let M=new O,N=new O,W=new O;for(let F=0;F<e.length;F+=3)m(e[F+0],M),m(e[F+1],N),m(e[F+2],W),c(M,N,W,A)}function c(A,M,N,W){let F=W+1,z=[];for(let K=0;K<=F;K++){z[K]=[];let w=A.clone().lerp(N,K/F),U=M.clone().lerp(N,K/F),$=F-K;for(let ot=0;ot<=$;ot++)ot===0&&K===F?z[K][ot]=w:z[K][ot]=w.clone().lerp(U,ot/$)}for(let K=0;K<F;K++)for(let w=0;w<2*(F-K)-1;w++){let U=Math.floor(w/2);w%2===0?(d(z[K][U+1]),d(z[K+1][U]),d(z[K][U])):(d(z[K][U+1]),d(z[K+1][U+1]),d(z[K+1][U]))}}function l(A){let M=new O;for(let N=0;N<r.length;N+=3)M.x=r[N+0],M.y=r[N+1],M.z=r[N+2],M.normalize().multiplyScalar(A),r[N+0]=M.x,r[N+1]=M.y,r[N+2]=M.z}function h(){let A=new O;for(let M=0;M<r.length;M+=3){A.x=r[M+0],A.y=r[M+1],A.z=r[M+2];let N=_(A)/2/Math.PI+.5,W=g(A)/Math.PI+.5;a.push(N,1-W)}x(),f()}function f(){for(let A=0;A<a.length;A+=6){let M=a[A+0],N=a[A+2],W=a[A+4],F=Math.max(M,N,W),z=Math.min(M,N,W);F>.9&&z<.1&&(M<.2&&(a[A+0]+=1),N<.2&&(a[A+2]+=1),W<.2&&(a[A+4]+=1))}}function d(A){r.push(A.x,A.y,A.z)}function m(A,M){let N=A*3;M.x=t[N+0],M.y=t[N+1],M.z=t[N+2]}function x(){let A=new O,M=new O,N=new O,W=new O,F=new Mt,z=new Mt,K=new Mt;for(let w=0,U=0;w<r.length;w+=9,U+=6){A.set(r[w+0],r[w+1],r[w+2]),M.set(r[w+3],r[w+4],r[w+5]),N.set(r[w+6],r[w+7],r[w+8]),F.set(a[U+0],a[U+1]),z.set(a[U+2],a[U+3]),K.set(a[U+4],a[U+5]),W.copy(A).add(M).add(N).divideScalar(3);let $=_(W);S(F,U+0,A,$),S(z,U+2,M,$),S(K,U+4,N,$)}}function S(A,M,N,W){W<0&&A.x===1&&(a[M]=A.x-1),N.x===0&&N.z===0&&(a[M]=W/2/Math.PI+.5)}function _(A){return Math.atan2(A.z,-A.x)}function g(A){return Math.atan2(-A.y,Math.sqrt(A.x*A.x+A.z*A.z))}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.vertices,t.indices,t.radius,t.details)}},so=class i extends io{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,s=1/n,r=[-1,-1,-1,-1,-1,1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,1,1,1,-1,1,1,1,0,-s,-n,0,-s,n,0,s,-n,0,s,n,-s,-n,0,-s,n,0,s,-n,0,s,n,0,-n,0,-s,n,0,-s,-n,0,s,n,0,s],a=[3,11,7,3,7,15,3,15,13,7,19,17,7,17,6,7,6,15,17,4,8,17,8,10,17,10,6,8,0,16,8,16,2,8,2,10,0,12,1,0,1,18,0,18,16,6,10,2,6,2,13,6,13,15,2,16,18,2,18,3,2,3,13,18,1,9,18,9,11,18,11,3,4,14,12,4,12,0,4,0,8,11,9,5,11,5,19,11,19,7,19,5,14,19,14,4,19,4,17,1,12,14,1,14,5,1,5,9];super(r,a,t,e),this.type="DodecahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}};var ni=class extends As{constructor(t){super(t),this.uuid=Us(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let n=0,s=this.holes.length;n<s;n++)e[n]=this.holes[n].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let s=t.holes[e];this.holes.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,n=this.holes.length;e<n;e++){let s=this.holes[e];t.holes.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let s=t.holes[e];this.holes.push(new As().fromJSON(s))}return this}},gx={triangulate:function(i,t,e=2){let n=t&&t.length,s=n?t[0]*e:i.length,r=Ff(i,0,s,e,!0),a=[];if(!r||r.next===r.prev)return a;let o,c,l,h,f,d,m;if(n&&(r=Mx(i,t,r,e)),i.length>80*e){o=l=i[0],c=h=i[1];for(let x=e;x<s;x+=e)f=i[x],d=i[x+1],f<o&&(o=f),d<c&&(c=d),f>l&&(l=f),d>h&&(h=d);m=Math.max(l-o,h-c),m=m!==0?32767/m:0}return ro(r,a,e,o,c,m,0),a}};function Ff(i,t,e,n,s){let r,a;if(s===Lx(i,t,e,n)>0)for(r=t;r<e;r+=n)a=of(r,i[r],i[r+1],a);else for(r=e-n;r>=t;r-=n)a=of(r,i[r],i[r+1],a);return a&&Oa(a,a.next)&&(ao(a),a=a.next),a}function Ps(i,t){if(!i)return i;t||(t=i);let e=i,n;do if(n=!1,!e.steiner&&(Oa(e,e.next)||Qe(e.prev,e,e.next)===0)){if(ao(e),e=t=e.prev,e===e.next)break;n=!0}else e=e.next;while(n||e!==t);return t}function ro(i,t,e,n,s,r,a){if(!i)return;!a&&r&&Tx(i,n,s,r);let o=i,c,l;for(;i.prev!==i.next;){if(c=i.prev,l=i.next,r?xx(i,n,s,r):_x(i)){t.push(c.i/e|0),t.push(i.i/e|0),t.push(l.i/e|0),ao(i),i=l.next,o=l.next;continue}if(i=l,i===o){a?a===1?(i=vx(Ps(i),t,e),ro(i,t,e,n,s,r,2)):a===2&&yx(i,t,e,n,s,r):ro(Ps(i),t,e,n,s,r,1);break}}}function _x(i){let t=i.prev,e=i,n=i.next;if(Qe(t,e,n)>=0)return!1;let s=t.x,r=e.x,a=n.x,o=t.y,c=e.y,l=n.y,h=s<r?s<a?s:a:r<a?r:a,f=o<c?o<l?o:l:c<l?c:l,d=s>r?s>a?s:a:r>a?r:a,m=o>c?o>l?o:l:c>l?c:l,x=n.next;for(;x!==t;){if(x.x>=h&&x.x<=d&&x.y>=f&&x.y<=m&&rr(s,o,r,c,a,l,x.x,x.y)&&Qe(x.prev,x,x.next)>=0)return!1;x=x.next}return!0}function xx(i,t,e,n){let s=i.prev,r=i,a=i.next;if(Qe(s,r,a)>=0)return!1;let o=s.x,c=r.x,l=a.x,h=s.y,f=r.y,d=a.y,m=o<c?o<l?o:l:c<l?c:l,x=h<f?h<d?h:d:f<d?f:d,S=o>c?o>l?o:l:c>l?c:l,_=h>f?h>d?h:d:f>d?f:d,g=_l(m,x,t,e,n),A=_l(S,_,t,e,n),M=i.prevZ,N=i.nextZ;for(;M&&M.z>=g&&N&&N.z<=A;){if(M.x>=m&&M.x<=S&&M.y>=x&&M.y<=_&&M!==s&&M!==a&&rr(o,h,c,f,l,d,M.x,M.y)&&Qe(M.prev,M,M.next)>=0||(M=M.prevZ,N.x>=m&&N.x<=S&&N.y>=x&&N.y<=_&&N!==s&&N!==a&&rr(o,h,c,f,l,d,N.x,N.y)&&Qe(N.prev,N,N.next)>=0))return!1;N=N.nextZ}for(;M&&M.z>=g;){if(M.x>=m&&M.x<=S&&M.y>=x&&M.y<=_&&M!==s&&M!==a&&rr(o,h,c,f,l,d,M.x,M.y)&&Qe(M.prev,M,M.next)>=0)return!1;M=M.prevZ}for(;N&&N.z<=A;){if(N.x>=m&&N.x<=S&&N.y>=x&&N.y<=_&&N!==s&&N!==a&&rr(o,h,c,f,l,d,N.x,N.y)&&Qe(N.prev,N,N.next)>=0)return!1;N=N.nextZ}return!0}function vx(i,t,e){let n=i;do{let s=n.prev,r=n.next.next;!Oa(s,r)&&Of(s,n,n.next,r)&&oo(s,r)&&oo(r,s)&&(t.push(s.i/e|0),t.push(n.i/e|0),t.push(r.i/e|0),ao(n),ao(n.next),n=i=r),n=n.next}while(n!==i);return Ps(n)}function yx(i,t,e,n,s,r){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Cx(a,o)){let c=Bf(a,o);a=Ps(a,a.next),c=Ps(c,c.next),ro(a,t,e,n,s,r,0),ro(c,t,e,n,s,r,0);return}o=o.next}a=a.next}while(a!==i)}function Mx(i,t,e,n){let s=[],r,a,o,c,l;for(r=0,a=t.length;r<a;r++)o=t[r]*n,c=r<a-1?t[r+1]*n:i.length,l=Ff(i,o,c,n,!1),l===l.next&&(l.steiner=!0),s.push(Rx(l));for(s.sort(Sx),r=0;r<s.length;r++)e=bx(s[r],e);return e}function Sx(i,t){return i.x-t.x}function bx(i,t){let e=Ex(i,t);if(!e)return t;let n=Bf(e,i);return Ps(n,n.next),Ps(e,e.next)}function Ex(i,t){let e=t,n=-1/0,s,r=i.x,a=i.y;do{if(a<=e.y&&a>=e.next.y&&e.next.y!==e.y){let d=e.x+(a-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(d<=r&&d>n&&(n=d,s=e.x<e.next.x?e:e.next,d===r))return s}e=e.next}while(e!==t);if(!s)return null;let o=s,c=s.x,l=s.y,h=1/0,f;e=s;do r>=e.x&&e.x>=c&&r!==e.x&&rr(a<l?r:n,a,c,l,a<l?n:r,a,e.x,e.y)&&(f=Math.abs(a-e.y)/(r-e.x),oo(e,i)&&(f<h||f===h&&(e.x>s.x||e.x===s.x&&wx(s,e)))&&(s=e,h=f)),e=e.next;while(e!==o);return s}function wx(i,t){return Qe(i.prev,i,t.prev)<0&&Qe(t.next,i,i.next)<0}function Tx(i,t,e,n){let s=i;do s.z===0&&(s.z=_l(s.x,s.y,t,e,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,Ax(s)}function Ax(i){let t,e,n,s,r,a,o,c,l=1;do{for(e=i,i=null,r=null,a=0;e;){for(a++,n=e,o=0,t=0;t<l&&(o++,n=n.nextZ,!!n);t++);for(c=l;o>0||c>0&&n;)o!==0&&(c===0||!n||e.z<=n.z)?(s=e,e=e.nextZ,o--):(s=n,n=n.nextZ,c--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;e=n}r.nextZ=null,l*=2}while(a>1);return i}function _l(i,t,e,n,s){return i=(i-e)*s|0,t=(t-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,i|t<<1}function Rx(i){let t=i,e=i;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==i);return e}function rr(i,t,e,n,s,r,a,o){return(s-a)*(t-o)>=(i-a)*(r-o)&&(i-a)*(n-o)>=(e-a)*(t-o)&&(e-a)*(r-o)>=(s-a)*(n-o)}function Cx(i,t){return i.next.i!==t.i&&i.prev.i!==t.i&&!Px(i,t)&&(oo(i,t)&&oo(t,i)&&Ix(i,t)&&(Qe(i.prev,i,t.prev)||Qe(i,t.prev,t))||Oa(i,t)&&Qe(i.prev,i,i.next)>0&&Qe(t.prev,t,t.next)>0)}function Qe(i,t,e){return(t.y-i.y)*(e.x-t.x)-(t.x-i.x)*(e.y-t.y)}function Oa(i,t){return i.x===t.x&&i.y===t.y}function Of(i,t,e,n){let s=ta(Qe(i,t,e)),r=ta(Qe(i,t,n)),a=ta(Qe(e,n,i)),o=ta(Qe(e,n,t));return!!(s!==r&&a!==o||s===0&&Qo(i,e,t)||r===0&&Qo(i,n,t)||a===0&&Qo(e,i,n)||o===0&&Qo(e,t,n))}function Qo(i,t,e){return t.x<=Math.max(i.x,e.x)&&t.x>=Math.min(i.x,e.x)&&t.y<=Math.max(i.y,e.y)&&t.y>=Math.min(i.y,e.y)}function ta(i){return i>0?1:i<0?-1:0}function Px(i,t){let e=i;do{if(e.i!==i.i&&e.next.i!==i.i&&e.i!==t.i&&e.next.i!==t.i&&Of(e,e.next,i,t))return!0;e=e.next}while(e!==i);return!1}function oo(i,t){return Qe(i.prev,i,i.next)<0?Qe(i,t,i.next)>=0&&Qe(i,i.prev,t)>=0:Qe(i,t,i.prev)<0||Qe(i,i.next,t)<0}function Ix(i,t){let e=i,n=!1,s=(i.x+t.x)/2,r=(i.y+t.y)/2;do e.y>r!=e.next.y>r&&e.next.y!==e.y&&s<(e.next.x-e.x)*(r-e.y)/(e.next.y-e.y)+e.x&&(n=!n),e=e.next;while(e!==i);return n}function Bf(i,t){let e=new xl(i.i,i.x,i.y),n=new xl(t.i,t.x,t.y),s=i.next,r=t.prev;return i.next=t,t.prev=i,e.next=s,s.prev=e,n.next=e,e.prev=n,r.next=n,n.prev=r,n}function of(i,t,e,n){let s=new xl(i,t,e);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function ao(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function xl(i,t,e){this.i=i,this.x=t,this.y=e,this.prev=null,this.next=null,this.z=0,this.prevZ=null,this.nextZ=null,this.steiner=!1}function Lx(i,t,e,n){let s=0;for(let r=t,a=e-n;r<e;r+=n)s+=(i[a]-i[r])*(i[r+1]+i[a+1]),a=r;return s}var ts=class i{static area(t){let e=t.length,n=0;for(let s=e-1,r=0;r<e;s=r++)n+=t[s].x*t[r].y-t[r].x*t[s].y;return n*.5}static isClockWise(t){return i.area(t)<0}static triangulateShape(t,e){let n=[],s=[],r=[];af(t),cf(n,t);let a=t.length;e.forEach(af);for(let c=0;c<e.length;c++)s.push(a),a+=e[c].length,cf(n,e[c]);let o=gx.triangulate(n,s);for(let c=0;c<o.length;c+=3)r.push(o.slice(c,c+3));return r}};function af(i){let t=i.length;t>2&&i[t-1].equals(i[0])&&i.pop()}function cf(i,t){for(let e=0;e<t.length;e++)i.push(t[e].x),i.push(t[e].y)}var zi=class i extends je{constructor(t=new ni([new Mt(.5,.5),new Mt(-.5,.5),new Mt(-.5,-.5),new Mt(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let n=this,s=[],r=[];for(let o=0,c=t.length;o<c;o++){let l=t[o];a(l)}this.setAttribute("position",new de(s,3)),this.setAttribute("uv",new de(r,2)),this.computeVertexNormals();function a(o){let c=[],l=e.curveSegments!==void 0?e.curveSegments:12,h=e.steps!==void 0?e.steps:1,f=e.depth!==void 0?e.depth:1,d=e.bevelEnabled!==void 0?e.bevelEnabled:!0,m=e.bevelThickness!==void 0?e.bevelThickness:.2,x=e.bevelSize!==void 0?e.bevelSize:m-.1,S=e.bevelOffset!==void 0?e.bevelOffset:0,_=e.bevelSegments!==void 0?e.bevelSegments:3,g=e.extrudePath,A=e.UVGenerator!==void 0?e.UVGenerator:Ux,M,N=!1,W,F,z,K;g&&(M=g.getSpacedPoints(h),N=!0,d=!1,W=g.computeFrenetFrames(h,!1),F=new O,z=new O,K=new O),d||(_=0,m=0,x=0,S=0);let w=o.extractPoints(l),U=w.shape,$=w.holes;if(!ts.isClockWise(U)){U=U.reverse();for(let k=0,Tt=$.length;k<Tt;k++){let rt=$[k];ts.isClockWise(rt)&&($[k]=rt.reverse())}}let yt=ts.triangulateShape(U,$),X=U;for(let k=0,Tt=$.length;k<Tt;k++){let rt=$[k];U=U.concat(rt)}function j(k,Tt,rt){return Tt||console.error("THREE.ExtrudeGeometry: vec does not exist"),k.clone().addScaledVector(Tt,rt)}let tt=U.length,nt=yt.length;function ft(k,Tt,rt){let bt,ht,Yt,It=k.x-Tt.x,C=k.y-Tt.y,E=rt.x-k.x,Y=rt.y-k.y,vt=It*It+C*C,gt=It*Y-C*E;if(Math.abs(gt)>Number.EPSILON){let _t=Math.sqrt(vt),Ht=Math.sqrt(E*E+Y*Y),Lt=Tt.x-C/_t,At=Tt.y+It/_t,ee=rt.x-Y/Ht,pe=rt.y+E/Ht,pt=((ee-Lt)*Y-(pe-At)*E)/(It*Y-C*E);bt=Lt+It*pt-k.x,ht=At+C*pt-k.y;let Pe=bt*bt+ht*ht;if(Pe<=2)return new Mt(bt,ht);Yt=Math.sqrt(Pe/2)}else{let _t=!1;It>Number.EPSILON?E>Number.EPSILON&&(_t=!0):It<-Number.EPSILON?E<-Number.EPSILON&&(_t=!0):Math.sign(C)===Math.sign(Y)&&(_t=!0),_t?(bt=-C,ht=It,Yt=Math.sqrt(vt)):(bt=It,ht=C,Yt=Math.sqrt(vt/2))}return new Mt(bt/Yt,ht/Yt)}let it=[];for(let k=0,Tt=X.length,rt=Tt-1,bt=k+1;k<Tt;k++,rt++,bt++)rt===Tt&&(rt=0),bt===Tt&&(bt=0),it[k]=ft(X[k],X[rt],X[bt]);let ct=[],lt,Dt=it.concat();for(let k=0,Tt=$.length;k<Tt;k++){let rt=$[k];lt=[];for(let bt=0,ht=rt.length,Yt=ht-1,It=bt+1;bt<ht;bt++,Yt++,It++)Yt===ht&&(Yt=0),It===ht&&(It=0),lt[bt]=ft(rt[bt],rt[Yt],rt[It]);ct.push(lt),Dt=Dt.concat(lt)}for(let k=0;k<_;k++){let Tt=k/_,rt=m*Math.cos(Tt*Math.PI/2),bt=x*Math.sin(Tt*Math.PI/2)+S;for(let ht=0,Yt=X.length;ht<Yt;ht++){let It=j(X[ht],it[ht],bt);Bt(It.x,It.y,-rt)}for(let ht=0,Yt=$.length;ht<Yt;ht++){let It=$[ht];lt=ct[ht];for(let C=0,E=It.length;C<E;C++){let Y=j(It[C],lt[C],bt);Bt(Y.x,Y.y,-rt)}}}let st=x+S;for(let k=0;k<tt;k++){let Tt=d?j(U[k],Dt[k],st):U[k];N?(z.copy(W.normals[0]).multiplyScalar(Tt.x),F.copy(W.binormals[0]).multiplyScalar(Tt.y),K.copy(M[0]).add(z).add(F),Bt(K.x,K.y,K.z)):Bt(Tt.x,Tt.y,0)}for(let k=1;k<=h;k++)for(let Tt=0;Tt<tt;Tt++){let rt=d?j(U[Tt],Dt[Tt],st):U[Tt];N?(z.copy(W.normals[k]).multiplyScalar(rt.x),F.copy(W.binormals[k]).multiplyScalar(rt.y),K.copy(M[k]).add(z).add(F),Bt(K.x,K.y,K.z)):Bt(rt.x,rt.y,f/h*k)}for(let k=_-1;k>=0;k--){let Tt=k/_,rt=m*Math.cos(Tt*Math.PI/2),bt=x*Math.sin(Tt*Math.PI/2)+S;for(let ht=0,Yt=X.length;ht<Yt;ht++){let It=j(X[ht],it[ht],bt);Bt(It.x,It.y,f+rt)}for(let ht=0,Yt=$.length;ht<Yt;ht++){let It=$[ht];lt=ct[ht];for(let C=0,E=It.length;C<E;C++){let Y=j(It[C],lt[C],bt);N?Bt(Y.x,Y.y+M[h-1].y,M[h-1].x+rt):Bt(Y.x,Y.y,f+rt)}}}ut(),Nt();function ut(){let k=s.length/3;if(d){let Tt=0,rt=tt*Tt;for(let bt=0;bt<nt;bt++){let ht=yt[bt];se(ht[2]+rt,ht[1]+rt,ht[0]+rt)}Tt=h+_*2,rt=tt*Tt;for(let bt=0;bt<nt;bt++){let ht=yt[bt];se(ht[0]+rt,ht[1]+rt,ht[2]+rt)}}else{for(let Tt=0;Tt<nt;Tt++){let rt=yt[Tt];se(rt[2],rt[1],rt[0])}for(let Tt=0;Tt<nt;Tt++){let rt=yt[Tt];se(rt[0]+tt*h,rt[1]+tt*h,rt[2]+tt*h)}}n.addGroup(k,s.length/3-k,0)}function Nt(){let k=s.length/3,Tt=0;Ot(X,Tt),Tt+=X.length;for(let rt=0,bt=$.length;rt<bt;rt++){let ht=$[rt];Ot(ht,Tt),Tt+=ht.length}n.addGroup(k,s.length/3-k,1)}function Ot(k,Tt){let rt=k.length;for(;--rt>=0;){let bt=rt,ht=rt-1;ht<0&&(ht=k.length-1);for(let Yt=0,It=h+_*2;Yt<It;Yt++){let C=tt*Yt,E=tt*(Yt+1),Y=Tt+bt+C,vt=Tt+ht+C,gt=Tt+ht+E,_t=Tt+bt+E;Jt(Y,vt,gt,_t)}}}function Bt(k,Tt,rt){c.push(k),c.push(Tt),c.push(rt)}function se(k,Tt,rt){Vt(k),Vt(Tt),Vt(rt);let bt=s.length/3,ht=A.generateTopUV(n,s,bt-3,bt-2,bt-1);ce(ht[0]),ce(ht[1]),ce(ht[2])}function Jt(k,Tt,rt,bt){Vt(k),Vt(Tt),Vt(bt),Vt(Tt),Vt(rt),Vt(bt);let ht=s.length/3,Yt=A.generateSideWallUV(n,s,ht-6,ht-3,ht-2,ht-1);ce(Yt[0]),ce(Yt[1]),ce(Yt[3]),ce(Yt[1]),ce(Yt[2]),ce(Yt[3])}function Vt(k){s.push(c[k*3+0]),s.push(c[k*3+1]),s.push(c[k*3+2])}function ce(k){r.push(k.x),r.push(k.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,n=this.parameters.options;return Dx(e,n,t)}static fromJSON(t,e){let n=[];for(let r=0,a=t.shapes.length;r<a;r++){let o=e[t.shapes[r]];n.push(o)}let s=t.options.extrudePath;return s!==void 0&&(t.options.extrudePath=new ml[s.type]().fromJSON(s)),new i(n,t.options)}},Ux={generateTopUV:function(i,t,e,n,s){let r=t[e*3],a=t[e*3+1],o=t[n*3],c=t[n*3+1],l=t[s*3],h=t[s*3+1];return[new Mt(r,a),new Mt(o,c),new Mt(l,h)]},generateSideWallUV:function(i,t,e,n,s,r){let a=t[e*3],o=t[e*3+1],c=t[e*3+2],l=t[n*3],h=t[n*3+1],f=t[n*3+2],d=t[s*3],m=t[s*3+1],x=t[s*3+2],S=t[r*3],_=t[r*3+1],g=t[r*3+2];return Math.abs(o-h)<Math.abs(a-l)?[new Mt(a,1-c),new Mt(l,1-f),new Mt(d,1-x),new Mt(S,1-g)]:[new Mt(o,1-c),new Mt(h,1-f),new Mt(m,1-x),new Mt(_,1-g)]}};function Dx(i,t,e){if(e.shapes=[],Array.isArray(i))for(let n=0,s=i.length;n<s;n++){let r=i[n];e.shapes.push(r.uuid)}else e.shapes.push(i.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}var Ta=class i extends io{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,s=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(s,r,t,e),this.type="IcosahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}},Aa=class i extends io{constructor(t=1,e=0){let n=[1,0,0,-1,0,0,0,1,0,0,-1,0,0,0,1,0,0,-1],s=[0,2,4,0,4,3,0,3,5,0,5,2,1,2,5,1,5,3,1,3,4,1,4,2];super(n,s,t,e),this.type="OctahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}};var Ra=class i extends je{constructor(t=new ni([new Mt(0,.5),new Mt(-.5,-.5),new Mt(.5,-.5)]),e=12){super(),this.type="ShapeGeometry",this.parameters={shapes:t,curveSegments:e};let n=[],s=[],r=[],a=[],o=0,c=0;if(Array.isArray(t)===!1)l(t);else for(let h=0;h<t.length;h++)l(t[h]),this.addGroup(o,c,h),o+=c,c=0;this.setIndex(n),this.setAttribute("position",new de(s,3)),this.setAttribute("normal",new de(r,3)),this.setAttribute("uv",new de(a,2));function l(h){let f=s.length/3,d=h.extractPoints(e),m=d.shape,x=d.holes;ts.isClockWise(m)===!1&&(m=m.reverse());for(let _=0,g=x.length;_<g;_++){let A=x[_];ts.isClockWise(A)===!0&&(x[_]=A.reverse())}let S=ts.triangulateShape(m,x);for(let _=0,g=x.length;_<g;_++){let A=x[_];m=m.concat(A)}for(let _=0,g=m.length;_<g;_++){let A=m[_];s.push(A.x,A.y,0),r.push(0,0,1),a.push(A.x,A.y)}for(let _=0,g=S.length;_<g;_++){let A=S[_],M=A[0]+f,N=A[1]+f,W=A[2]+f;n.push(M,N,W),c+=3}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes;return Nx(e,t)}static fromJSON(t,e){let n=[];for(let s=0,r=t.shapes.length;s<r;s++){let a=e[t.shapes[s]];n.push(a)}return new i(n,t.curveSegments)}};function Nx(i,t){if(t.shapes=[],Array.isArray(i))for(let e=0,n=i.length;e<n;e++){let s=i[e];t.shapes.push(s.uuid)}else t.shapes.push(i.uuid);return t}var Dn=class i extends je{constructor(t=1,e=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,h=[],f=new O,d=new O,m=[],x=[],S=[],_=[];for(let g=0;g<=n;g++){let A=[],M=g/n,N=0;g===0&&a===0?N=.5/e:g===n&&c===Math.PI&&(N=-.5/e);for(let W=0;W<=e;W++){let F=W/e;f.x=-t*Math.cos(s+F*r)*Math.sin(a+M*o),f.y=t*Math.cos(a+M*o),f.z=t*Math.sin(s+F*r)*Math.sin(a+M*o),x.push(f.x,f.y,f.z),d.copy(f).normalize(),S.push(d.x,d.y,d.z),_.push(F+N,1-M),A.push(l++)}h.push(A)}for(let g=0;g<n;g++)for(let A=0;A<e;A++){let M=h[g][A+1],N=h[g][A],W=h[g+1][A],F=h[g+1][A+1];(g!==0||a>0)&&m.push(M,N,F),(g!==n-1||c<Math.PI)&&m.push(N,W,F)}this.setIndex(m),this.setAttribute("position",new de(x,3)),this.setAttribute("normal",new de(S,3)),this.setAttribute("uv",new de(_,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var co=class i extends je{constructor(t=1,e=.4,n=12,s=48,r=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:s,arc:r},n=Math.floor(n),s=Math.floor(s);let a=[],o=[],c=[],l=[],h=new O,f=new O,d=new O;for(let m=0;m<=n;m++)for(let x=0;x<=s;x++){let S=x/s*r,_=m/n*Math.PI*2;f.x=(t+e*Math.cos(_))*Math.cos(S),f.y=(t+e*Math.cos(_))*Math.sin(S),f.z=e*Math.sin(_),o.push(f.x,f.y,f.z),h.x=t*Math.cos(S),h.y=t*Math.sin(S),d.subVectors(f,h).normalize(),c.push(d.x,d.y,d.z),l.push(x/s),l.push(m/n)}for(let m=1;m<=n;m++)for(let x=1;x<=s;x++){let S=(s+1)*m+x-1,_=(s+1)*(m-1)+x-1,g=(s+1)*(m-1)+x,A=(s+1)*m+x;a.push(S,_,A),a.push(_,g,A)}this.setIndex(a),this.setAttribute("position",new de(o,3)),this.setAttribute("normal",new de(c,3)),this.setAttribute("uv",new de(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc)}};var ii=class extends Mi{constructor(t){super(),this.isMeshStandardMaterial=!0,this.defines={STANDARD:""},this.type="MeshStandardMaterial",this.color=new fe(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new fe(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=wf,this.normalScale=new Mt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}};function ea(i,t,e){return!i||!e&&i.constructor===t?i:typeof t.BYTES_PER_ELEMENT=="number"?new t(i):Array.prototype.slice.call(i)}function Fx(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}var gr=class{constructor(t,e,n,s){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,s=e[n],r=e[n-1];n:{t:{let a;e:{i:if(!(t<s)){for(let o=n+2;;){if(s===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=e[++n],t<s)break t}a=e.length;break e}if(!(t>=r)){let o=e[1];t<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(s=r,r=e[--n-1],t>=r)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(s=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,t,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=t*s;for(let a=0;a!==s;++a)e[a]=n[r+a];return e}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},vl=class extends gr{constructor(t,e,n,s){super(t,e,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:hu,endingEnd:hu}}intervalChanged_(t,e,n){let s=this.parameterPositions,r=t-2,a=t+1,o=s[r],c=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case uu:r=t,o=2*e-n;break;case fu:r=s.length-2,o=e+s[r]-s[r+1];break;default:r=t,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case uu:a=t,c=2*n-e;break;case fu:a=1,c=n+s[1]-s[0];break;default:a=t-1,c=e}let l=(n-e)*.5,h=this.valueSize;this._weightPrev=l/(e-o),this._weightNext=l/(c-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=this._offsetPrev,f=this._offsetNext,d=this._weightPrev,m=this._weightNext,x=(n-e)/(s-e),S=x*x,_=S*x,g=-d*_+2*d*S-d*x,A=(1+d)*_+(-1.5-2*d)*S+(-.5+d)*x+1,M=(-1-m)*_+(1.5+m)*S+.5*x,N=m*_-m*S;for(let W=0;W!==o;++W)r[W]=g*a[h+W]+A*a[l+W]+M*a[c+W]+N*a[f+W];return r}},yl=class extends gr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=(n-e)/(s-e),f=1-h;for(let d=0;d!==o;++d)r[d]=a[l+d]*f+a[c+d]*h;return r}},Ml=class extends gr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t){return this.copySampleValue_(t-1)}},di=class{constructor(t,e,n,s){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=ea(e,this.TimeBufferType),this.values=ea(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:ea(t.times,Array),values:ea(t.values,Array)};let s=t.getInterpolation();s!==t.DefaultInterpolation&&(n.interpolation=s)}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Ml(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new yl(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new vl(this.times,this.values,this.getValueSize(),t)}setInterpolation(t){let e;switch(t){case ia:e=this.InterpolantFactoryMethodDiscrete;break;case sa:e=this.InterpolantFactoryMethodLinear;break;case dc:e=this.InterpolantFactoryMethodSmooth;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return ia;case this.InterpolantFactoryMethodLinear:return sa;case this.InterpolantFactoryMethodSmooth:return dc}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]+=t}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]*=t}return this}trim(t,e){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<t;)++r;for(;a!==-1&&n[a]>e;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,s=this.values,r=n.length;r===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,o,c),t=!1;break}if(a!==null&&a>c){console.error("THREE.KeyframeTrack: Out of order keys.",this,o,c,a),t=!1;break}a=c}if(s!==void 0&&Fx(s))for(let o=0,c=s.length;o!==c;++o){let l=s[o];if(isNaN(l)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,o,l),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===dc,r=t.length-1,a=1;for(let o=1;o<r;++o){let c=!1,l=t[o],h=t[o+1];if(l!==h&&(o!==1||l!==t[0]))if(s)c=!0;else{let f=o*n,d=f-n,m=f+n;for(let x=0;x!==n;++x){let S=e[f+x];if(S!==e[d+x]||S!==e[m+x]){c=!0;break}}}if(c){if(o!==a){t[a]=t[o];let f=o*n,d=a*n;for(let m=0;m!==n;++m)e[d+m]=e[f+m]}++a}}if(r>0){t[a]=t[r];for(let o=r*n,c=a*n,l=0;l!==n;++l)e[c+l]=e[o+l];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,s=new n(this.name,t,e);return s.createInterpolant=this.createInterpolant,s}};di.prototype.TimeBufferType=Float32Array;di.prototype.ValueBufferType=Float32Array;di.prototype.DefaultInterpolation=sa;var Is=class extends di{};Is.prototype.ValueTypeName="bool";Is.prototype.ValueBufferType=Array;Is.prototype.DefaultInterpolation=ia;Is.prototype.InterpolantFactoryMethodLinear=void 0;Is.prototype.InterpolantFactoryMethodSmooth=void 0;var Sl=class extends di{};Sl.prototype.ValueTypeName="color";var bl=class extends di{};bl.prototype.ValueTypeName="number";var El=class extends gr{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-e)/(s-e),l=t*o;for(let h=l+o;l!==h;l+=4)Gn.slerpFlat(r,0,a,l-o,a,l,c);return r}},lo=class extends di{InterpolantFactoryMethodLinear(t){return new El(this.times,this.values,this.getValueSize(),t)}};lo.prototype.ValueTypeName="quaternion";lo.prototype.DefaultInterpolation=sa;lo.prototype.InterpolantFactoryMethodSmooth=void 0;var Ls=class extends di{};Ls.prototype.ValueTypeName="string";Ls.prototype.ValueBufferType=Array;Ls.prototype.DefaultInterpolation=ia;Ls.prototype.InterpolantFactoryMethodLinear=void 0;Ls.prototype.InterpolantFactoryMethodSmooth=void 0;var wl=class extends di{};wl.prototype.ValueTypeName="vector";var lf={enabled:!1,files:{},add:function(i,t){this.enabled!==!1&&(this.files[i]=t)},get:function(i){if(this.enabled!==!1)return this.files[i]},remove:function(i){delete this.files[i]},clear:function(){this.files={}}},Tl=class{constructor(t,e,n){let s=this,r=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this.itemStart=function(h){o++,r===!1&&s.onStart!==void 0&&s.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,s.onProgress!==void 0&&s.onProgress(h,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return c?c(h):h},this.setURLModifier=function(h){return c=h,this},this.addHandler=function(h,f){return l.push(h,f),this},this.removeHandler=function(h){let f=l.indexOf(h);return f!==-1&&l.splice(f,2),this},this.getHandler=function(h){for(let f=0,d=l.length;f<d;f+=2){let m=l[f],x=l[f+1];if(m.global&&(m.lastIndex=0),m.test(h))return x}return null}}},Ox=new Tl,ho=class{constructor(t){this.manager=t!==void 0?t:Ox,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(t,e){let n=this;return new Promise(function(s,r){n.load(t,s,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}};ho.DEFAULT_MATERIAL_NAME="__DEFAULT";var Al=class extends ho{constructor(t){super(t)}load(t,e,n,s){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,a=lf.get(t);if(a!==void 0)return r.manager.itemStart(t),setTimeout(function(){e&&e(a),r.manager.itemEnd(t)},0),a;let o=qr("img");function c(){h(),lf.add(t,this),e&&e(this),r.manager.itemEnd(t)}function l(f){h(),s&&s(f),r.manager.itemError(t),r.manager.itemEnd(t)}function h(){o.removeEventListener("load",c,!1),o.removeEventListener("error",l,!1)}return o.addEventListener("load",c,!1),o.addEventListener("error",l,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),r.manager.itemStart(t),o.src=t,o}};var Ca=class extends ho{constructor(t){super(t)}load(t,e,n,s){let r=new Hn,a=new Al(this.manager);return a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(t,function(o){r.image=o,r.needsUpdate=!0,e!==void 0&&e(r)},n,s),r}},uo=class extends Tn{constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new fe(t),this.intensity=e}dispose(){}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,this.groundColor!==void 0&&(e.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(e.object.distance=this.distance),this.angle!==void 0&&(e.object.angle=this.angle),this.decay!==void 0&&(e.object.decay=this.decay),this.penumbra!==void 0&&(e.object.penumbra=this.penumbra),this.shadow!==void 0&&(e.object.shadow=this.shadow.toJSON()),e}},Pa=class extends uo{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Tn.DEFAULT_UP),this.updateMatrix(),this.groundColor=new fe(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}},zc=new Ne,hf=new O,uf=new O,Ia=class{constructor(t){this.camera=t,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Mt(512,512),this.map=null,this.mapPass=null,this.matrix=new Ne,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Jr,this._frameExtents=new Mt(1,1),this._viewportCount=1,this._viewports=[new Ke(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera,n=this.matrix;hf.setFromMatrixPosition(t.matrixWorld),e.position.copy(hf),uf.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(uf),e.updateMatrixWorld(),zc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),this._frustum.setFromProjectionMatrix(zc),n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(zc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.bias=t.bias,this.radius=t.radius,this.mapSize.copy(t.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return this.bias!==0&&(t.bias=this.bias),this.normalBias!==0&&(t.normalBias=this.normalBias),this.radius!==1&&(t.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(t.mapSize=this.mapSize.toArray()),t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}};var ff=new Ne,Or=new O,kc=new O,Rl=class extends Ia{constructor(){super(new En(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new Mt(4,2),this._viewportCount=6,this._viewports=[new Ke(2,1,1,1),new Ke(0,1,1,1),new Ke(3,1,1,1),new Ke(1,1,1,1),new Ke(3,0,1,1),new Ke(1,0,1,1)],this._cubeDirections=[new O(1,0,0),new O(-1,0,0),new O(0,0,1),new O(0,0,-1),new O(0,1,0),new O(0,-1,0)],this._cubeUps=[new O(0,1,0),new O(0,1,0),new O(0,1,0),new O(0,1,0),new O(0,0,1),new O(0,0,-1)]}updateMatrices(t,e=0){let n=this.camera,s=this.matrix,r=t.distance||n.far;r!==n.far&&(n.far=r,n.updateProjectionMatrix()),Or.setFromMatrixPosition(t.matrixWorld),n.position.copy(Or),kc.copy(n.position),kc.add(this._cubeDirections[e]),n.up.copy(this._cubeUps[e]),n.lookAt(kc),n.updateMatrixWorld(),s.makeTranslation(-Or.x,-Or.y,-Or.z),ff.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse),this._frustum.setFromProjectionMatrix(ff)}},rs=class extends uo{constructor(t,e,n=0,s=2){super(t,e),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=s,this.shadow=new Rl}get power(){return this.intensity*4*Math.PI}set power(t){this.intensity=t/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.decay=t.decay,this.shadow=t.shadow.clone(),this}},Cl=class extends Ia{constructor(){super(new _a(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},La=class extends uo{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Tn.DEFAULT_UP),this.updateMatrix(),this.target=new Tn,this.shadow=new Cl}dispose(){this.shadow.dispose()}copy(t){return super.copy(t),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}};var fo=class extends je{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Hl="\\[\\]\\.:\\/",Bx=new RegExp("["+Hl+"]","g"),Gl="[^"+Hl+"]",zx="[^"+Hl.replace("\\.","")+"]",kx=/((?:WC+[\/:])*)/.source.replace("WC",Gl),Hx=/(WCOD+)?/.source.replace("WCOD",zx),Gx=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Gl),Vx=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Gl),Wx=new RegExp("^"+kx+Hx+Gx+Vx+"$"),Xx=["material","materials","bones","map"],Pl=class{constructor(t,e,n){let s=n||Je.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,s)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},Je=class i{constructor(t,e,n){this.path=e,this.parsedPath=n||i.parseTrackName(e),this.node=i.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new i.Composite(t,e,n):new i(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(Bx,"")}static parseTrackName(t){let e=Wx.exec(t);if(e===null)throw new Error("PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);Xx.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let c=n(o.children);if(c)return c}return null},s=n(t.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)t[e++]=n[s]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,s=e.propertyName,r=e.propertyIndex;if(t||(t=i.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let l=e.objectIndex;switch(n){case"materials":if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let h=0;h<t.length;h++)if(t[h].name===l){l=h;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(l!==void 0){if(t[l]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[l]}}let a=t[s];if(a===void 0){let l=e.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+l+"."+s+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.needsUpdate!==void 0?o=this.Versioning.NeedsUpdate:t.matrixWorldNeedsUpdate!==void 0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!t.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Je.Composite=Pl;Je.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Je.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Je.prototype.GetterByBindingType=[Je.prototype._getValue_direct,Je.prototype._getValue_array,Je.prototype._getValue_arrayElement,Je.prototype._getValue_toArray];Je.prototype.SetterByBindingTypeAndVersioning=[[Je.prototype._setValue_direct,Je.prototype._setValue_direct_setNeedsUpdate,Je.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_array,Je.prototype._setValue_array_setNeedsUpdate,Je.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_arrayElement,Je.prototype._setValue_arrayElement_setNeedsUpdate,Je.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Je.prototype._setValue_fromArray,Je.prototype._setValue_fromArray_setNeedsUpdate,Je.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var $x=new Float32Array(1);var Ua=class{constructor(t,e,n=0,s=1/0){this.ray=new Zr(t,e),this.near=n,this.far=s,this.camera=null,this.layers=new $r,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(t,e){this.ray.set(t,e)}setFromCamera(t,e){e.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(e.matrixWorld),this.ray.direction.set(t.x,t.y,.5).unproject(e).sub(this.ray.origin).normalize(),this.camera=e):e.isOrthographicCamera?(this.ray.origin.set(t.x,t.y,(e.near+e.far)/(e.near-e.far)).unproject(e),this.ray.direction.set(0,0,-1).transformDirection(e.matrixWorld),this.camera=e):console.error("THREE.Raycaster: Unsupported camera type: "+e.type)}intersectObject(t,e=!0,n=[]){return Il(t,this,n,e),n.sort(df),n}intersectObjects(t,e=!0,n=[]){for(let s=0,r=t.length;s<r;s++)Il(t[s],this,n,e);return n.sort(df),n}};function df(i,t){return i.distance-t.distance}function Il(i,t,e,n){if(i.layers.test(t.layers)&&i.raycast(t,e),n===!0){let s=i.children;for(let r=0,a=s.length;r<a;r++)Il(s[r],t,e,!0)}}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"160"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="160");function os(i,t=!1){let e=i[0].index!==null,n=new Set(Object.keys(i[0].attributes)),s=new Set(Object.keys(i[0].morphAttributes)),r={},a={},o=i[0].morphTargetsRelative,c=new je,l=0;for(let h=0;h<i.length;++h){let f=i[h],d=0;if(e!==(f.index!==null))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". All geometries must have compatible attributes; make sure index attribute exists among all geometries, or in none of them."),null;for(let m in f.attributes){if(!n.has(m))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+'. All geometries must have compatible attributes; make sure "'+m+'" attribute exists among all geometries, or in none of them.'),null;r[m]===void 0&&(r[m]=[]),r[m].push(f.attributes[m]),d++}if(d!==n.size)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". Make sure all geometries have the same number of attributes."),null;if(o!==f.morphTargetsRelative)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". .morphTargetsRelative must be consistent throughout all geometries."),null;for(let m in f.morphAttributes){if(!s.has(m))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+".  .morphAttributes must be consistent throughout all geometries."),null;a[m]===void 0&&(a[m]=[]),a[m].push(f.morphAttributes[m])}if(t){let m;if(e)m=f.index.count;else if(f.attributes.position!==void 0)m=f.attributes.position.count;else return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+h+". The geometry must have either an index or a position attribute"),null;c.addGroup(l,m,h),l+=m}}if(e){let h=0,f=[];for(let d=0;d<i.length;++d){let m=i[d].index;for(let x=0;x<m.count;++x)f.push(m.getX(x)+h);h+=i[d].attributes.position.count}c.setIndex(f)}for(let h in r){let f=zf(r[h]);if(!f)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+h+" attribute."),null;c.setAttribute(h,f)}for(let h in a){let f=a[h][0].length;if(f===0)break;c.morphAttributes=c.morphAttributes||{},c.morphAttributes[h]=[];for(let d=0;d<f;++d){let m=[];for(let S=0;S<a[h].length;++S)m.push(a[h][S][d]);let x=zf(m);if(!x)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+h+" morphAttribute."),null;c.morphAttributes[h].push(x)}}return c}function zf(i){let t,e,n,s=-1,r=0;for(let l=0;l<i.length;++l){let h=i[l];if(h.isInterleavedBufferAttribute)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. InterleavedBufferAttributes are not supported."),null;if(t===void 0&&(t=h.array.constructor),t!==h.array.constructor)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.array must be of consistent array types across matching attributes."),null;if(e===void 0&&(e=h.itemSize),e!==h.itemSize)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.itemSize must be consistent across matching attributes."),null;if(n===void 0&&(n=h.normalized),n!==h.normalized)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.normalized must be consistent across matching attributes."),null;if(s===-1&&(s=h.gpuType),s!==h.gpuType)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.gpuType must be consistent across matching attributes."),null;r+=h.array.length}let a=new t(r),o=0;for(let l=0;l<i.length;++l)a.set(i[l].array,o),o+=i[l].array.length;let c=new yn(a,e,n);return s!==void 0&&(c.gpuType=s),c}var xr=class i extends De{constructor(){let t=i.SkyShader,e=new Mn({name:t.name,uniforms:Bl.clone(t.uniforms),vertexShader:t.vertexShader,fragmentShader:t.fragmentShader,side:wn,depthWrite:!1});super(new Le(1,1,1),e),this.isSky=!0}};xr.SkyShader={name:"SkyShader",uniforms:{turbidity:{value:2},rayleigh:{value:1},mieCoefficient:{value:.005},mieDirectionalG:{value:.8},sunPosition:{value:new O},up:{value:new O(0,1,0)}},vertexShader:`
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

		}`};var vr={gate:[[55,4],[10,2.5,-4]],hall:[[-13.4,-11.2],[-28,2.3,-12]],hearth:[[-16.4,-14.6],[-19.6,.5,-12]],seat:[[-23.2,-12],[-28,2.1,-12]],chamber:[[-4.6,-18.2],[3.2,.9,-21.6]],kitchen:[[-20.6,14.6],[-27,1.1,13.6]],stables:[[10,12.5],[6,1.6,23]],wall:[[60,-44],[19300,950,10400]],sands:[[-50,44],[-2600,-52,3600]]},as=[228,17],Ba=48.9,Hi=32e3;function qx(i){return function(){i|=0,i=i+1831565813|0;let t=Math.imul(i^i>>>15,1|i);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296}}var Ds=(i,t,e)=>{let n=Math.max(0,Math.min(1,(e-i)/(t-i)));return n*n*(3-2*n)},Bn=(i,t,e)=>Math.max(t,Math.min(e,i));async function av(i,t){let e=!!t.cy,n=u=>e?u[1]:u[0],s=Math.min(screen.width,screen.height)<=600,r=matchMedia("(pointer: coarse)").matches,a=matchMedia("(prefers-reduced-motion: reduce)").matches,o=qx(1237),c=u=>new URL(u,document.baseURI).href,l=document.createElement("canvas");l.className="ll-canvas",l.tabIndex=0,l.setAttribute("role","img"),l.setAttribute("aria-label",n(t.ui.canvas)),i.appendChild(l);let h;try{h=new Kr({canvas:l,antialias:!s,powerPreference:"high-performance",logarithmicDepthBuffer:!0})}catch{i.classList.add("fail"),l.remove();return}let f=Math.min(devicePixelRatio||1,s?1.6:2),d=s?Math.min(f,1.25):f;h.setPixelRatio(d),h.outputColorSpace=nn,h.toneMapping=Ul,h.toneMappingExposure=.62,h.shadowMap.enabled=!0,h.shadowMap.type=Ll;let m=Math.min(8,h.capabilities.getMaxAnisotropy()),x={grass:s?2600:9e3,fireShadow:!s,shadow:s?1024:2048},S=s?"-m":"",_=new Ca,g=(u,p)=>new Promise((y,v)=>_.load(c(u),b=>{p&&(b.colorSpace=nn),b.anisotropy=m,y(b)},void 0,v)),A=u=>new Promise((p,y)=>{let v=new Image;v.onload=()=>p(v),v.onerror=y,v.src=c(u)}),M;try{M=await Promise.all([A("llys-h.png"),g(`llys-n${S}.webp`),g(`llys-c${S}.webp`,!0),g(`stone${S}.webp`,!0),g(`stone-n${S}.webp`)])}catch{i.classList.add("fail"),l.remove();return}let[N,W,F,z,K]=M,w=N.width,U=document.createElement("canvas");U.width=U.height=w;let $=U.getContext("2d",{willReadFrequently:!0});$.drawImage(N,0,0);let ot=$.getImageData(0,0,w,w).data,yt=new Float32Array(w*w);for(let u=0;u<w*w;u++)yt[u]=(ot[u*4]*256+ot[u*4+1])/20-50;function X(u,p){let y=Bn((u+Hi)/(2*Hi)*w-.5,0,w-1.001),v=Bn((p+Hi)/(2*Hi)*w-.5,0,w-1.001),b=Math.floor(y),T=Math.floor(v),D=y-b,L=v-T,I=T*w+b;return yt[I]*(1-D)*(1-L)+yt[I+1]*D*(1-L)+yt[I+w]*(1-D)*L+yt[I+w+1]*D*L}let j=u=>u*u/(2*6371e3*1.15);function tt(u,p){let y=Math.hypot(u,p),b=(.6*Math.sin(u*.031+1.3)*Math.cos(p*.027)+.35*Math.sin(u*.07+p*.05)+.15*Math.sin(u*.19-p*.13))*Ds(48,110,Math.max(Math.abs(u)*1.25,Math.abs(p)*1.6)),T=Ds(220,760,y);return b*(1-T)+(X(u,p)-Ba)*T-j(y)}let nt=new jr,ft=new fe(9676733);nt.fog=new va(ft,21e-6);let it=new En(s?68:60,1,.1,8e4);it.rotation.order="YXZ";let ct=u=>{let p=document.createElement("canvas");return p.width=p.height=u,[p,p.getContext("2d")]};function lt(u,p,y=!0){let v=new Ma(u);return v.wrapS=v.wrapT=ws,v.anisotropy=m,y&&(v.colorSpace=nn),p&&v.repeat.set(p[0],p[1]),v}function Dt(u,p=2){let y=u.width,v=u.getContext("2d").getImageData(0,0,y,y).data,[b,T]=ct(y),D=T.createImageData(y,y),L=D.data,I=(B,H)=>v[((H+y)%y*y+(B+y)%y)*4]/255;for(let B=0;B<y;B++)for(let H=0;H<y;H++){let G=(I(H+1,B)-I(H-1,B))*p,J=(I(H,B+1)-I(H,B-1))*p,mt=Math.hypot(G,J,1),dt=(B*y+H)*4;L[dt]=(-G/mt*.5+.5)*255,L[dt+1]=(J/mt*.5+.5)*255,L[dt+2]=(1/mt*.5+.5)*255,L[dt+3]=255}return T.putImageData(D,0,0),lt(b,null,!1)}let st=(u,p,y,v,b,T,D,L)=>{for(let I=0;I<y;I++){u.fillStyle=`rgba(${v},${b+o()*(T-b)})`;let B=D+o()*(L-D);u.fillRect(o()*p,o()*p,B,B)}},ut=(u,p,y,v,b,T,D)=>{for(let L=0;L<y;L++){let I=o()*p,B=o()*p,H=T+o()*(D-T);for(let G of[-p,0,p])for(let J of[-p,0,p]){let mt=u.createRadialGradient(I+G,B+J,0,I+G,B+J,H);mt.addColorStop(0,`rgba(${v},${b})`),mt.addColorStop(1,`rgba(${v},0)`),u.fillStyle=mt,u.fillRect(I+G-H,B+J-H,2*H,2*H)}}},[Nt,Ot]=ct(512);Ot.fillStyle="#e8e2d4",Ot.fillRect(0,0,512,512),ut(Ot,512,60,"214,205,186",.35,30,120),ut(Ot,512,40,"246,243,236",.5,20,90),ut(Ot,512,14,"180,178,160",.12,40,140),st(Ot,512,5e3,"120,110,95",.02,.1,1,3);for(let u=0;u<70;u++){Ot.strokeStyle=`rgba(150,140,120,${.03+o()*.05})`,Ot.lineWidth=1+o()*3;let p=o()*512,y=o()*512;Ot.beginPath(),Ot.moveTo(p,y),Ot.lineTo(p+(o()-.5)*6,y+40+o()*90),Ot.stroke()}let Bt=lt(Nt),[se,Jt]=ct(256);Jt.drawImage(Nt,0,0,256,256),Jt.strokeStyle="rgba(150,48,30,.85)",Jt.lineWidth=2.2;for(let u=0;u<4;u++){Jt.beginPath(),Jt.moveTo(0,u*64+1),Jt.lineTo(256,u*64+1),Jt.stroke();for(let p=0;p<3;p++){let y=p*96+u%2*48;Jt.beginPath(),Jt.moveTo(y,u*64),Jt.lineTo(y,u*64+64),Jt.stroke()}}let Vt=lt(se),[ce,k]=ct(512),[Tt,rt]=ct(512);k.fillStyle="#6d5a3e",k.fillRect(0,0,512,512),rt.fillStyle="#555",rt.fillRect(0,0,512,512);for(let u=0;u<9e3;u++){let p=o()*512,y=o()*512,v=18+o()*34,b=.6+o()*1.6,T=o(),D=T<.45?[118+o()*40,100+o()*30,70+o()*20]:T<.85?[150+o()*50,122+o()*35,72+o()*25]:[110,108,100];for(let L of[-512,0,512])for(let I of[-512,0,512]){k.strokeStyle=`rgba(${D[0]|0},${D[1]|0},${D[2]|0},.75)`,k.lineWidth=b,k.beginPath(),k.moveTo(p+L,y+I),k.lineTo(p+L+(o()-.5)*3,y+I+v),k.stroke();let B=110+T*120;rt.strokeStyle=`rgba(${B},${B},${B},.7)`,rt.lineWidth=b,rt.beginPath(),rt.moveTo(p+L,y+I),rt.lineTo(p+L+(o()-.5)*3,y+I+v),rt.stroke()}}for(let u=0;u<512;u+=64){let p=k.createLinearGradient(0,u,0,u+64);p.addColorStop(0,"rgba(30,22,12,.0)"),p.addColorStop(.85,"rgba(30,22,12,.12)"),p.addColorStop(1,"rgba(30,22,12,.4)"),k.fillStyle=p,k.fillRect(0,u,512,64);let y=rt.createLinearGradient(0,u,0,u+64);y.addColorStop(0,"rgba(255,255,255,.15)"),y.addColorStop(1,"rgba(0,0,0,.45)"),rt.fillStyle=y,rt.fillRect(0,u,512,64)}ut(k,512,16,"70,72,60",.25,30,90);let bt=lt(ce),ht=Dt(Tt,3),[Yt,It]=ct(256);It.fillStyle="#2a2119",It.fillRect(0,0,256,256);for(let u=0;u<2500;u++){let p=30+o()*45;It.strokeStyle=`rgba(${p+10},${p},${p-8},.6)`,It.lineWidth=.5+o();let y=o()*256,v=o()*256;It.beginPath(),It.moveTo(y,v),It.lineTo(y+(o()-.5)*2,v+10+o()*16),It.stroke()}let C=lt(Yt),[E,Y]=ct(512),[vt,gt]=ct(512);Y.fillStyle="#6a5440",Y.fillRect(0,0,512,512),gt.fillStyle="#808080",gt.fillRect(0,0,512,512);for(let u=0;u<700;u++){let p=o()*512,y=o()<.2?50:25,v=.08+o()*.25,b=.5+o()*2.5,T=(o()-.5)*16;Y.strokeStyle=`rgba(${y+20},${y+8},${y-5},${v})`,gt.strokeStyle=`rgba(40,40,40,${v})`,Y.lineWidth=gt.lineWidth=b;for(let D of[Y,gt])for(let L of[-512,0,512])D.beginPath(),D.moveTo(0,p+L),D.bezierCurveTo(170,p+L+T,340,p+L-T,512,p+L),D.stroke()}ut(Y,512,20,"140,118,92",.18,20,80),ut(Y,512,12,"40,30,22",.2,10,50);for(let u=0;u<26;u++){let p=o()*512,y=o()*512;Y.fillStyle="rgba(35,25,15,.5)",Y.beginPath(),Y.ellipse(p,y,5+o()*6,2+o()*3,0,0,7),Y.fill()}let _t=lt(E),Ht=Dt(vt,1.5),[Lt,At]=ct(256);At.fillStyle="#e6dfcf",At.fillRect(0,0,256,256),At.fillStyle="#93331f";for(let u=-1;u<5;u++){let p=u*64;At.beginPath(),At.moveTo(0,p),At.lineTo(128,p+40),At.lineTo(256,p),At.lineTo(256,p+32),At.lineTo(128,p+72),At.lineTo(0,p+32),At.closePath(),At.fill()}At.globalAlpha=.25,At.drawImage(E,0,0,256,256),At.globalAlpha=1,st(At,256,900,"60,40,30",.03,.12,1,3);let ee=lt(Lt),[pe,pt]=ct(512);pt.fillStyle="#4e3f2e",pt.fillRect(0,0,512,512),ut(pt,512,50,"70,58,42",.5,20,70),ut(pt,512,30,"38,30,22",.45,15,60);for(let u=0;u<2600;u++){let p=o()*512,y=o()*512,v=o()*Math.PI,b=14+o()*30,T=o();pt.strokeStyle=T<.6?`rgba(${150+o()*40},${140+o()*30},${70+o()*20},.75)`:`rgba(${90+o()*30},${110+o()*30},50,.7)`,pt.lineWidth=.8+o()*1.4,pt.beginPath(),pt.moveTo(p,y),pt.lineTo(p+Math.cos(v)*b,y+Math.sin(v)*b),pt.stroke()}let Pe=lt(pe),[Ee,qt]=ct(512);qt.fillStyle="#58693c",qt.fillRect(0,0,512,512),ut(qt,512,40,"90,104,58",.45,20,80),ut(qt,512,30,"66,80,42",.4,20,70),ut(qt,512,10,"120,120,60",.25,30,90);for(let u=0;u<16e3;u++){let p=o()*512,y=o()*512,v=o();qt.strokeStyle=v<.5?`rgba(${76+o()*44},${96+o()*40},${42+o()*20},.55)`:v<.9?`rgba(${40+o()*30},${60+o()*30},20,.5)`:`rgba(${150+o()*40},${150+o()*30},90,.5)`,qt.lineWidth=.7+o(),qt.beginPath(),qt.moveTo(p,y),qt.lineTo(p+(o()-.5)*5,y-4-o()*8),qt.stroke()}let Kt=lt(Ee),[zt,ae]=ct(256);ae.fillStyle="#6b5a44",ae.fillRect(0,0,256,256),ut(ae,256,40,"92,78,58",.5,10,40),ut(ae,256,20,"60,50,38",.5,10,30),st(ae,256,3e3,"150,140,120",.1,.4,1,3),st(ae,256,1500,"40,32,24",.1,.4,1,2);let Ue=lt(zt),[qe,Qt]=ct(512),wt=160,V=u=>(u+wt/2)/wt*512;Qt.fillStyle="#000",Qt.fillRect(0,0,512,512),Qt.lineCap="round",Qt.lineJoin="round",Qt.strokeStyle="rgba(255,255,255,.9)";let Rt=(u,p)=>{Qt.lineWidth=p/wt*512,Qt.beginPath(),u.forEach(([y,v],b)=>b?Qt.lineTo(V(y),V(v)):Qt.moveTo(V(y),V(v))),Qt.stroke()};Rt([[75,6],[44,1],[20,2],[0,-2],[-14.5,-5.5]],4.2),Rt([[0,-2],[-4,-15.5]],2.6),Rt([[20,2],[10,14],[8,19.5]],3.2),Rt([[0,-2],[-12,8],[-18.5,13.5]],2.8),Rt([[20,2],[22,-15.5]],3),Rt([[20,2],[30,11]],2),Rt([[8,2.5],[8,2.5]],7);for(let[u,p,y]of[[42,1,7],[-14.5,-5,4],[-14.5,-18.5,3.5],[8,19,6],[-18,14,4],[22,-15,5]]){let v=Qt.createRadialGradient(V(u),V(p),0,V(u),V(p),y/wt*512);v.addColorStop(0,"rgba(255,255,255,.85)"),v.addColorStop(1,"rgba(255,255,255,0)"),Qt.fillStyle=v,Qt.fillRect(0,0,512,512)}let Ut=Qt.getImageData(0,0,512,512).data,re=(u,p)=>{let y=Bn(Math.round(V(u)),0,511),v=Bn(Math.round(V(p)),0,511);return Ut[(v*512+y)*4]/255},jt=lt(qe,null,!1);jt.wrapS=jt.wrapT=Un,jt.flipY=!1;function Fe(u,p,y,v){let[b,T]=ct(256);T.fillStyle=u,T.fillRect(0,0,256,256);for(let D=0;D<4;D++)for(let L=0;L<4;L++){let I=32+L*64,B=32+D*64;T.fillStyle=p,T.beginPath(),T.moveTo(I,B-26),T.lineTo(I+26,B),T.lineTo(I,B+26),T.lineTo(I-26,B),T.closePath(),T.fill(),T.fillStyle=u,T.beginPath(),T.moveTo(I,B-20),T.lineTo(I+20,B),T.lineTo(I,B+20),T.lineTo(I-20,B),T.closePath(),T.fill(),T.fillStyle=y,v==="cross"?(T.fillRect(I-3,B-12,6,24),T.fillRect(I-12,B-3,24,6)):(T.beginPath(),T.arc(I,B,8,0,7),T.fill(),T.fillStyle=p,T.beginPath(),T.arc(I,B,3.5,0,7),T.fill())}for(let D=0;D<2600;D++)T.fillStyle=`rgba(0,0,0,${o()*.08})`,T.fillRect(o()*256,o()*256,1,3);return lt(b)}let Be=Fe("#7d1d1a","#c9962e","#2f5a3a","cross"),sn=Fe("#2c4a35","#c9962e","#8e2a20","ring"),[_n,Ie]=ct(128);Ie.fillStyle="#d8d1c0",Ie.fillRect(0,0,128,128);for(let u=0;u<128;u+=2)Ie.fillStyle="rgba(160,150,130,.12)",Ie.fillRect(u,0,1,128),Ie.fillRect(0,u,128,1);ut(Ie,128,6,"200,190,170",.25,10,30);let fn=lt(_n),[Vn,cs]=ct(512);function za(u,p,y,v,b,T){u.save(),u.translate(p,y),u.scale(v,v),u.fillStyle=b,u.strokeStyle=b,u.lineCap="round",u.lineJoin="round",u.beginPath(),u.moveTo(-34,-6),u.bezierCurveTo(-30,-16,10,-16,20,-12),u.bezierCurveTo(26,-10,28,-2,24,6),u.bezierCurveTo(10,10,-20,10,-32,6),u.closePath(),u.fill(),u.beginPath(),u.arc(24,-18,11,0,7),u.fill(),u.beginPath();for(let D=0;D<18;D++){let L=D%2?12:17,I=D/18*Math.PI*2;u.lineTo(24+Math.cos(I)*L,-18+Math.sin(I)*L)}u.closePath(),u.fill(),u.lineWidth=6,[[-26,4,-32,26],[-16,6,-14,26],[10,6,8,26],[20,2,34,6]].forEach(([D,L,I,B])=>{u.beginPath(),u.moveTo(D,L),u.lineTo(I,B),u.stroke()}),u.lineWidth=4,u.beginPath(),u.moveTo(-33,-4),u.bezierCurveTo(-52,-10,-46,-40,-30,-36),u.stroke(),u.beginPath(),u.moveTo(-30,-36),u.lineTo(-20,-44),u.lineTo(-24,-30),u.closePath(),u.fill(),u.fillStyle=T,u.beginPath(),u.arc(20,-20,2.4,0,7),u.arc(28,-20,2.4,0,7),u.fill(),u.fillRect(19,-12,10,2),u.restore()}let Si="#d4a22a",ls="#a51f1b";[[0,0,Si,ls],[256,0,ls,Si],[0,256,ls,Si],[256,256,Si,ls]].forEach(([u,p,y,v])=>{cs.fillStyle=y,cs.fillRect(u,p,256,256),za(cs,u+128,p+140,2.9,v,y)}),st(cs,512,4e3,"0,0,0",.02,.08,1,3);let Ns=lt(Vn),bi=1800,[po,He]=ct(1024),Wn=u=>(u+bi/2)/bi*1024,mo=[];{let p=bi/14,y=[];for(let b=0;b<15;b++){y.push([]);for(let T=0;T<15;T++)y[b].push([-bi/2+b*p+(b&&b<14?(o()-.5)*p*.5:0),-bi/2+T*p+(T&&T<14?(o()-.5)*p*.5:0)])}He.fillStyle="#5b7a36",He.fillRect(0,0,1024,1024);let v=[["#587a34",0],["#62843a",0],["#4f6f2e",0],["#a39a52",1],["#b4a65c",1],["#8c9248",1],["#7b8a44",2],["#7a6648",3]];for(let b=0;b<14;b++)for(let T=0;T<14;T++){let D=[y[b][T],y[b+1][T],y[b+1][T+1],y[b][T+1]],L=D.reduce((G,J)=>G+J[0],0)/4,I=D.reduce((G,J)=>G+J[1],0)/4;if(Math.hypot(L,I)<110)continue;let[B,H]=v[Math.floor(o()*v.length)];if(He.save(),He.beginPath(),D.forEach(([G,J],mt)=>mt?He.lineTo(Wn(G),Wn(J)):He.moveTo(Wn(G),Wn(J))),He.closePath(),He.clip(),He.fillStyle=B,He.fillRect(0,0,1024,1024),H===1||H===3){let G=Math.atan2(D[1][1]-D[0][1],D[1][0]-D[0][0])+(o()<.5?0:Math.PI/2);He.translate(Wn(L),Wn(I)),He.rotate(G);for(let J=-40;J<40;J++)He.fillStyle=`rgba(${o()<.5?"255,240,200":"40,50,20"},${.04+o()*.1})`,He.fillRect(-200,J*5.7,400,5.7*(.5+o()*.5))}He.restore(),He.strokeStyle="rgba(48,58,30,.9)",He.lineWidth=2.2,He.beginPath(),D.forEach(([G,J],mt)=>mt?He.lineTo(Wn(G),Wn(J)):He.moveTo(Wn(G),Wn(J))),He.closePath(),He.stroke(),mo.push(D)}ut(He,1024,70,"120,110,70",.08,20,80),ut(He,1024,60,"30,50,20",.08,20,70)}let P=lt(po,null);P.wrapS=P.wrapT=Un,P.flipY=!1;let[Z,Q]=ct(128);Q.fillStyle="#cfc6b2",Q.fillRect(0,0,128,128);for(let u=0;u<900;u++){let p=o()*128,y=o()*128,v=1.5+o()*3,b=o();Q.strokeStyle=b<.5?"rgba(255,250,236,.55)":"rgba(120,108,88,.45)",Q.lineWidth=.8+o(),Q.beginPath(),Q.arc(p,y,v,o()*6,o()*6+3.5),Q.stroke()}let et=lt(Z),q=u=>new ii(Object.assign({roughness:.9,vertexColors:!0},u)),R={stone:q({map:z,normalMap:K,normalScale:new Mt(1.1,1.1),roughness:.95}),lime:q({map:Bt,normalMap:K,normalScale:new Mt(.45,.45),roughness:.93}),ash:q({map:Vt,normalMap:K,normalScale:new Mt(.25,.25)}),thatch:q({map:bt,normalMap:ht,normalScale:new Mt(1.4,1.4),roughness:1}),soot:q({map:C,roughness:1}),oak:q({map:_t,normalMap:Ht,roughness:.8}),chev:q({map:ee,normalMap:Ht,normalScale:new Mt(.4,.4),roughness:.75}),floor:q({map:Pe,roughness:1}),linen:q({map:fn,roughness:.95}),hangR:q({map:Be,roughness:.95,side:ln}),hangG:q({map:sn,roughness:.95,side:ln}),arms:q({map:Ns,roughness:.9,side:ln}),red:q({color:9052186,roughness:.9}),green:q({color:3034419,roughness:.9}),iron:q({color:2828840,roughness:.55,metalness:.7}),gold:q({color:13146666,roughness:.35,metalness:.85}),clay:q({color:10185285,roughness:.8}),glaze:q({color:7305781,roughness:.35}),horn:q({color:10519631,roughness:.45}),straw:q({map:bt,color:14205066,roughness:1}),wattle:q({map:_t,color:10127986,roughness:1}),daub:q({map:Bt,color:13352870,normalMap:K,normalScale:new Mt(.3,.3)}),bread:q({color:11039802,roughness:.9}),turf:q({map:Kt,color:12108954,roughness:1}),cloth:q({map:fn,roughness:.95,side:ln}),skin:q({color:13145978,roughness:.62}),coat:q({roughness:.72}),wool:q({map:et,roughness:1})},Wt=Object.values(R);R.stone.map.wrapS=R.stone.map.wrapT=ws,K.wrapS=K.wrapT=ws;let te=new Map,ie=[],me=(u,p,y=0)=>ie.find(v=>u>v[0]-y&&u<v[2]+y&&p>v[1]-y&&p<v[3]+y),ue=(u,p,y)=>{let v=u[2]-u[0]>=u[3]-u[1],b=v?(u[3]-u[1])/2:(u[2]-u[0])/2,T=Math.abs(v?y-(u[1]+u[3])/2:p-(u[0]+u[2])/2);return u[4]+(u[5]-u[4])*(1-T/b)};function ge(u,p,y,v,b,T){let D=1,L=u+v*.3,I=p+b*.3,B=y+T*.3,H=me(L,B);if(H&&I<ue(H,L,B)-.2){D*=1-.62*Ds(1.6,H[5],p);let G=Math.min(u-H[0],H[2]-u,y-H[1],H[3]-y);D*=.78+.22*Ds(0,1.6,G),D*=.86+.14*Ds(0,.8,p)}else b<.5&&(D*=.74+.26*Ds(0,1.1,p));return D}let Oe=null;function St(u,p,y,v,b){Oe&&(v=!0),y&&u.applyMatrix4(y),u.index&&(u=u.toNonIndexed()),u.attributes.normal||u.computeVertexNormals(),u.attributes.uv||u.setAttribute("uv",new de(new Float32Array(u.attributes.position.count*2),2));let T=u.attributes.position,D=u.attributes.normal,L=new Float32Array(T.count*3);for(let B=0;B<T.count;B++){let H=v?1:ge(T.getX(B),T.getY(B),T.getZ(B),D.getX(B),D.getY(B),D.getZ(B));L[B*3]=H*(b?b.r:1),L[B*3+1]=H*(b?b.g:1),L[B*3+2]=H*(b?b.b:1)}u.setAttribute("color",new de(L,3));for(let B of Object.keys(u.attributes))["position","normal","uv","color"].includes(B)||u.deleteAttribute(B);u.clearGroups();let I=Oe||te;I.has(p)||I.set(p,[]),I.get(p).push(u)}let Ft=(u,p,y,v=0,b=0,T=0,D=1)=>new Ne().compose(new O(u,p,y),new Gn().setFromEuler(new ss(b,v,T,"YXZ")),new O(D,D,D));function Zt(u,p,y,v,b,T,D,L=0,I=2,B=1){let H=new Le(u,p,y,1,B,1),G=H.attributes.uv,J=[[y,p],[y,p],[u,y],[u,y],[u,p],[u,p]],mt=G.count/6;for(let dt=0;dt<6;dt++)for(let Xt=0;Xt<mt;Xt++){let xt=dt*mt+Xt;G.setXY(xt,G.getX(xt)*J[dt][0]/I,G.getY(xt)*J[dt][1]/I)}St(H,v,Ft(b,T,D,L))}function Ce(u,p,y,v,b,T,D,L=8,I=0,B=0,H=0,G=1){let J=new tn(u,p,y,L,1),mt=J.attributes.uv;for(let dt=0;dt<mt.count;dt++)mt.setXY(dt,mt.getX(dt)*Math.PI*(u+p)/G,mt.getY(dt)*y/G);St(J,v,Ft(b,T,D,B,I,H))}function Me(u){let p=u.index?u.toNonIndexed():u,y=[],v=u.groups.length?u.groups:[{start:0,count:p.attributes.position.count,materialIndex:0}];for(let b of v){let T=new je;for(let D of["position","normal","uv"]){let L=p.attributes[D];L&&T.setAttribute(D,new de(L.array.slice(b.start*L.itemSize,(b.start+b.count)*L.itemSize),L.itemSize))}y[b.materialIndex]=y[b.materialIndex]?os([y[b.materialIndex],T]):T}return y}let Xn=[],Ae=[],An=(u,p,y,v,b=0)=>{let T=Math.cos(b),D=Math.sin(b),L=[[-y/2,-v/2],[y/2,-v/2],[y/2,v/2],[-y/2,v/2]].map(([I,B])=>[u+I*T+B*D,p-I*D+B*T]);for(let I=0;I<4;I++)Xn.push([...L[I],...L[(I+1)%4],.05])};function yr(u,p,y){let v=new ni;u.forEach(([L,I],B)=>B?v.lineTo(L,I):v.moveTo(L,I)),v.closePath();for(let L of p){let I=new As,B=L.at-L.w/2,H=L.at+L.w/2,G=L.y+L.h;I.moveTo(B,L.y),I.lineTo(H,L.y),L.arch?(I.lineTo(H,G-L.w/2),I.absarc(L.at,G-L.w/2,L.w/2,0,Math.PI,!1)):(I.lineTo(H,G),I.lineTo(B,G)),I.closePath(),v.holes.push(I)}let b=new zi(v,{depth:y,bevelEnabled:!1,curveSegments:12});b.translate(0,0,-y/2);let[T,D]=Me(b);for(let L of[T,D])if(L){let I=L.attributes.uv;for(let B=0;B<I.count;B++)I.setXY(B,I.getX(B)/2.2,I.getY(B)/2.2)}return[T,D]}function si(u,p,y,v,b,T,D,L=[],I=null,B=R.ash){let H=Math.hypot(y-u,v-p),G=-Math.atan2(v-p,y-u),J=Ft(u,0,p,G),mt=(at,Ct,kt=0,ne=0,$t=0)=>{at&&St(at,Ct,J.clone().multiply(Ft(kt,ne,$t)))},dt=L.filter(at=>!at.y).sort((at,Ct)=>at.at-Ct.at),Xt=L.filter(at=>at.y),xt=Xt.filter(at=>at.y+at.h<=b-.15),Gt=Xt.filter(at=>at.y+at.h>b-.15),be=0,oe=[];for(let at of dt)oe.push([be,at.at-at.w/2]),be=at.at+at.w/2;oe.push([be,H]);for(let[at,Ct]of oe){if(Ct-at<.02)continue;let[kt,ne]=yr([[0,0],[Ct-at,0],[Ct-at,b],[0,b]],xt.filter($t=>$t.at>at&&$t.at<Ct).map($t=>Object.assign({},$t,{at:$t.at-at})),T);if(mt(kt,D,at),mt(ne,B,at),Xn.push([u+(y-u)*at/H,p+(v-p)*at/H,u+(y-u)*Ct/H,p+(v-p)*Ct/H,T/2]),D!==R.stone){let $t=new Le(Ct-at,.42,T+.14);$t.translate((at+Ct)/2,.21,0);let he=$t.attributes.uv,Ge=Math.max(Ct-at,T)/2.2;for(let $e=0;$e<he.count;$e++)he.setXY($e,he.getX($e)*Ge,he.getY($e)*.2);St($t,R.stone,J.clone())}}for(let at of dt){let Ct=at.at-at.w/2,kt=at.at+at.w/2,ne=at.w/2;if(at.arch){let $t=new ni;$t.moveTo(Ct,at.h-ne),$t.absarc(at.at,at.h-ne,ne,Math.PI,0,!0),$t.lineTo(kt,b),$t.lineTo(Ct,b),$t.closePath();let he=new zi($t,{depth:T,bevelEnabled:!1,curveSegments:12});he.translate(0,0,-T/2);let[Ge,$e]=Me(he);for(let Ve of[Ge,$e]){let We=Ve.attributes.uv;for(let On=0;On<We.count;On++)We.setXY(On,We.getX(On)/2.2,We.getY(On)/2.2)}mt(Ge,D),mt($e,B);let rn=new ni;rn.moveTo(Ct-.3,at.h-ne),rn.absarc(at.at,at.h-ne,ne+.3,Math.PI,0,!0),rn.lineTo(kt,at.h-ne),rn.absarc(at.at,at.h-ne,ne,0,Math.PI,!1),rn.closePath();let cn=new zi(rn,{depth:T+.04,bevelEnabled:!1,curveSegments:12});cn.translate(0,0,-T/2-.02);let ye=cn.attributes.uv;for(let Ve=0;Ve<ye.count;Ve++)ye.setXY(Ve,ye.getX(Ve)/1.2,ye.getY(Ve)/1.2);St(cn,D===R.lime?R.ash:R.stone,J.clone())}else{let $t=new Le(at.w+.02,b-at.h,T);$t.translate(at.at,at.h+(b-at.h)/2,0),St($t,D,J.clone());let he=new Le(at.w+.5,.2,T+.06);he.translate(at.at,at.h+.1,0),St(he,R.oak,J.clone())}if(at.leaf!==!1){let $t=at.w-.04,he=at.arch?at.h-ne*.25:at.h,Ge=-1,$e=Ge*-1.3,rn=J.clone().multiply(Ft(Ct+.03,0,Ge*(T/2-.06),$e)),cn=new Le($t,he,.07);cn.translate($t/2,he/2,0),St(cn,R.oak,rn.clone());for(let ye of[.45,he-.5]){let Ve=new Le($t*.8,.06,.09);Ve.translate($t*.4,ye,0),St(Ve,R.iron,rn.clone())}}}for(let at of xt.concat(Gt)){for(let Ct of[-1,1]){let kt=new Le(at.w/2,at.h-at.w/2,.05);kt.translate(-Ct*at.w/4,0,0),St(kt,R.oak,J.clone().multiply(Ft(at.at+Ct*at.w/2,at.y+(at.h-at.w/2)/2,-T/2-.04,-Ct*1.35)))}hs.push({x:u+(y-u)*at.at/H,z:p+(v-p)*at.at/H,y:at.y+at.h/2,w:at.w,h:at.h,nx:-(v-p)/H,nz:(y-u)/H})}for(let at of dt)hs.push({x:u+(y-u)*at.at/H,z:p+(v-p)*at.at/H,y:at.h/2,w:at.w,h:at.h,nx:-(v-p)/H,nz:(y-u)/H,door:!0});if(I){let[at,Ct]=I,[kt,ne]=yr([[0,b],[H,b],[H/2+Ct,at],[H/2-Ct,at]],Gt,T);mt(kt,D),mt(ne,B)}return{L:H,ry:G}}let hs=[];function an(u,p,y,v,b,T,D,L=!1,I=null){let H=v/2+.55,G=y/2+(L?.55:.35),J=.42,mt=b-.55*(T-b)/(v/2),dt=T-mt,Xt=Math.hypot(H,dt),xt=L?Math.max(.4,G-H*.95):G,Gt=D?Ft(u,0,p,Math.PI/2):Ft(u,0,p),be=(Ct,kt,ne,$t,he,Ge)=>{let $e=new je,rn=[Ct,kt,ne],cn=he;new O().subVectors(new O(...kt),new O(...Ct)).cross(new O().subVectors(new O(...ne),new O(...Ct))).dot(Ge)<0&&(rn=[Ct,ne,kt],cn=[he[0],he[2],he[1]]),$e.setAttribute("position",new de(rn.flat(),3)),$e.setAttribute("uv",new de(cn.flat(),2)),$e.computeVertexNormals(),St($e,$t,Gt.clone())};for(let Ct of[1,-1]){let kt=new gn(2,1,10,6),ne=kt.attributes.position,$t=kt.attributes.uv;for(let ye=0;ye<ne.count;ye++){let Ve=ne.getX(ye),We=ne.getY(ye)+.5,On=G+(xt-G)*We,Lh=Ve*On,od=Math.sin(We*Math.PI)*.09*(1-Math.abs(Ve)*.5)+(o()-.5)*.035;ne.setXYZ(ye,Lh,mt+dt*We-od+J/2,Ct*H*(1-We)),$t.setXY(ye,Lh/1.6,We*Xt/1.6)}Ct<0&&kt.index.array.reverse(),kt.computeVertexNormals(),St(kt,R.thatch,Gt.clone());let he=new gn(2,1,1,4),Ge=he.attributes.position,$e=he.attributes.uv;for(let ye=0;ye<Ge.count;ye++){let Ve=Ge.getX(ye),We=Ge.getY(ye)+.5,On=Ve*(G-.1+(xt-G)*We);Ge.setXYZ(ye,On,mt+dt*We-J/2,Ct*(H-.05)*(1-We)),$e.setXY(ye,On,We*Xt)}Ct>0&&he.index.array.reverse(),he.computeVertexNormals(),St(he,R.soot,Gt.clone());let rn=new Le(2*G,J*1.15,.32,6,1,1);rn.translate(0,mt,Ct*(H-.12));let cn=rn.attributes.uv;for(let ye=0;ye<cn.count;ye++)cn.setXY(ye,cn.getX(ye)*G,cn.getY(ye)*.3);St(rn,R.thatch,Gt.clone());for(let ye=-G+.5;ye<G-.3;ye+=.6){let Ve=Math.max(0,(Math.abs(ye)-xt)/(G-xt||1));if(L&&Ve>.98)continue;let We=new Le(.11,.14,Xt*(1-Ve)-.2);We.rotateX(Ct*Math.atan2(dt,H)),We.translate(ye,mt+dt*(1-Ve)/2-J/2-.09,Ct*H*(1-(1-Ve)/2)),St(We,R.oak,Gt.clone())}for(let ye of[.33,.66]){let Ve=new Le(2*(G+(xt-G)*ye)-.4,.2,.2);Ve.translate(0,mt+dt*ye-J/2-.26,Ct*H*(1-ye)),St(Ve,R.oak,Gt.clone())}}if(L)for(let Ct of[-1,1]){let kt=[Ct*G,mt+J/2,-H],ne=[Ct*G,mt+J/2,H],$t=[Ct*xt,T+J/2,0],he=new O(Ct,1,0);be(kt,ne,$t,R.thatch,[[-H/1.6,0],[H/1.6,0],[0,Xt/1.6]],he),be([kt[0]-Ct*.1,mt-J/2,kt[2]+.05],[ne[0]-Ct*.1,mt-J/2,ne[2]-.05],[$t[0],T-J/2,0],R.soot,[[0,0],[H,0],[H/2,Xt]],new O(-Ct,-1,0));let Ge=new Le(.32,J*1.15,2*H);Ge.translate(Ct*(G-.12),mt,0),St(Ge,R.thatch,Gt.clone())}let oe=new tn(.3,.3,2*xt+.3,10,1);oe.rotateZ(Math.PI/2),oe.translate(0,T+J/2-.12,0);let at=oe.attributes.uv;for(let Ct=0;Ct<at.count;Ct++)at.setXY(Ct,at.getX(Ct)*1.3,at.getY(Ct)*xt/.8);if(St(oe,R.thatch,Gt.clone()),!L)for(let Ct of[-1,1]){let kt=new ni;kt.moveTo(-H,mt-J*.6),kt.lineTo(0,T-J*.6+.2),kt.lineTo(H,mt-J*.6),kt.lineTo(H,mt+J*.6),kt.lineTo(0,T+J*.6+.2),kt.lineTo(-H,mt+J*.6),kt.closePath();let ne=new zi(kt,{depth:.3,bevelEnabled:!1});ne.rotateY(Math.PI/2),ne.translate(Ct*G-(Ct>0?.3:0),0,0);let $t=ne.attributes.uv;for(let he=0;he<$t.count;he++)$t.setXY(he,$t.getX(he)/1.6,$t.getY(he)/1.6);St(ne,R.thatch,Gt.clone())}if(I!=null){let Ct=I,kt=D?[u,p+Ct]:[u+Ct,p];Zt(1.3,1,1.3,R.oak,kt[0],T+.45,kt[1],0,1);for(let $t=-1;$t<=1;$t+=2)Zt(1.34,.08,.04,R.soot,kt[0],T+.3+$t*.2,kt[1]+.66,0,1);let ne=new no(1.2,.85,4,1);ne.rotateY(Math.PI/4),ne.translate(kt[0],T+1.35,kt[1]),St(ne,R.thatch)}return{ey:mt,hw:H,hl:G}}function Rn(u){let{cx:p,cz:y,w:v,d:b,h:T,ridge:D,t:L=.9,mat:I=R.lime}=u,B=p-v/2,H=p+v/2,G=y-b/2,J=y+b/2,mt=(at,Ct)=>(u.open||[]).filter(kt=>kt.side===at).map(kt=>Object.assign({arch:!0,y:0},kt,{at:Ct/2+(at==="n"||at==="e"?-kt.at:kt.at)}));u.noRoom||ie.push([B,G,H,J,T,D]);let dt=I===R.lime?R.ash:I,Xt=D-.5,xt=.25;si(B+L/2,J-L/2,H-L/2,J-L/2,T,L,I,mt("s",v-L),null,dt),si(H-L/2,G+L/2,B+L/2,G+L/2,T,L,I,mt("n",v-L),null,dt),si(B+L/2,G+L/2,B+L/2,J-L/2,T,L,I,mt("w",b-L),u.hips?null:[Xt,xt],dt),si(H-L/2,J-L/2,H-L/2,G+L/2,T,L,I,mt("e",b-L),u.hips?null:[Xt,xt],dt);let Gt=new gn(v-L*2+.1,b-L*2+.1);Gt.rotateX(-Math.PI/2),Gt.translate(p,.025,y);let be=Gt.attributes.uv;for(let at=0;at<be.count;at++)be.setXY(at,be.getX(at)*(v-2*L)/3,be.getY(at)*(b-2*L)/3);St(Gt,u.floor||R.floor);let oe=an(p,y,v,b,T,D,!1,u.hips,u.louvre);return{x0:B,x1:H,z0:G,z1:J,t:L,h:T,ridge:D,ix0:B+L,ix1:H-L,iz0:G+L,iz1:J-L,ey:oe.ey}}let us=[[-44,-31],[41,-33],[43,32],[-42,34]];for(let u=0;u<4;u++){let[p,y]=[us[u],us[(u+1)%4]],v=Math.hypot(y[0]-p[0],y[1]-p[1]),b=u===1?[{at:Math.hypot(42.03-41,.45+33),w:3.6,h:2.2,y:0,arch:!1,leaf:!1}]:[];si(p[0],p[1],y[0],y[1],2.2,1.3,R.stone,b);let T=new Le(v,.14,1.45);T.translate(v/2,2.27,0);let D=T.attributes.uv;for(let L=0;L<D.count;L++)D.setXY(L,D.getX(L)*v/2.2,D.getY(L)*.66);b.length||St(T,R.stone,Ft(p[0],0,p[1],-Math.atan2(y[1]-p[1],y[0]-p[0]))),Zt(1.8,2.5,1.8,R.stone,p[0],1.25,p[1],-Math.atan2(y[1]-p[1],y[0]-p[0]),2.2)}let xn=42.03,Gi=.45;Zt(1.6,3.8,1.6,R.stone,xn,1.9,Gi-2.7),Zt(1.6,3.8,1.6,R.stone,xn,1.9,Gi+2.7),an(xn,Gi,7.2,3.6,3.8,5.6,!0);for(let u of[-1,1]){let p=new Le(.08,2.9,1.75);p.translate(0,1.45,u*.88),St(p,R.oak,Ft(xn-.6,0,Gi+u*1.75,u*-1.2))}let Xe=Rn({cx:-20,cz:-12,w:17,d:11,h:3.6,ridge:9.4,louvre:.5,open:[{side:"s",at:5.5,w:1.7,h:3},{side:"n",at:5.5,w:1.7,h:3},{side:"s",at:-4.5,w:.62,h:1.3,y:1.55},{side:"s",at:.5,w:.62,h:1.3,y:1.55},{side:"n",at:-2,w:.62,h:1.3,y:1.55},{side:"w",at:0,w:.7,h:1.6,y:4.3},{side:"e",at:0,w:.62,h:1.4,y:4}]}),Yn=Rn({cx:-1,cz:-20,w:13,d:7.5,h:3.3,ridge:7.8,open:[{side:"s",at:-3.4,w:1.3,h:2.5},{side:"s",at:1.8,w:.6,h:1.2,y:1.4},{side:"s",at:4.6,w:.6,h:1.2,y:1.4},{side:"w",at:0,w:.55,h:1.2,y:1.5}]}),Mr=Rn({cx:-24,cz:14,w:10,d:6.5,h:2.9,ridge:6.6,mat:R.stone,louvre:-1.5,open:[{side:"e",at:-.4,w:1.4,h:2.3},{side:"s",at:1.5,w:.55,h:.9,y:1.4}]}),Nn=Rn({cx:8,cz:24,w:22,d:6.5,h:2.6,ridge:6.2,mat:R.daub,hips:!0,open:[{side:"n",at:-6,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:2,w:2.2,h:2.3,arch:!1,leaf:!1},{side:"n",at:7.5,w:.55,h:.8,y:1.3,arch:!1}]}),ka=Rn({cx:24,cz:-20,w:16,d:8,h:3,ridge:7.6,mat:R.daub,hips:!0,open:[{side:"s",at:0,w:3.2,h:2.9,arch:!1,leaf:!1},{side:"n",at:0,w:3.2,h:2.9,arch:!1,leaf:!1}]});Rn({cx:33,cz:16,w:5.5,d:4,h:2,ridge:4.2,mat:R.daub,hips:!0,open:[{side:"w",at:0,w:1,h:1.5,arch:!1,leaf:!1}]}),Rn({cx:-37.5,cz:-25.5,w:3,d:2.6,h:2.1,ridge:3.8,mat:R.daub,hips:!0,open:[{side:"s",at:0,w:.9,h:1.8,arch:!1}]});for(let u of[Nn,ka]){for(let p=u.x0+.3;p<=u.x1-.2;p+=2.2)for(let y of[u.z0-.02,u.z1+.02])Zt(.22,u.h,.08,R.oak,p,u.h/2,y,0,1);for(let p of[u.z0-.02,u.z1+.02])Zt(u.x1-u.x0,.22,.08,R.oak,(u.x0+u.x1)/2,u.h-.15,p,0,1)}let ve=-12,qn=-19.6,pi=[ve-2.7,ve+2.7],Fn=[-26,-22.4,-18.8,-15.2],Ei=5;for(let u of Fn)for(let p of pi)Ce(.19,.21,Ei,R.chev,u,Ei/2,p,8,0,0,0,.62),Ae.push([u,p,.3]);for(let u of pi)Zt(Fn[3]-Fn[0]+1.2,.3,.3,R.oak,(Fn[0]+Fn[3])/2,Ei+.15,u,0,2);function Vl(u,p,y,v,b,T=.22,D=.26){let L=Math.hypot(y-u,v-p),I=L/2,B=new ni;B.moveTo(-I,b-I-.2),B.lineTo(-I,b-I),B.absarc(0,b-I,I,Math.PI,0,!0),B.lineTo(I,b-I-.2),B.lineTo(I-D,b-I-.2),B.lineTo(I-D,b-I),B.absarc(0,b-I,I-D,0,Math.PI,!1),B.lineTo(-I+D,b-I-.2),B.closePath();let H=new zi(B,{depth:T,bevelEnabled:!1,curveSegments:18});H.translate(0,0,-T/2);let G=H.attributes.uv;for(let J=0;J<G.count;J++)G.setXY(J,G.getX(J)/1.4,G.getY(J)/1.4);St(H,R.ash,Ft((u+y)/2,0,(p+v)/2,-Math.atan2(v-p,y-u)))}for(let u=0;u<3;u++)for(let p of pi)Vl(Fn[u],p,Fn[u+1],p,Ei);for(let u of Fn){Vl(u,pi[0],u,pi[1],Ei+1.35,.26,.3),Zt(.28,.3,Xe.iz1-Xe.iz0,R.oak,u,Ei+1.5,ve,0,2);for(let p of[-1,1]){let y=new Le(.2,.2,1.9);y.rotateX(p*.55),y.translate(u,Ei-.75,ve+p*3.7),St(y,R.oak)}Zt(.18,Xe.ridge-Ei-2,.18,R.oak,u,(Xe.ridge+Ei+1.4)/2-.5,ve,0,1)}let Zx=[qn,ve];for(let u=0;u<22;u++){let p=u/22*Math.PI*2,y=new so(.2+o()*.07,0);y.scale(1.3,.7,1);let v=y.attributes.uv;for(let b=0;b<v.count;b++)v.setXY(b,v.getX(b)*.4,v.getY(b)*.4);St(y,R.stone,Ft(qn+Math.cos(p)*1.15*1.25,.09,ve+Math.sin(p)*1.15,p+o(),o()*.3,o()*.3))}Ae.push([qn,ve,1.25]);let Zn=Xe.ix0,go=3.4;Zt(go,.32,Xe.iz1-Xe.iz0,R.oak,Zn+go/2,.16,ve,0,1.6),Zt(.08,.32,Xe.iz1-Xe.iz0,R.oak,Zn+go,.16,ve,0,1);let fs=Zn+.9;Zt(.75,.5,.7,R.oak,fs,.57,ve,0,1),Zt(.12,1.9,.82,R.oak,fs-.38,1.27,ve,0,1);for(let u of[-1,1])Zt(.7,.1,.1,R.oak,fs+.02,1.1,ve+u*.38,0,1),Ce(.06,.06,.9,R.oak,fs+.35,.77,ve+u*.38,6);Zt(.6,.14,.62,R.red,fs+.04,.88,ve),Zt(.06,.9,.6,R.red,fs-.3,1.45,ve);for(let u of[-1,1]){let p=new Dn(.09,10,8);St(p,R.gold,Ft(fs-.38,2.27,ve+u*.34))}{let u=new gn(Xe.iz1-Xe.iz0-.2,2.6);u.rotateY(Math.PI/2);let p=u.attributes.uv;for(let y=0;y<p.count;y++)p.setXY(y,p.getX(y)*3.6,p.getY(y));St(u,R.hangR,Ft(Zn+.04,1.65,ve))}{let u=new gn(1.7,2.1,6,6),p=u.attributes.position;for(let y=0;y<p.count;y++)p.setZ(y,Math.sin(p.getX(y)*3.4)*.04);u.computeVertexNormals(),u.rotateY(Math.PI/2),St(u,R.arms,Ft(Zn+.1,3.95,ve),!0)}Ce(.03,.03,1.9,R.oak,Zn+.14,5,ve,6,Math.PI/2);for(let u of[Xe.iz0+.03,Xe.iz1-.03])for(let[p,y]of[[-25.4,R.hangG],[-21.6,R.hangR]]){let v=new gn(2.6,1.9),b=v.attributes.uv;for(let T=0;T<b.count;T++)b.setXY(T,b.getX(T)*2.6,b.getY(T)*1.9);St(v,y,Ft(p,2.35,u,u<ve?0:Math.PI))}let Wl=(()=>{let u=new ni;return u.moveTo(-.3,.32),u.lineTo(.3,.32),u.quadraticCurveTo(.32,-.1,0,-.42),u.quadraticCurveTo(-.32,-.1,-.3,.32),new zi(u,{depth:.04,bevelEnabled:!0,bevelSize:.015,bevelThickness:.015,bevelSegments:1})})(),Xl=[R.arms,R.red,R.green,R.arms,R.red,R.green,R.arms,R.red],kf=0;for(let u of Fn)for(let p of pi){let y=p<ve?1:-1,v=Wl.clone(),b=v.attributes.uv;for(let T=0;T<b.count;T++)b.setXY(T,b.getX(T)*1.4+.5,b.getY(T)*1.4+.5);St(v,Xl[kf++%Xl.length],Ft(u,3.1,p+y*.23,y>0?0:Math.PI,-.12))}function Yl(u,p,y,v,b){let[T,D]=v?[y,.85]:[.85,y];if(Zt(T,.07,D,R.oak,u,.78,p,0,1.4),b){Zt(T+.02,.01,D+.2,R.linen,u,.82,p,0,1.2);for(let L of[-1,1])Zt(v?T+.02:.01,.32,v?.01:D+.02,R.linen,v?u:u+L*.52,.66,v?p+L*.52:p,0,1.2)}for(let L of[-.38,.38])Zt(v?.08:.7,.74,v?.7:.08,R.oak,v?u+L*y:u,.37,v?p:p+L*y,0,1);An(u,p,T,D)}Yl(Zn+2.35,ve,6.6,!1,!0);for(let u of[-1,1])Zt(.36,.44,2,R.oak,Zn+1.55,.54,ve+u*2.15,0,1);for(let u of[-1,1]){let p=ve+u*4.1;Yl(-19.9,p,6.4,!0,u<0),Zt(6.4,.42,.32,R.oak,-19.9,.21,p-u*.75,0,1.4),An(-19.9,p-u*.75,6.4,.32)}let ql=new tn(.045,.035,.12,10),Ha=new Dn(.12,12,6,0,Math.PI*2,Math.PI/2,Math.PI/2),Zl=new Rs([[0,0],[.08,0],[.11,.08],[.1,.2],[.06,.28],[.065,.33],[0,.33]].map(([u,p])=>new Mt(u,p)),12),_o=new Dn(.1,10,6);_o.scale(1.3,.55,1),Ha.rotateX(Math.PI);let Ga=(u,p,y,v)=>{for(let b=0;b<y;b++){let T=(b+.5)/y-.5,D=v?u+T*5.8:u+(o()-.5)*.3,L=v?p+(o()-.5)*.3:p+T*6.2,I=o();I<.4?St(ql.clone(),o()<.5?R.horn:R.clay,Ft(D,.88,L)):I<.65?St(Ha.clone(),R.oak,Ft(D,.94,L)):I<.85?St(_o.clone(),R.bread,Ft(D,.86,L,o()*3)):St(Zl.clone(),R.glaze,Ft(D,.82,L))}};Ga(Zn+2.35,ve,10,!1),Ga(-19.9,ve-4.1,9,!0),Ga(-19.9,ve+4.1,7,!0);for(let u=0;u<5;u++)St(ql.clone(),R.gold,Ft(Zn+2.2,.88,ve-1.6+u*.8));{let u=Ft(-17.3,0,-13.6,-.6),p=new tn(.2,.22,.45,8);p.translate(0,.225,0),St(p,R.oak,u.clone());let y=(v,b,T,D,L)=>{let I=Math.hypot(b[0]-v[0],b[1]-v[1]),B=new Le(I,T,D);B.rotateZ(Math.atan2(b[1]-v[1],b[0]-v[0])),B.translate((v[0]+b[0])/2,(v[1]+b[1])/2,0),St(B,L,u.clone())};y([0,.47],[.16,1.4],.13,.12,R.oak),y([.16,1.4],[.36,1.36],.07,.05,R.oak),y([.36,1.36],[.6,1.2],.07,.05,R.oak),y([.6,1.2],[.1,.5],.05,.05,R.oak);for(let v=0;v<10;v++){let b=(v+1)/11,T=.02+b*.14,D=.55+b*.82,L=.16+b*.44,I=1.39-b*.19,B=new tn(.003,.003,1,3),H=Math.hypot(L-T,I-D);B.scale(1,H,1),B.rotateZ(-Math.atan2(L-T,I-D)),B.translate((T+L)/2,(D+I)/2,0),St(B,R.gold,u.clone(),!0)}Zt(.5,.04,.5,R.oak,-13.4,.55,-12.4,.3,.5),Zt(.3,.55,.3,R.oak,-13.4,.27,-12.4,.3,.5),Ae.push([-13.4,-12.4,.4]);for(let v=0;v<7;v++)for(let b=0;b<7;b++)(v+b)%2&&Zt(.06,.006,.06,R.soot,-13.4+(v-3)*.062,.573,-12.4+(b-3)*.062,0,.5);for(let v=0;v<9;v++)Ce(.014,.014,.05,v?R.oak:R.gold,-13.4+(o()-.5)*.38,.6,-12.4+(o()-.5)*.38,6)}let $l=[[Fn[0],pi[0]+.25],[Fn[0],pi[1]-.25],[Fn[2],pi[0]+.25],[Fn[2],pi[1]-.25]];for(let[u,p]of $l)Ce(.025,.02,.5,R.iron,u,2.75,p,5),Ce(.04,.03,.45,R.oak,u,3.05,p,6);{Zt(2.2,.5,1.7,R.oak,3,.3,-21.4,0,1),Zt(2.15,.22,1.65,R.red,3,.62,-21.4,0,1),Zt(.5,.14,1.5,R.linen,3+.8,.78,-21.4,0,1);for(let[b,T]of[[-1.1,-.85],[1.1,-.85],[-1.1,.85],[1.1,.85]])Ce(.05,.05,2.4,R.oak,3+b,1.2,-21.4+T,6);Zt(2.3,.06,1.8,R.oak,3,2.4,-21.4,0,1);for(let[b,T,D,L]of[[2.3,.02,0,-.88],[.02,1.8,1.12,0]])Zt(b,1.6,T,R.green,3+D,1.6,-21.4+L,0,1);for(let b of[-1,1]){let T=new gn(.6,1.9,4,1),D=T.attributes.position;for(let L=0;L<D.count;L++)D.setZ(L,Math.sin(D.getX(L)*18)*.04);T.computeVertexNormals(),St(T,R.green,Ft(3-1.12+.3,1.42,-21.4+b*.87))}An(3,-21.4,2.3,1.8),Zt(1.1,.6,.6,R.oak,-1.8,.3,Yn.iz0+.4,0,.8),Zt(1.12,.06,.62,R.iron,-1.8,.58,Yn.iz0+.4,0,.8),An(-1.8,Yn.iz0+.4,1.1,.6),Zt(.9,.5,.5,R.oak,-6,.25,Yn.iz1-.35,0,.8),An(-6,Yn.iz1-.35,.9,.5),Zt(.55,.45,.5,R.oak,0,.45,-19.5,0,.8),Zt(.08,1.1,.5,R.oak,-.24,.9,-19.5,0,.8),Zt(.5,.1,.5,R.red,.02,.73,-19.5);let y=new gn(3,1.8);St(y,R.hangG,Ft(-1.2,1.9,Yn.iz0+.03));let v=new tn(.35,.2,.3,10,1,!0);St(v,R.iron,Ft(-2.4,.55,-19.4)),Ce(.03,.03,.45,R.iron,-2.4,.2,-19.4,4)}let mi=-26.8,gi=14;for(let u=0;u<12;u++){let p=u/12*Math.PI*2,y=new so(.17,0);St(y,R.stone,Ft(mi+Math.cos(p)*.7,.08,gi+Math.sin(p)*.7,o()*3))}Ae.push([mi,gi,.9]);{let u=new Dn(.38,14,8,0,Math.PI*2,Math.PI*.35,Math.PI*.65);St(u,R.iron,Ft(mi,.95,gi)),Ce(.012,.012,1.6,R.iron,mi,2.1,gi,3);for(let p of[0,2.1,4.2]){let y=new tn(.04,.05,3.2,5);y.rotateZ(.32),y.translate(.5,1.5,0),St(y,R.oak,Ft(mi,0,gi,p))}}Zt(2.4,.08,.9,R.oak,-23.4,.82,12.1,0,1.2);for(let u of[-1,1])Zt(.08,.78,.7,R.oak,-23.4+u*1,.39,12.1,0,1);An(-23.4,12.1,2.4,.9),St(_o.clone(),R.bread,Ft(-23,.9,12.1)),St(_o.clone(),R.bread,Ft(-23.4,.9,12.2,1)),St(Ha.clone(),R.oak,Ft(-24,.97,12));let Hf=new Rs([[0,0],[.27,0],[.32,.2],[.34,.4],[.32,.6],[.27,.8],[0,.8]].map(([u,p])=>new Mt(u,p)),14);for(let u=0;u<3;u++)St(Hf.clone(),R.oak,Ft(-20.4+u*.1,0,15.9-u*.75-0,o())),Ae.push([-20.4+u*.1,15.9-u*.75,.35]);for(let u=0;u<4;u++){let p=new Dn(.3,10,8);p.scale(1,1.25,.9),St(p,R.straw,Ft(-27.5+u*.55,.35,15.9,o()*3))}Zt(.9,.5,.7,R.stone,-20.6,.25,19.4,0,1);{let u=new Dn(1.3,18,10,0,Math.PI*2,0,Math.PI/2),p=u.attributes.uv;for(let y=0;y<p.count;y++)p.setXY(y,p.getX(y)*4,p.getY(y)*1.2);St(u,R.daub,Ft(-17,0,19.5)),Ae.push([-17,19.5,1.4])}for(let u=Nn.ix0+2.2;u<Nn.ix1-1;u+=2.2)Zt(.1,1.3,2.4,R.oak,u,.65,Nn.iz1-1.2,0,1);Zt(Nn.ix1-Nn.ix0-.4,.5,.4,R.oak,(Nn.ix0+Nn.ix1)/2,1.5,Nn.iz1-.3,0,1.2),Zt(Nn.ix1-Nn.ix0-.4,.2,.3,R.straw,(Nn.ix0+Nn.ix1)/2,1.85,Nn.iz1-.3,0,1);for(let u=0;u<26;u++){let p=new tn(.16,.2,.9,7);St(p,R.straw,Ft(ka.ix0+.6+u%13*.5,.45+Math.floor(u/13)*0,ka.iz0+.4+Math.floor(u/13)*.45,0,.1*(o()-.5)))}{let u=new tn(.95,1,.8,16,1,!0),p=u.attributes.uv;for(let v=0;v<p.count;v++)p.setXY(v,p.getX(v)*3,p.getY(v)*.4);St(u,R.stone,Ft(8,.4,2.5)),St(new mr(.95,16).rotateX(-Math.PI/2),R.iron,Ft(8,.5,2.5),!0);for(let v of[-1,1])Zt(.14,1.7,.14,R.oak,8+v*1.05,.85,2.5,0,1);Ce(.08,.08,2.3,R.oak,8,1.55,2.5,8,0,0,Math.PI/2),Ae.push([8,2.5,1.2]);let y=new tn(.16,.13,.3,10);St(y,R.oak,Ft(8.6,.65,3.3))}for(let u=0;u<30;u++){let p=new tn(.09+o()*.05,.1+o()*.05,1.1,7);St(p,R.oak,Ft(-9+u%8*.24,.12+Math.floor(u/8)*.2,5+(o()-.5)*.1,0,Math.PI/2))}An(-8.2,5,2.2,1.2);{let u=new tn(.2,2.1,1.8,14),p=u.attributes.uv;for(let b=0;b<p.count;b++)p.setXY(b,p.getX(b)*5,p.getY(b));St(u,R.straw,Ft(33,3.2,-6));let y=new tn(2.1,2.2,2.3,14),v=y.attributes.uv;for(let b=0;b<v.count;b++)v.setXY(b,v.getX(b)*5,v.getY(b)*1.2);St(y,R.straw,Ft(33,1.15,-6)),Ae.push([33,-6,2.3])}{let u=Ft(20,0,6,.5),p=new Le(2.6,.1,1.4);p.translate(0,.78,0),St(p,R.oak,u.clone());for(let b of[-1,1]){let T=new Le(2.6,.4,.06);T.translate(0,1,b*.7),St(T,R.oak,u.clone());let D=new co(.55,.06,6,18);D.translate(-.3,.58,b*.82),St(D,R.oak,u.clone())}let y=new Le(2.2,.08,.08);y.translate(2.3,.55,.35),St(y,R.oak,u.clone());let v=y.clone();v.translate(0,0,-.7),St(v,R.oak,u.clone()),Ae.push([20,6,1.5])}Zt(1,.7,1,R.stone,37.5,.35,4.5,.1,1);function Jl(u,p=1.1){for(let y=0;y<u.length-1;y++){let[v,b]=[u[y],u[y+1]],T=Math.hypot(b[0]-v[0],b[1]-v[1]),D=new Le(T,p,.08);D.translate(T/2,p/2,0);let L=D.attributes.uv;for(let I=0;I<L.count;I++)L.setXY(I,L.getX(I)*T*2,L.getY(I)*p);St(D,R.wattle,Ft(v[0],0,v[1],-Math.atan2(b[1]-v[1],b[0]-v[0]))),Xn.push([v[0],v[1],b[0],b[1],.06]);for(let I=0;I<=T;I+=.6)Ce(.035,.035,p+.15,R.oak,v[0]+(b[0]-v[0])*I/T,(p+.15)/2,v[1]+(b[1]-v[1])*I/T,5)}}Jl([[30.2,18],[30.2,22.5],[36,22.5],[36,18.2]]),Jl([[-36,18],[-36,26],[-30,26]],.95);let Kl=[[-120,-60,.3],[-150,-20,1.1],[-128,82,-.4],[-160,60,.7],[110,-95,.2],[-60,-120,1.4]];for(let[u,p,y]of Kl){let v=tt(u,p),b=Ft(u,v,p,y),T=new Le(7,2,4.2);T.translate(0,1,0);let D=T.attributes.uv;for(let B=0;B<D.count;B++)D.setXY(B,D.getX(B)*3,D.getY(B));St(T,R.daub,b.clone(),!0);let L=new no(4.4,3,4,1);L.rotateY(Math.PI/4),L.scale(1.25,1,.78),L.translate(0,3.4,0);let I=L.attributes.uv;for(let B=0;B<I.count;B++)I.setXY(B,I.getX(B)*6,I.getY(B)*3);St(L,R.thatch,b.clone(),!0),Xn.push([u-4,p,u+4,p,2.4])}let Ze=u=>new fe(u),we=(u,p,y,v,b=7)=>{let T=new O(...u),D=new O(...p),L=T.distanceTo(D),I=new tn(v,y,L,b);return I.applyQuaternion(new Gn().setFromUnitVectors(new O(0,1,0),D.clone().sub(T).normalize())),I.translate((u[0]+p[0])/2,(u[1]+p[1])/2,(u[2]+p[2])/2),I},dn=(u,p,y,v,b=1,T=1,D=1,L=10)=>{let I=new Dn(u,L,Math.max(6,L*.7|0));return I.scale(b,T,D),I.translate(p,y,v),I},Sr=(u,p,y,v,b,T)=>{let D=new Le(u,p,y);return D.translate(v,b,T),D},xo=(u,p=12)=>new Rs(u.map(([y,v])=>new Mt(y,v)),p),le={madder:10108716,woad:4875920,weld:10261584,fawn:10916719,grey:8814711,brown:6967352,green:5072448,black:3486254,linen:14867661,rust:9065778,plum:6175306},jl=[2826006,4008475,5913634,7232064,9075304,2300436,8014374],br=Ze(4008734);function $n(u,p,y,v={}){let b=v.y!=null?v.y:tt(u,p),T=Ft(u,b,p,y,0,0,v.h||1),D=(dt,Xt,xt)=>St(dt,Xt,T.clone(),!1,xt),L=Ze(v.tunic||le.fawn),I=Ze(v.hose||le.brown),B=Ze(v.hair||jl[o()*jl.length|0]),H=v.sit||0,G=H?H-.75:0;if(v.woman&&!H)D(xo([[0,.02],[.3,.02],[.27,.3],[.22,.7],[.17,.98],[.2,1.2],[.21,1.34],[.16,1.44],[.07,1.5],[0,1.5]]),R.cloth,L);else{if(!(v.noLegs&&!H))for(let xt of[-.09,.09])H?(D(we([xt,H+.07,-.02],[xt*1.1,H+.08,.44],.1,.08),R.cloth,L),D(we([xt*1.1,H+.05,.44],[xt*1.1,.08,.47],.062,.052),R.cloth,v.woman?L:I),D(Sr(.1,.08,.22,xt*1.1,.04,.52),R.coat,br)):(D(we([xt,.06,0],[xt,.62,0],.052,.066),R.cloth,I),D(Sr(.1,.08,.23,xt,.04,.05),R.coat,br));let Xt=xo((H?[[0,.82],[.21,.82],[.19,.95],[.18,1],[.2,1.2],[.22,1.36],[.17,1.45],[.07,1.5],[0,1.5]]:[[0,.5],[.26,.5],[.23,.62],[.2,.85],[.18,1],[.2,1.2],[.22,1.36],[.17,1.45],[.07,1.5],[0,1.5]]).map(([xt,Gt])=>[xt,Gt+(H?G:0)]));if(Xt.scale(1,1,.74),D(Xt,R.cloth,L),!v.woman){let xt=new co(.185,.018,5,16);xt.rotateX(Math.PI/2),xt.scale(1,1,.74),xt.translate(0,1+G,0),D(xt,R.coat,br)}}if(v.woman&&H){let dt=xo([[0,.82],[.22,.82],[.18,1],[.2,1.2],[.21,1.34],[.16,1.44],[.07,1.5],[0,1.5]].map(([Xt,xt])=>[Xt,xt+G]));dt.scale(1,1,.74),D(dt,R.cloth,L)}let J=(dt,Xt,xt)=>{let Gt=[dt*.2,1.38+G,0];D(we(Gt,Xt,.058,.05),R.cloth,L),D(we(Xt,xt,.048,.04),R.cloth,L),D(dn(.045,...xt),R.skin)},mt=v.arms||(H?"table":"down");for(let dt of[-1,1])mt==="table"?J(dt,[dt*.25,.86,.18],[dt*.14,.87,.44]):mt==="work"?J(dt,[dt*.25,1.12+G,.16],[dt*.1,1+G,.4]):mt==="spear"?J(dt,dt>0?[.27,1.1,.1]:[-.27,1.1,.08],dt>0?[.3,1.2,.24]:[-.24,1.02,.26]):mt==="hold"&&dt>0?J(dt,[.26,1.1+G,.14],[.24,1.18+G,.36]):J(dt,[dt*.25,1.1+G,.02],[dt*.25,.86+G,.05]);if(D(we([0,1.47+G,0],[0,1.58+G,.01],.05,.048),R.skin),D(dn(.1,0,1.67+G,.015,.92,1.12,1),R.skin),D(dn(.024,0,1.655+G,.108),R.skin),v.woman){let dt=new Dn(.118,12,9,Math.PI/2+1.05,Math.PI*2-2.1,0,2.3);dt.scale(.95,1.1,1),dt.translate(0,1.69+G,-.005),D(dt,R.cloth,Ze(v.veil||le.linen)),D(we([0,1.62+G,-.05],[0,1.4+G,-.1],.1,.17,10),R.cloth,Ze(v.veil||le.linen))}else if(v.hood){let dt=new Dn(.125,12,9,Math.PI/2+.95,Math.PI*2-1.9,0,2.2);dt.scale(.95,1.1,1),dt.translate(0,1.69+G,-.01),D(dt,R.cloth,Ze(v.hood)),D(xo([[.24,1.32],[.2,1.42],[.12,1.52],[0,1.55]].map(([Xt,xt])=>[Xt,xt+G])),R.cloth,Ze(v.hood))}else{D(new Dn(.106,12,6,0,Math.PI*2,0,1).scale(.95,1.1,1).translate(0,1.685+G,.005),R.coat,B);let dt=new Dn(.108,12,8,Math.PI/2+.95,Math.PI*2-1.9,0,2);dt.scale(.95,1.1,1),dt.translate(0,1.685+G,0),D(dt,R.coat,B),v.beard&&D(dn(.068,0,1.6+G,.055,1,1.15,.8),R.coat,B)}if(v.cloak){let dt=H?.72:1.02,Xt=new tn(.205,H?.27:.33,dt,16,1,!0,Math.PI*.36,Math.PI*1.28);Xt.scale(1,1,.82),Xt.translate(0,1.44+G-dt/2,-.02),D(Xt,R.cloth,Ze(v.cloak)),D(dn(.025,.16,1.42+G,.1),R.gold)}if(mt==="spear"){D(we([.3,.02,.27],[.3,2.35,.27],.02,.018),R.oak),D(we([.3,2.35,.27],[.3,2.58,.27],.03,.002,5),R.iron);let dt=Wl.clone();dt.scale(1.15,1.15,1),dt.translate(-.28,1,.2),D(dt,v.shield||R.arms)}mt==="hold"&&v.jug&&D(Zl.clone().translate(.24,1.02+G,.38),R.glaze),v.free||Ae.push([u,p,H?.26:.3])}let Ql=[];function th(u,p={},y=1.1){let v=new Di,b=(I,B)=>I.forEach((H,G)=>{let J=os(H);if(!J)return;let mt=new De(J,G);mt.castShadow=!0,B.add(mt)});Oe=new Map,$n(0,0,0,Object.assign({},p,{y:0,free:!0,noLegs:!0})),b(Oe,v);let T=[];if(!p.woman)for(let I of[-.09,.09]){Oe=new Map,St(we([0,-.56,0],[0,0,0],.052,.066),R.cloth,null,!0,Ze(p.hose||le.brown)),St(Sr(.1,.08,.23,0,-.58,.05),R.coat,null,!0,br);let B=new Di;B.position.set(I,.62,0),b(Oe,B),v.add(B),T.push(B)}Oe=null;let D=[],L=0;for(let I=0;I<u.length-1;I++){let B=Math.hypot(u[I+1][0]-u[I][0],u[I+1][1]-u[I][1]);D.push(B),L+=B}nt.add(v),Ql.push({grp:v,legs:T,path:u,segL:D,L,speed:y,s:o()*L,dir:1,wait:0,ph:o()*6,ry:0})}function Gf(u){for(let p of Ql){if(p.wait>0){p.wait-=u,p.legs.forEach(mt=>{mt.rotation.x*=.85});continue}p.s+=p.dir*p.speed*u,(p.s>p.L||p.s<0)&&(p.s=Math.max(0,Math.min(p.L,p.s)),p.dir=-p.dir,p.wait=1.5+o()*4);let y=p.s,v=0;for(;v<p.segL.length-1&&y>p.segL[v];)y-=p.segL[v],v++;let[b,T]=p.path[v],[D,L]=p.path[v+1],I=p.segL[v]?y/p.segL[v]:0,B=b+(D-b)*I,H=T+(L-T)*I,J=Math.atan2((D-b)*p.dir,(L-T)*p.dir)-p.ry;for(;J>Math.PI;)J-=2*Math.PI;for(;J<-Math.PI;)J+=2*Math.PI;p.ry+=J*Math.min(1,u*6),p.ph+=u*p.speed*5.2,p.grp.position.set(B,tt(B,H)+Math.abs(Math.sin(p.ph))*.035,H),p.grp.rotation.y=p.ry,p.legs.forEach((mt,dt)=>{mt.rotation.x=Math.sin(p.ph+dt*Math.PI)*.42})}}function vo(u,p,y,v,b){let T=Ft(u,tt(u,p),p,y),D=Ze(v),L=Ze(1972501),I=(H,G,J)=>St(H,G,T.clone(),!1,J),B=new Cs(.3,.85,4,12);B.rotateX(Math.PI/2),B.scale(1,1.12,1),B.translate(0,1.04,0),I(B,R.coat,D),I(dn(.3,0,1.08,.45,.95,1.05,1),R.coat,D),I(dn(.31,0,1.07,-.45,1,1.02,1),R.coat,D),I(we([0,1.15,.55],[0,1.58,.88],.21,.13,9),R.coat,D),I(we([0,1.66,.86],[0,1.36,1.13],.1,.07,9),R.coat,D),I(dn(.075,0,1.36,1.13,1,.9,1.1),R.coat,Ze(2761244));for(let H of[-1,1])I(we([H*.05,1.7,.84],[H*.06,1.82,.82],.03,.005,5),R.coat,D);I(we([0,1.28,.5],[0,1.74,.83],.045,.035,5),R.coat,L);for(let[H,G]of[[-.15,.48],[.15,.48],[-.15,-.5],[.15,-.5]])I(we([H,.98,G],[H,.5,G+(G<0?-.04:0)],.085,.055),R.coat,D),I(we([H,.5,G+(G<0?-.04:0)],[H,.06,G],.045,.042),R.coat,G>0&&v===7028002?Ze(1840658):D),I(dn(.055,H,.04,G+.01,1,.7,1.1),R.coat,L);I(we([0,1.25,-.78],[0,.58,-.9],.07,.03),R.coat,L),b&&(I(Sr(.66,.04,.7,0,1.36,-.02),R.cloth,Ze(le.madder)),I(Sr(.5,.12,.56,0,1.42,-.02),R.coat,br)),Ae.push([u+Math.sin(y)*.2,p+Math.cos(y)*.2,.65])}function Er(u,p,y,v,b,T){let D=Ft(u,T??tt(u,p),p,y),L=Ze(v),I=(H,G)=>St(H,G,D.clone(),!1,L);if(b){let H=new Cs(.14,.42,4,10);H.rotateX(Math.PI/2),H.scale(1.15,.85,1),H.translate(0,.14,0),I(H,R.coat),I(we([-.08,.07,.2],[-.06,.05,.5],.035,.03),R.coat),I(we([.08,.07,.2],[.06,.05,.5],.035,.03),R.coat),I(dn(.17,.03,.17,-.24,1.1,.9,1.1),R.coat),I(dn(.16,0,.19,.2,1,1,1),R.coat),I(we([0,.22,.3],[0,.2,.46],.08,.07),R.coat),I(dn(.085,0,.17,.5,1,.9,1.1),R.coat),I(we([0,.15,.54],[0,.1,.7],.055,.025),R.coat);for(let G of[-1,1])I(we([G*.05,.22,.48],[G*.1,.16,.42],.035,.01,4),R.coat);I(we([.05,.12,-.34],[.2,.05,-.6],.03,.015),R.coat);return}let B=new Cs(.13,.42,4,10);B.rotateX(Math.PI/2),B.translate(0,.55,0),I(B,R.coat),I(dn(.16,0,.53,.2,.85,1.15,1),R.coat),I(we([0,.6,.3],[0,.8,.42],.075,.06),R.coat),I(we([0,.82,.4],[0,.74,.62],.07,.028),R.coat);for(let H of[-1,1])I(we([H*.04,.86,.41],[H*.07,.84,.34],.03,.01,4),R.coat);for(let[H,G]of[[-.07,.22],[.07,.22],[-.07,-.25],[.07,-.25]])I(we([H,.52,G],[H,.02,G+(G<0?-.05:.02)],.04,.022),R.coat);I(we([0,.58,-.36],[0,.3,-.58],.025,.012),R.coat),Ae.push([u,p,.35])}function Vf(u,p,y,v){let b=Ft(u,tt(u,p),p,y,0,0,.9+o()*.2),T=Ze(v<.12?4864556:v<.2?10853e3:15920351),D=Ze(v<.12?2760986:11838860),L=(B,H,G)=>St(B,H,b.clone(),!0,G);L(dn(.4,0,.55,0,.82,.78,1.15,12),R.wool,T);let I=o()<.6;L(we([0,.62,.3],I?[0,.42,.5]:[0,.72,.5],.16,.12),R.wool,T),L(we(I?[0,.42,.5]:[0,.72,.5],I?[0,.2,.64]:[0,.74,.66],.085,.055),R.coat,D),L(dn(.075,0,I?.2:.74,I?.64:.66,.85,.9,1.1),R.coat,D);for(let B of[-1,1])L(we([B*.05,I?.4:.78,I?.52:.55],[B*.13,I?.38:.76,I?.5:.52],.022,.01,4),R.coat,D);for(let[B,H]of[[-.13,.22],[.13,.22],[-.13,-.24],[.13,-.24]])L(we([B,.35,H],[B,.01,H],.04,.03,5),R.coat,Ze(2761760))}function Wf(u,p,y){let v=Ft(u,tt(u,p),p,y),b=Ze(2038810),T=(I,B,H)=>St(I,B,v.clone(),!0,H||b),D=new Cs(.4,1,4,12);D.rotateX(Math.PI/2),D.scale(1,1.08,1),D.translate(0,.98,0),T(D,R.coat);let L=o()<.5;T(we([0,1.05,.7],L?[0,.45,1.05]:[0,1,1.05],.24,.17,9),R.coat),T(dn(.15,0,L?.35:.92,L?1.12:1.18,.9,1,1.25),R.coat);for(let I of[-1,1])T(we([I*.1,L?.52:1.08,L?1.04:1.08],[I*.3,L?.6:1.2,L?1:1.04],.03,.01,5),R.coat,Ze(14076848));for(let[I,B]of[[-.2,.5],[.2,.5],[-.2,-.52],[.2,-.52]])T(we([I,.8,B],[I,.02,B],.085,.055),R.coat);T(we([0,1.2,-.85],[0,.45,-.95],.04,.03,5),R.coat)}function Xf(u,p,y){let v=Ft(u,tt(u,p),p,y,0,0,.9+o()*.2),b=(D,L,I)=>St(D,L,v.clone(),!0,I),T=Ze(o()<.7?15921126:10130570);b(dn(.2,0,.3,0,.78,.72,1.25),R.coat,T),b(we([0,.36,.18],[0,.62,.25],.05,.04),R.coat,T),b(dn(.055,0,.65,.27),R.coat,T),b(we([0,.64,.3],[0,.62,.38],.022,.006,5),R.coat,Ze(14715434));for(let D of[-1,1])b(we([D*.06,.16,0],[D*.06,0,.02],.015,.012,4),R.coat,Ze(14715434))}let Va=ve;$n(44.4,-1.75,Math.PI/2,{arms:"spear",tunic:le.madder,hose:le.black,cloak:le.woad,beard:!0,h:1.03}),$n(44.4,2.65,Math.PI/2,{arms:"spear",tunic:le.woad,hose:le.brown,cloak:le.green,shield:R.red,h:1}),vo(36.2,6.6,-2.2,5912608,!0);let Wa=(u,p,y,v,b)=>$n(u,p,y,{sit:b?.76:.42,y:0,tunic:[le.madder,le.woad,le.green,le.weld,le.rust,le.plum][v%6],hose:le.black,cloak:b&&v%2?[le.woad,le.madder][v%2]:v%3===0?le.fawn:0,beard:v%3===1,woman:!b&&v%4===2,veil:v%8===2?le.linen:14274488});[-21.7,-20.7,-19.7,-17.9,-17].forEach((u,p)=>Wa(u,Va-4.1+.75,Math.PI,p)),[-21.4,-20.4,-17.6].forEach((u,p)=>Wa(u,Va+4.1-.75,0,p+5)),[-2.55,-1.75,1.75,2.55].forEach((u,p)=>Wa(Zn+1.55,Va+u,Math.PI/2,p,!0)),$n(-16.8,-9.6,-Math.PI/2-.3,{arms:"hold",jug:!0,tunic:le.fawn,hose:le.grey}),$n(-14.6,-13.9,-Math.PI/2+.5,{tunic:le.green,cloak:le.madder,beard:!0,hair:9075304}),Er(-17.4,-11,-2.3,9401428,!0,0),Er(-21.3,-12.6,1.2,4865846,!0,0),$n(-25.95,13.35,Math.atan2(-.85,.65),{arms:"work",tunic:le.brown,hose:le.grey,hood:le.fawn}),$n(-23.4,12.85,Math.PI,{arms:"work",woman:!0,tunic:le.weld,veil:14274488}),vo(4.6,18.6,Math.PI/2,7028002),vo(12.4,18.9,-Math.PI/2+.2,9407104),vo(15.2,18.7,-Math.PI/2-.15,2827296),$n(10.6,18.3,Math.PI/2+.3,{tunic:le.fawn,hose:le.brown,hood:le.green}),$n(9.25,3.55,-2.5,{woman:!0,tunic:le.woad,veil:14274488}),St(new tn(.14,.11,.26,10),R.oak,Ft(9.55,.13,3.95)),$n(-8.2,6.35,Math.PI,{arms:"work",tunic:le.rust,hose:le.brown}),Er(32,20,.6,14208440),Er(34.2,19.4,-1.9,5917244),Er(33.4,21.5,2.6,11569760,!0);for(let u=0;u<7;u++)Xf(-34.6+o()*3.6,19.6+o()*5,o()*6.3);for(let u=0;u<46;u++){let p=o()*6.3,y=Math.sqrt(o())*26;Vf(-82+Math.cos(p)*y*1.3,58+Math.sin(p)*y,o()*6.3,o())}$n(-70,46,-.9,{tunic:le.grey,hose:le.brown,cloak:le.fawn,hood:le.brown,free:!0}),th([[42,.4],[24,1.5],[12,1]],{tunic:le.brown,hose:le.grey,hood:le.fawn},.9),th([[-58,40],[-90,58],[-122,70]],{woman:!0,tunic:le.weld,veil:14274488},.85);for(let u=0;u<9;u++)Wf(98+o()*26,-62+o()*16,o()*6.3);{let u=new Set;for(let p of mo)for(let y=0;y<4;y++){let v=p[y],b=p[(y+1)%4],T=[v,b].map(J=>J.map(mt=>mt.toFixed(1)).join(",")).sort().join("|");if(u.has(T))continue;u.add(T);let D=(v[0]+b[0])/2,L=(v[1]+b[1])/2;if(Math.hypot(D,L)>480||Math.hypot(D,L)<100)continue;let I=(Math.atan2(D,-L)*180/Math.PI+360)%360;if(o()<.45||I>95&&I<135||I>200&&I<250)continue;let B=Math.hypot(b[0]-v[0],b[1]-v[1]),H=-Math.atan2(b[1]-v[1],b[0]-v[0]),G=Math.ceil(B/8);for(let J=0;J<G;J++){let mt=J/G,dt=(J+1)/G,Xt=v[0]+(b[0]-v[0])*mt,xt=v[1]+(b[1]-v[1])*mt,Gt=v[0]+(b[0]-v[0])*dt,be=v[1]+(b[1]-v[1])*dt,oe=(tt(Xt,xt)+tt(Gt,be))/2,at=B/G+.05,Ct=new Le(at,1,1.3),kt=Ct.attributes.uv;for(let $t=0;$t<kt.count;$t++)kt.setXY($t,kt.getX($t)*at/2.2,kt.getY($t)*.45);St(Ct,R.stone,Ft((Xt+Gt)/2,oe+.32,(xt+be)/2,H),!0);let ne=new Le(at,.3,1.2);St(ne,R.turf,Ft((Xt+Gt)/2,oe+.92,(xt+be)/2,H),!0)}Xn.push([v[0],v[1],b[0],b[1],.65])}}for(let[u,p]of te){let y=os(p,!1);if(!y)continue;let v=new De(y,u);v.castShadow=v.receiveShadow=!0,v.matrixAutoUpdate=!1,nt.add(v)}te.clear();{let u=[],p=s?96:160,y=0,v=.9;for(;y<900;)u.push(y),y+=v,v*=y<60?1:1.045;u.push(900);let b=[],T=[],D=[];for(let G=0;G<u.length;G++)for(let J=0;J<(G?p:1);J++){let mt=J/p*Math.PI*2,dt=Math.cos(mt)*u[G],Xt=Math.sin(mt)*u[G];b.push(dt,tt(dt,Xt),Xt),T.push(dt/3,Xt/3)}let L=(G,J)=>G===0?0:1+(G-1)*p+J%p;for(let G=0;G<u.length-1;G++)for(let J=0;J<p;J++)G===0?D.push(0,L(1,J+1),L(1,J)):D.push(L(G,J),L(G,J+1),L(G+1,J),L(G,J+1),L(G+1,J+1),L(G+1,J));let I=new je;I.setAttribute("position",new de(b,3)),I.setAttribute("uv",new de(T,2)),I.setIndex(D),I.computeVertexNormals();let B=new ii({map:Kt,roughness:1});B.onBeforeCompile=G=>{G.uniforms.splat={value:jt},G.uniforms.earth={value:Ue},G.uniforms.landC={value:F},G.uniforms.fields={value:P},G.vertexShader=G.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <worldpos_vertex>",`#include <worldpos_vertex>
vW = (modelMatrix * vec4(transformed, 1.)).xyz;`),G.fragmentShader=G.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW; uniform sampler2D splat, earth, landC, fields;`).replace("#include <map_fragment>",`
          vec2 suv = vW.xz / ${wt.toFixed(1)} + .5;
          float wornA = texture2D(splat, suv).r * step(0., suv.x) * step(suv.x, 1.) * step(0., suv.y) * step(suv.y, 1.);
          vec3 g1 = texture2D(map, vMapUv).rgb, g2 = texture2D(map, vMapUv * .21 + .37).rgb, e = texture2D(earth, vMapUv * .8).rgb;
          vec3 gr = mix(g1, g2, .45) * (0.86 + .28 * texture2D(map, vMapUv * .031).g);
          gr = mix(vec3(dot(gr, vec3(.3, .55, .15))), gr, .8);
          float d = length(vW.xz);
          vec3 far = texture2D(landC, vec2(vW.x, -vW.z) / ${(2*Hi).toFixed(1)} + .5).rgb * 1.08;
          vec3 fc = texture2D(fields, vW.xz / ${bi.toFixed(1)} + .5).rgb;
          float lum = dot(mix(g1, g2, .45), vec3(.3, .55, .15)) / .36;
          vec3 fld = fc * mix(1., lum, .55) * 1.1;
          vec3 c = mix(gr, fld, smoothstep(70., 130., d));
          c = mix(c, e, smoothstep(.15, .7, wornA));
          c = mix(c, far, smoothstep(620., 880., d));
          diffuseColor.rgb *= c;`)};let H=new De(I,B);H.receiveShadow=!0,nt.add(H)}{let u=s?192:384,p=new gn(2*Hi,2*Hi,u-1,u-1);p.rotateX(-Math.PI/2);let y=p.attributes.position;for(let T=0;T<y.count;T++){let D=y.getX(T),L=y.getZ(T),I=Math.hypot(D,L),B=X(D,L)-Ba-j(I);B-=4*(1-Ds(820,1100,I)),y.setY(T,Math.max(B,-Ba-j(I)-25))}p.computeVertexNormals();let v=new ii({map:F,normalMap:W,normalMapType:Nl,roughness:1}),b=new De(p,v);nt.add(b)}let _i=new O().setFromSphericalCoords(1,ki.degToRad(90-as[1]),Math.PI-ki.degToRad(as[0]));_i.set(Math.sin(ki.degToRad(as[0]))*Math.cos(ki.degToRad(as[1])),Math.sin(ki.degToRad(as[1])),-Math.cos(ki.degToRad(as[0]))*Math.cos(ki.degToRad(as[1])));let eh={time:{value:0},sunDir:{value:_i},deep:{value:new fe(1520711)},skyC:{value:new fe(7310246)},fogC:{value:ft},fogD:{value:nt.fog.density}};{let u=new gn(2*Hi*2.5,2*Hi*2.5,200,200);u.rotateX(-Math.PI/2);{let v=u.attributes.position;for(let b=0;b<v.count;b++)v.setY(b,-j(Math.hypot(v.getX(b),v.getZ(b))))}let p=new Mn({uniforms:eh,transparent:!0,depthWrite:!0,vertexShader:`#include <common>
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
        }`}),y=new De(u,p);y.position.y=-Ba+.3,y.renderOrder=-1,nt.add(y)}let wr=new xr;wr.scale.setScalar(7e4);let Tr=wr.material.uniforms;Tr.turbidity.value=2.6,Tr.rayleigh.value=1.7,Tr.mieCoefficient.value=.0028,Tr.mieDirectionalG.value=.8,Tr.sunPosition.value.copy(_i),wr.renderOrder=-2,wr.material.depthTest=!1,nt.add(wr);{let u=new pr(h),p=new jr,y=new xr;y.scale.setScalar(60),y.material.uniforms.sunPosition.value.copy(_i),y.material.uniforms.turbidity.value=2.6,y.material.uniforms.rayleigh.value=1.7,y.material.uniforms.mieCoefficient.value=.0028,p.add(y);let v=new De(new mr(50,24).rotateX(-Math.PI/2),new Ts({color:3951148}));v.position.y=-1,p.add(v),nt.environment=u.fromScene(p,.04).texture,u.dispose()}let nh={time:{value:0},sunDir:{value:_i}};{let u=new gn(12e4,12e4);u.rotateX(Math.PI/2);let p=new Mn({uniforms:nh,transparent:!0,depthWrite:!1,side:ln,fog:!1,vertexShader:`#include <common>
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
        }`}),y=new De(u,p);y.position.y=1500,y.renderOrder=1,nt.add(y)}let ih=u=>{u.fragmentShader=u.fragmentShader.replace("#include <normal_fragment_begin>",xe.normal_fragment_begin.replace("normal *= faceDirection;",""))},sh={time:{value:0}};{let[u,p]=ct(128),[y,v]=ct(128);p.fillStyle="#76844f",p.fillRect(0,0,128,128),v.fillStyle="#000",v.fillRect(0,0,128,128);for(let xt=0;xt<70;xt++){let Gt=6+o()*116,be=(o()-.5)*34,oe=50+o()*74,at=130+o()*90;p.strokeStyle=`rgb(${at*.68|0},${at*.82|0},${at*.46|0})`,p.lineWidth=v.lineWidth=1.2+o()*2,v.strokeStyle="#fff";for(let Ct of[p,v])Ct.beginPath(),Ct.moveTo(Gt,128),Ct.quadraticCurveTo(Gt+be*.3,128-oe*.6,Gt+be,128-oe),Ct.stroke()}for(let xt=0;xt<6;xt++){p.fillStyle=`rgb(${170+o()*50},${150+o()*40},90)`;let Gt=10+o()*108,be=10+o()*40;v.fillStyle="#fff";for(let oe of[p,v])oe.beginPath(),oe.ellipse(Gt,be,2.5,7,o()-.5,0,7),oe.fill()}let b=lt(u),T=lt(y,null,!1);b.wrapS=b.wrapT=T.wrapS=T.wrapT=Un;let D=new gn(.6,.42);D.translate(0,.2,0);let L=D.clone().rotateY(Math.PI/2),I=D.clone().rotateY(Math.PI/4),B=os([D,L,I]);B.setAttribute("normal",new de(new Float32Array(B.attributes.position.count*3).map((xt,Gt)=>Gt%3===1?1:0),3));let H=new ii({map:b,alphaMap:T,alphaTest:.5,side:ln,roughness:1});H.onBeforeCompile=xt=>{xt.uniforms.time=sh.time,ih(xt),xt.vertexShader=xt.vertexShader.replace("#include <common>",`#include <common>
uniform float time;`).replace("#include <begin_vertex>",`#include <begin_vertex>
        vec4 ip = instanceMatrix * vec4(0.,0.,0.,1.);
        float sw = sin(time * 1.7 + ip.x * .23 + ip.z * .17) * .5 + sin(time * 3.1 + ip.x * .7) * .25;
        transformed.x += sw * .12 * position.y; transformed.z += sw * .06 * position.y;`)};let G=new Qr(B,H,x.grass),J=new Ne,mt=new fe,dt=0,Xt=0;for(;dt<x.grass&&Xt++<x.grass*6;){let xt=5+Math.pow(o(),1.6)*70,Gt=o()*Math.PI*2,be=Math.cos(Gt)*xt,oe=Math.sin(Gt)*xt;if(re(be,oe)>.25||me(be,oe,1.2)||Xn.some(([Ct,kt,ne,$t,he])=>{let Ge=ne-Ct,$e=$t-kt,rn=Ge*Ge+$e*$e||1,cn=Bn(((be-Ct)*Ge+(oe-kt)*$e)/rn,0,1);return Math.hypot(be-Ct-Ge*cn,oe-kt-$e*cn)<he+.5}))continue;let at=.6+o()*.9;J.compose(new O(be,tt(be,oe)-.02,oe),new Gn().setFromEuler(new ss(0,o()*6.3,0)),new O(at,at*(.7+o()*.6),at)),G.setMatrixAt(dt,J),G.setColorAt(dt,mt.setHSL(.19+o()*.05,.25+o()*.15,.42+o()*.16)),dt++}G.count=dt,G.receiveShadow=!0,nt.add(G)}{let[u,p]=ct(128),[y,v]=ct(128);p.fillStyle="#4d6a2c",p.fillRect(0,0,128,128),v.fillStyle="#000",v.fillRect(0,0,128,128);for(let xt=0;xt<1500;xt++){let Gt=80+o()*100,be=o()*6.28,oe=Math.sqrt(o())*60,at=64+Math.cos(be)*oe,Ct=64+Math.sin(be)*oe,kt=3+o()*3,ne=1.5+o()*2,$t=o()*3;p.fillStyle=`rgb(${Gt*.58|0},${Gt*.9|0},${Gt*.34|0})`,v.fillStyle="#fff";for(let he of[p,v])he.beginPath(),he.ellipse(at,Ct,kt,ne,$t,0,7),he.fill()}let b=lt(u),T=lt(y,null,!1),D=new ii({map:b,alphaMap:T,alphaTest:.5,side:ln,roughness:.9});D.onBeforeCompile=ih;let L=new Ta(1,2),I=[],B=[],H=[[62,-60],[70,-20],[-75,-55],[-85,20],[-104,72],[40,75],[95,40],[-110,-15],[20,-85],[-30,90],[120,-40],[-140,-70],[150,62],[-60,-95],[85,85],[-96,44],[58,98],[130,70],[-120,100],[10,120]],G=[Math.cos(ki.degToRad(as[0]))*0+.5,.35];for(let[xt,Gt]of H){let be=tt(xt,Gt),oe=2.2+o()*2.2,at=xt+G[0]*oe*.45,Ct=Gt-G[1]*oe*.45,kt=be+oe*1,ne=new tn(.12*oe/2.4,.3*oe/2.4,oe*1.05,6);ne.translate(0,oe*.52,0),ne.rotateZ(-.28),ne.rotateY(.6),ne.translate(xt,be,Gt),B.push(ne);for(let $t=0;$t<12;$t++){let he=L.clone(),Ge=oe*(.38+o()*.3),$e=(o()-.35)*oe*1,rn=(o()-.35)*oe*.75,cn=(o()-.5)*oe*1;he.scale(Ge*1.1,Ge*.95,Ge*1.1),he.translate(at+$e,kt+rn,Ct+cn);let ye=he.attributes.position,Ve=new Float32Array(ye.count*3);for(let We=0;We<ye.count;We++){let On=new O(ye.getX(We)-at,(ye.getY(We)-kt)*1.4,ye.getZ(We)-Ct).normalize();Ve.set([On.x,On.y,On.z],We*3)}he.setAttribute("normal",new yn(Ve,3)),I.push(he)}}let J=os(I.map(xt=>xt.index?xt.toNonIndexed():xt)),mt=J.attributes.uv;for(let xt=0;xt<mt.count;xt++)mt.setXY(xt,mt.getX(xt)*3,mt.getY(xt)*3);let dt=new De(J,D);dt.castShadow=dt.receiveShadow=!0,nt.add(dt);let Xt=new De(os(B),new ii({map:_t,color:9076848,roughness:.9}));Xt.castShadow=!0,nt.add(Xt);for(let[xt,Gt]of H)Ae.push([xt,Gt,.5])}let rh=s?7:12,Ar=[],oh=[];{let u=new ii({color:15790057,roughness:.7,side:ln}),p=new ni;p.moveTo(0,.13),p.lineTo(.3,.11),p.lineTo(.74,-.03),p.lineTo(.6,-.08),p.lineTo(.3,-.1),p.lineTo(0,-.1);let y=new Ra(p);y.rotateX(Math.PI/2);let v=y.clone();v.scale(-1,1,1);let b=new fe(3815996),T=new fe(1,1,1);for(let I of[y,v]){let B=I.attributes.position,H=new Float32Array(B.count*3);for(let G=0;G<B.count;G++){let J=Math.abs(B.getX(G))>.58?b:T;H.set([J.r,J.g,J.b],G*3)}I.setAttribute("color",new de(H,3))}let D=u.clone();D.vertexColors=!0;let L=new Dn(.065,8,6);L.scale(1,.9,3.4);for(let[I,B]of[[L,u],[y,D],[v,D]]){let H=new Qr(I,B,rh);H.frustumCulled=!1,nt.add(H),Ar.push(H)}for(let I=0;I<rh;I++)oh.push({c:[(o()-.5)*140,16+o()*34,(o()-.5)*140],r:25+o()*70,w:(o()<.5?-1:1)*(.09+o()*.08),a:o()*6.3,ph:o()*9})}let yo=new Ne,ah=new Ne,ch=new Gn,Yf=new ss,lh=new O,qf=new O(1.4,1.4,1.4);function Zf(u){oh.forEach((p,y)=>{let v=p.a+u*p.w,b=Math.sign(p.w);lh.set(p.c[0]+Math.cos(v)*p.r,p.c[1]+Math.sin(u*.3+p.ph)*3,p.c[2]+Math.sin(v)*p.r),ch.setFromEuler(Yf.set(0,Math.atan2(-Math.sin(v)*b,Math.cos(v)*b),-b*.32,"YXZ")),yo.compose(lh,ch,qf),Ar[0].setMatrixAt(y,yo);let T=Math.sin(u*7.5+p.ph)*.5*(Math.sin(u*.5+p.ph)>.25?1:.12)+.1;Ar[1].setMatrixAt(y,ah.makeRotationZ(T).premultiply(yo)),Ar[2].setMatrixAt(y,ah.makeRotationZ(-T).premultiply(yo))});for(let p of Ar)p.instanceMatrix.needsUpdate=!0}let Jn=new La(16769723,3.3);Jn.position.copy(_i).multiplyScalar(120),nt.add(Jn,Jn.target),Jn.castShadow=!0,Jn.shadow.mapSize.set(x.shadow,x.shadow),Object.assign(Jn.shadow.camera,{left:-38,right:38,top:38,bottom:-38,near:1,far:300}),Jn.shadow.bias=-5e-4,Jn.shadow.normalBias=.04,Jn.shadow.radius=3;let hh=new Pa(12374783,4998195,.15);nt.add(hh);let ri=new rs(16747068,60,0,2);ri.position.set(qn,1,ve),nt.add(ri),x.fireShadow&&(ri.castShadow=!0,ri.shadow.mapSize.set(512,512),ri.shadow.bias=-.004,ri.shadow.camera.near=.3,ri.shadow.camera.far=22,ri.shadow.radius=4);let uh=new rs(16754784,9,0,2);uh.position.set(Zn+2.4,2.4,ve),nt.add(uh);let Xa=new rs(16751178,6,0,2);Xa.position.set(Fn[2],3.4,ve),nt.add(Xa);let Ya=new rs(16747068,22,0,2);Ya.position.set(mi,.9,gi),nt.add(Ya);let qa=new rs(16749638,9,0,2);qa.position.set(-2.4,1.1,-19.4),nt.add(qa);let fh={time:{value:0}},$f=new Mn({uniforms:fh,transparent:!0,depthWrite:!1,blending:lr,vertexShader:`#include <common>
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
      }`});function Jf(u,p){let y=new fo,v=new gn(1,1);v.translate(0,.5,0),y.setIndex(v.index),y.setAttribute("position",v.attributes.position),y.setAttribute("uv",v.attributes.uv),y.setAttribute("off",new Bi(new Float32Array(u.flat()),4)),y.instanceCount=u.length;let b=new De(y,p);return b.frustumCulled=!1,b.renderOrder=3,nt.add(b),b}let Rr=[];for(let u=0;u<6;u++)Rr.push([qn+(o()-.5)*.7,.02,ve+(o()-.5)*.5,.7+o()*.4]);for(let u=0;u<3;u++)Rr.push([mi+(o()-.5)*.4,.02,gi+(o()-.5)*.4,.45+o()*.2]);for(let[u,p]of $l)Rr.push([u,3.25,p,.3]);Rr.push([-2.4,.66,-19.4,.32]),Jf(Rr,$f);let dh=new Ts({color:16734746});{let u=new De(new mr(.8,20).rotateX(-Math.PI/2),dh);u.scale.set(1.2,1,1),u.position.set(qn,.04,ve),nt.add(u);let p=u.clone();p.scale.set(.55,1,.55),p.position.set(mi,.04,gi),nt.add(p);let y=[];for(let b=0;b<6;b++)y.push(new tn(.07,.09,1.2,6).rotateZ(Math.PI/2-.18).rotateY(b*1.05).translate(qn,.14,ve));let v=new De(os(y),new ii({color:2759184,emissive:4198916,roughness:1}));nt.add(v)}let Za={time:{value:0},light:{value:1}},Kf=new Mn({uniforms:Za,transparent:!0,depthWrite:!1,vertexShader:`#include <common>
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
      }`});{let u=new gn(1,1),p=new fo;p.setIndex(u.index),p.setAttribute("position",u.attributes.position),p.setAttribute("uv",u.attributes.uv);let y=[],v=[];for(let T=0;T<26;T++)y.push(qn,1.2,ve,T/26),v.push(7.6,.4,9);for(let T=0;T<18;T++)y.push(qn+.5,Xe.ridge+1.4,ve,T/18),v.push(14,6,14);for(let T=0;T<14;T++)y.push(mi+1.5,Mr.ridge+1.3,gi,T/14),v.push(12,5,12);for(let[T,D]of Kl.slice(0,4))for(let L=0;L<6;L++)y.push(T,tt(T,D)+4.6,D,L/6),v.push(10,4,10);p.setAttribute("off",new Bi(new Float32Array(y),4)),p.setAttribute("rise",new Bi(new Float32Array(v),3)),p.instanceCount=y.length/4;let b=new De(p,Kf);b.frustumCulled=!1,b.renderOrder=4,nt.add(b)}let $a={time:{value:0},k:{value:1}};{let u=new Mn({uniforms:$a,transparent:!0,depthWrite:!1,blending:lr,side:ln,vertexShader:`#include <common>
#include <logdepthbuf_pars_vertex>
varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){vU=uv;vL=position.z;vN=normalMatrix*normal;vec4 mv=modelViewMatrix*vec4(position,1.);vV=mv.xyz;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`,fragmentShader:`#include <logdepthbuf_pars_fragment>
uniform float time,k;varying float vL;varying vec2 vU;varying vec3 vN,vV;void main(){
#include <logdepthbuf_fragment>
float a=(1.-smoothstep(0.,1.,vL))*smoothstep(0.,.08,vL);float e=smoothstep(0.,.25,vU.x)*smoothstep(1.,.75,vU.x);a*=smoothstep(.12,.85,abs(dot(normalize(vN),normalize(-vV))))*smoothstep(.6,3.,length(vV));gl_FragColor=vec4(vec3(1.,.86,.62)*a*e*.05*k,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`}),p=[],y=_i.clone().negate(),v=(b,T,D,L,I,B,H)=>{if(_i.x*B+_i.z*H<=.05)return;let G=Math.min(9,(T+I*.5)/Math.max(.15,-y.y))*1.15,J=new Le(L,I,1,1,1,1);J.translate(0,0,.5);let mt=J.attributes.position;for(let xt=0;xt<mt.count;xt++){let Gt=mt.getZ(xt);mt.setXYZ(xt,mt.getX(xt),mt.getY(xt),Gt)}let dt=new De(J,u),Xt=new Ne().lookAt(new O(0,0,0),y.clone().multiplyScalar(-1),new O(0,1,0));dt.quaternion.setFromRotationMatrix(Xt),dt.scale.set(1,1,G),dt.position.set(b,T,D),dt.renderOrder=2,nt.add(dt),p.push(dt)};for(let b of hs)b.x<6&&b.z<-4&&b.y<6&&v(b.x-b.nx*.3,b.y,b.z-b.nz*.3,b.w*.9,b.h*.85,b.nx,b.nz);v(Xe.x0+.45,4.9,ve,.7,1.2,-1,0),v(-4.4,1.9,Yn.z1-.45,.6,.9,0,1),v(-1.6,1.9,Yn.z1-.45,.6,.9,0,1),v(-4.4,1.9,Yn.z1-.45,.01,.01,0,1)}let ph=[];for(let u=0;u<160;u++)ph.push(qn-7+o()*14,.3+o()*4.5,ve-4+o()*8);let Ja=new ya(new je().setAttribute("position",new de(ph,3)),new to({color:16767392,size:.022,transparent:!0,opacity:.55,depthWrite:!1,blending:lr}));nt.add(Ja);let Kn=t.stops.filter(u=>vr[u.id]),Ka=[],jf=new ii({color:15909198,emissive:13144090,emissiveIntensity:1.4,roughness:.3,metalness:.4});Kn.forEach((u,p)=>{let[[y,v],[b,T,D]]=vr[u.id],L=b-y,I=D-v,B=Math.hypot(L,I),H=new De(new Aa(.16),jf),G=y+L/B*1.8,J=v+I/B*1.8;H.position.set(G,tt(G,J)+2.05,J),H.userData.i=p,H.userData.y=H.position.y,nt.add(H),Ka.push(H)});let Et={x:70,z:6,yaw:Math.PI/2,pitch:0,vx:0,vz:0},vn={yaw:Et.yaw,pitch:0},Qf=(u,p)=>u>Xe.ix0-.1&&u<Xe.ix0+go&&p>Xe.iz0&&p<Xe.iz1,ja=(u,p)=>1.62+(Qf(u,p)?.32:0)+tt(u,p);function td(u,p){for(let b=0;b<2;b++){for(let[T,D,L,I,B]of Xn){let H=L-T,G=I-D,J=H*H+G*G||1e-6,mt=Bn(((u-T)*H+(p-D)*G)/J,0,1),dt=T+H*mt,Xt=D+G*mt,xt=u-dt,Gt=p-Xt,be=Math.hypot(xt,Gt),oe=.32+B;be<oe&&be>1e-6&&(u=dt+xt/be*oe,p=Xt+Gt/be*oe)}for(let[T,D,L]of Ae){let I=u-T,B=p-D,H=Math.hypot(I,B),G=.32+L;H<G&&H>1e-6&&(u=T+I/H*G,p=D+B/H*G)}}let v=Math.hypot(u,p);return v>260&&(u*=260/v,p*=260/v),[u,p]}let ed=(u,p,y,v)=>Xn.some(([b,T,D,L,I])=>{let B=(y-u)*(L-T)-(v-p)*(D-b);if(Math.abs(B)<1e-9)return!1;let H=((b-u)*(L-T)-(T-p)*(D-b))/B,G=((b-u)*(v-p)-(T-p)*(y-u))/B;return H>0&&H<1&&G>=0&&G<=1&&I>.1}),_e=null,Se=null,xi=!0;function Cr(){if(_e){xi&&_e.state==="suspended"&&_e.resume();return}if(!xi)return;try{_e=new(window.AudioContext||window.webkitAudioContext)}catch{return}let u=_e.sampleRate,p=_e.createBuffer(1,u*4,u),y=p.getChannelData(0),v=0,b=0,T=0;for(let J=0;J<y.length;J++){let mt=Math.random()*2-1;v=.99765*v+mt*.099,b=.963*b+mt*.2965,T=.57*T+mt*1.0527,y[J]=(v+b+T+mt*.1848)*.2}let D=_e.createGain();D.gain.value=.9,D.connect(_e.destination);let L=(J,mt,dt="bandpass")=>{let Xt=_e.createBufferSource();Xt.buffer=p,Xt.loop=!0,Xt.playbackRate.value=.5+Math.random()*.1;let xt=_e.createBiquadFilter();xt.type=dt,xt.frequency.value=J,xt.Q.value=mt;let Gt=_e.createGain();return Gt.gain.value=0,Xt.connect(xt),xt.connect(Gt),Gt.connect(D),Xt.start(),{g:Gt,f:xt}},I=L(500,.6),B=L(260,.4,"lowpass"),H=L(180,.7,"lowpass"),G=[L(420,1.4),L(950,1.6)];Se={wind:I,sea:B,rumble:H,master:D,talk:G,crackT:0,harpT:2,note:0,talkT:0,larkT:3,larkOn:0,gullT:4,bleatT:5,barkT:6}}function nd(u){let p=.02+Math.random()*.05,y=_e.createBuffer(1,Math.ceil(_e.sampleRate*p),_e.sampleRate),v=y.getChannelData(0);for(let L=0;L<v.length;L++)v[L]=(Math.random()*2-1)*Math.pow(1-L/v.length,3);let b=_e.createBufferSource();b.buffer=y;let T=_e.createBiquadFilter();T.type="highpass",T.frequency.value=900+Math.random()*2500;let D=_e.createGain();D.gain.value=u*(.2+Math.random()*.5),b.connect(T),T.connect(D),D.connect(Se.master),b.start()}function Mo(u,p,y,v,b,T,D=2,L=0){let I=_e.currentTime,B=_e.createOscillator(),H=_e.createGain(),G=_e.createBiquadFilter();if(B.type=u,B.frequency.setValueAtTime(p,I),B.frequency.exponentialRampToValueAtTime(y,I+v*.7),L){let J=_e.createOscillator(),mt=_e.createGain();J.frequency.value=7+Math.random()*2,mt.gain.value=L,J.connect(mt),mt.connect(B.frequency),J.start(I),J.stop(I+v+.05)}G.type="bandpass",G.frequency.value=T||p,G.Q.value=D,H.gain.setValueAtTime(0,I),H.gain.linearRampToValueAtTime(b,I+Math.min(.03,v*.2)),H.gain.exponentialRampToValueAtTime(5e-4,I+v),B.connect(G),G.connect(H),H.connect(Se.master),B.start(I),B.stop(I+v+.05)}let mh=[146.83,164.81,174.61,196,220,246.94,261.63,293.66,329.63,349.23,392],gh=[7,5,4,5,7,7,8,7,5,4,2,4,5,4,2,0,2,4,5,7,5,4,2,4];function _h(u,p){let y=_e.sampleRate,v=Math.round(y/u),b=Math.ceil(y*2.6),T=_e.createBuffer(1,b,y),D=T.getChannelData(0),L=new Float32Array(v);for(let J=0;J<v;J++)L[J]=Math.random()*2-1;let I=0;for(let J=0;J<b;J++){let mt=(I+1)%v,dt=(L[I]+L[mt])*.4985;D[J]=L[I],L[I]=dt,I=mt}let B=_e.createBufferSource();B.buffer=T;let H=_e.createGain();H.gain.value=p;let G=_e.createBiquadFilter();G.type="lowpass",G.frequency.value=2600,B.connect(G),G.connect(H),H.connect(Se.master),B.start()}function id(u){if(!_e||!Se)return;let p=.07+Math.random()*.04,y=_e.createBuffer(1,Math.ceil(_e.sampleRate*p),_e.sampleRate),v=y.getChannelData(0);for(let L=0;L<v.length;L++)v[L]=(Math.random()*2-1)*Math.pow(1-L/v.length,u>.5?5:2.2);let b=_e.createBufferSource();b.buffer=y;let T=_e.createBiquadFilter();T.type=u>.5?"bandpass":"lowpass",T.frequency.value=u>.5?700+Math.random()*300:420+Math.random()*380,T.Q.value=u>.5?1.6:.7;let D=_e.createGain();D.gain.value=(u>.5?.2:.15)*(.75+Math.random()*.4),b.connect(T),T.connect(D),D.connect(Se.master),b.start()}function sd(u){if(!_e||!Se)return;let p=_e.currentTime,y=Vi,v=Math.hypot(Et.x-qn,Et.z-ve),b=Math.hypot(Et.x-mi,Et.z-gi),T=Math.max(Pr?Bn(1.4-v/9,0,1):0,Bn(1-b/7,0,1)*(ic?1:.3));if(Se.wind.g.gain.setTargetAtTime((1-y*.8)*(.32+.18*Math.sin(p*.23)+.1*Math.sin(p*.71)),p,.4),Se.wind.f.frequency.setTargetAtTime(380+160*Math.sin(p*.17),p,.5),Se.sea.g.gain.setTargetAtTime((1-y*.7)*(.25+.15*Math.sin(p*.45)),p,.5),Se.rumble.g.gain.setTargetAtTime(T*.7,p,.3),Se.crackT-=u,Se.crackT<0&&T>.02&&(nd(T),Se.crackT=Math.random()*.22),Se.talkT-=u,Se.talkT<0){Se.talkT=.1+Math.random()*.16;let I=Pr?.3:0;Se.talk[0].g.gain.setTargetAtTime(I*(.25+Math.random()*.75),p,.05),Se.talk[1].g.gain.setTargetAtTime(I*.45*Math.random(),p,.04)}let D=1-y;if(D>.3){if(Se.larkT-=u,Se.larkT<0&&(Se.larkOn<=0&&(Se.larkOn=1.5+Math.random()*3),Se.larkOn-=u,Mo("sine",2600+Math.random()*2600,2600+Math.random()*3200,.05+Math.random()*.06,.022*D,0,.7),Se.larkT=Se.larkOn>0?.05+Math.random()*.09:2.5+Math.random()*5),Se.gullT-=u,Se.gullT<0){let B=1+(Math.random()*3|0);for(let H=0;H<B;H++)setTimeout(()=>_e&&Mo("sawtooth",760,1250,.32,.028*D,1500,3),H*380);Se.gullT=7+Math.random()*12}let I=Math.hypot(Et.x+82,Et.z-58);if(Se.bleatT-=u,Se.bleatT<0){let B=Bn(1.3-I/90,0,1)*D;B>.02&&Mo("sawtooth",290+Math.random()*60,250+Math.random()*40,.7,.05*B,1e3,2.5,18),Se.bleatT=4+Math.random()*9}}let L=Math.hypot(Et.x-33,Et.z-20);if(Se.barkT-=u,Se.barkT<0){let I=Bn(1.2-L/60,0,1)*(1-y*.7);if(I>.03){let B=1+(Math.random()*3|0);for(let H=0;H<B;H++)setTimeout(()=>_e&&Mo("square",420,240,.16,.045*I,700,1.5),H*260)}Se.barkT=8+Math.random()*16}if(Pr&&(Se.harpT-=u,Se.harpT<0)){let I=gh[Se.note++%gh.length],B=Bn(1.2-Math.hypot(Et.x+17.3,Et.z+13.6)/12,.15,1)*.5;_h(mh[I],B),Se.note%4===1&&_h(mh[Math.max(0,I-4)]/2,B*.55),Se.harpT=(Se.note%8===0?1.1:.52)*(1+(Math.random()-.5)*.08)}}let wi=document.createElement("div");wi.className="ll-ui";let oi=u=>String(u).replace(/[&<>"]/g,p=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[p]);wi.innerHTML='<div class="ll-panel" hidden><p class="ll-n"></p><h2 tabindex="-1"></h2><div class="ll-txt"></div><p class="ll-src"></p><div class="ll-btns"><button type="button" class="btn" data-k="prev">\u2190 '+oi(n(t.ui.prev))+'</button><button type="button" class="btn solid" data-k="next">'+oi(n(t.ui.next))+' \u2192</button><button type="button" class="ll-x" data-k="close" aria-label="'+oi(n(t.ui.close))+'">\xD7</button></div></div><div class="ll-bar"><button type="button" class="btn solid" data-k="tour">'+oi(n(t.ui.tour))+' \u2192</button><button type="button" class="btn" data-k="snd" aria-pressed="'+xi+'"></button><button type="button" class="btn" data-k="fs">'+oi(n(t.ui.fs))+'</button><span class="ll-help">'+oi(n(r?t.ui.helpTouch:t.ui.help))+'</span></div><canvas class="ll-plan" width="200" height="160" aria-hidden="true"></canvas><div class="ll-stick" aria-hidden="true"><i></i></div><div class="ll-fade"></div>',i.appendChild(wi);let vi=wi.querySelector(".ll-panel"),ds=wi.querySelector(".ll-stick"),xh=ds.querySelector("i"),vh=wi.querySelector(".ll-fade"),yh=wi.querySelector('[data-k="snd"]'),Mh=()=>{yh.textContent=(xi?"\u266A ":"")+n(xi?t.ui.soundOff:t.ui.soundOn),yh.setAttribute("aria-pressed",xi)};Mh();let ai=-1,Qa=-1,ze=null;function Sh(u){ai=u;let p=Kn[u];vi.hidden=!1,vi.scrollTop=0,vi.querySelector(".ll-n").textContent=n(t.ui.stop).replace("{n}",u+1).replace("{of}",Kn.length),vi.querySelector("h2").textContent=n(p.t),vi.querySelector(".ll-txt").innerHTML=n(p.p).map(v=>"<p>"+oi(v)+"</p>").join("");let y=vi.querySelector(".ll-src");y.innerHTML=p.src&&p.src.length?oi(n(t.ui.sources))+": "+p.src.map(v=>v.url?`<a href="${oi(v.url)}" target="_blank" rel="noopener">${oi(n(v.t))}</a>`:oi(n(v.t))).join(" \xB7 "):"",vi.querySelector('[data-k="prev"]').disabled=u===0,vi.querySelector('[data-k="next"]').textContent=(u===Kn.length-1?n(t.ui.again):n(t.ui.next))+" \u2192"}let So=!1;function ps(u,p){Et.fov=0,u=(u+Kn.length)%Kn.length;let[[y,v],[b,T,D]]=vr[Kn[u].id],L=Math.atan2(-(b-y),-(D-v)),I=Math.atan2(T-ja(y,v),Math.hypot(b-y,D-v)),B=L-Et.yaw;for(;B>Math.PI;)B-=2*Math.PI;for(;B<-Math.PI;)B+=2*Math.PI;let H=p||a||ed(Et.x,Et.z,y,v)||Math.hypot(y-Et.x,v-Et.z)>90;ze={t:0,dur:H?.9:Math.min(3.4,1+Math.hypot(y-Et.x,v-Et.z)/12),jump:H,from:{...Et},to:{x:y,z:v,yaw:Et.yaw+B,pitch:I}},p&&(Object.assign(Et,ze.to),vn.yaw=Et.yaw,vn.pitch=Et.pitch,ze=null,So=!0),Sh(u),Qa=-1}wi.addEventListener("click",u=>{let p=u.target.closest("button");if(!p)return;let y=p.dataset.k;y==="tour"||y==="next"?ps(ai+1):y==="prev"?ps(ai-1):y==="close"?(vi.hidden=!0,Qa=ai,l.focus({preventScroll:!0})):y==="snd"?(xi=!xi,Mh(),xi?_e?_e.resume():Cr():_e&&_e.suspend()):y==="fs"&&(document.fullscreenElement?document.exitFullscreen():i.requestFullscreen&&i.requestFullscreen().catch(()=>{}))});let tc=wi.querySelector(".ll-plan"),Re=tc.getContext("2d"),bh=1.85,Fs=(u,p)=>[100+u*bh,80+p*bh*1];function rd(){Re.clearRect(0,0,200,160),Re.fillStyle="rgba(8,10,16,.62)",Re.fillRect(0,0,200,160),Re.strokeStyle="rgba(230,220,200,.75)",Re.lineWidth=2.2,Re.beginPath(),us.forEach(([y,v],b)=>{let[T,D]=Fs(y,v);b?Re.lineTo(T,D):Re.moveTo(T,D)}),Re.closePath(),Re.stroke(),Re.fillStyle="rgba(230,220,200,.45)";for(let y of ie){if(y[2]-y[0]>40)continue;let[v,b]=Fs(y[0],y[1]),[T,D]=Fs(y[2],y[3]);Re.fillRect(v,b,T-v,D-b)}Kn.forEach((y,v)=>{let[[b,T]]=vr[y.id];if(Math.abs(b)>50||Math.abs(T)>40)return;let[D,L]=Fs(b,T);Re.fillStyle=v===ai?"#fff":"#f2c14e",Re.beginPath(),Re.arc(D,L,3.2,0,7),Re.fill()});let[u,p]=Fs(Bn(Et.x,-52,52),Bn(Et.z,-42,42));Re.save(),Re.translate(u,p),Re.rotate(-Et.yaw),Re.fillStyle="#e8483f",Re.beginPath(),Re.moveTo(0,-7),Re.lineTo(5,5),Re.lineTo(0,2),Re.lineTo(-5,5),Re.closePath(),Re.fill(),Re.restore(),Re.fillStyle="rgba(230,220,200,.85)",Re.font="600 10px system-ui, sans-serif",Re.fillText(e?"G":"N",188,14),Re.beginPath(),Re.moveTo(191,18),Re.lineTo(191,30),Re.strokeStyle="rgba(230,220,200,.85)",Re.lineWidth=1.2,Re.stroke()}tc.addEventListener("click",u=>{let p=tc.getBoundingClientRect(),y=(u.clientX-p.left)/p.width*200,v=(u.clientY-p.top)/p.height*160,b=-1,T=14;Kn.forEach((D,L)=>{let[[I,B]]=vr[D.id],[H,G]=Fs(I,B),J=Math.hypot(H-y,G-v);J<T&&(T=J,b=L)}),b>=0&&ps(b)});let Cn={};l.addEventListener("keydown",u=>{let p=u.key.toLowerCase();["w","a","s","d","arrowup","arrowdown","arrowleft","arrowright","q","e","shift"].includes(p)&&(Cn[p]=1,u.preventDefault(),ze=null),p==="n"&&ps(ai+1),Cr()}),l.addEventListener("keyup",u=>{Cn[u.key.toLowerCase()]=0}),l.addEventListener("blur",()=>{for(let u in Cn)Cn[u]=0});let ci=null,Eh=new Ua,wh=new Mt;l.addEventListener("pointerdown",u=>{ci={id:u.pointerId,x:u.clientX,y:u.clientY,moved:0},l.setPointerCapture(u.pointerId),l.focus({preventScroll:!0}),Cr()}),l.addEventListener("pointermove",u=>{if(!ci||ci.id!==u.pointerId)return;let p=u.clientX-ci.x,y=u.clientY-ci.y;ci.x=u.clientX,ci.y=u.clientY,ci.moved+=Math.abs(p)+Math.abs(y);let v=u.pointerType==="touch"?.0062:.0045;ze&&(vn.yaw=Et.yaw,vn.pitch=Et.pitch,ze=null),vn.yaw+=p*v,vn.pitch=Bn(vn.pitch+y*v,-1.25,1.25)}),l.addEventListener("pointerup",u=>{if(ci&&ci.moved<6){let p=l.getBoundingClientRect();wh.set((u.clientX-p.left)/p.width*2-1,-(u.clientY-p.top)/p.height*2+1),Eh.setFromCamera(wh,it);let y=Eh.intersectObjects(Ka)[0];y&&ps(y.object.userData.i)}ci=null});let Os={x:0,y:0},bo=null,Th=u=>{let p=ds.getBoundingClientRect(),y=p.left+p.width/2,v=p.top+p.height/2,b=(u.clientX-y)/(p.width/2),T=(u.clientY-v)/(p.height/2),D=Math.hypot(b,T);D>1&&(b/=D,T/=D),Os.x=b,Os.y=T,xh.style.transform=`translate(${b*34}px,${T*34}px)`};ds.addEventListener("pointerdown",u=>{bo=u.pointerId,ds.setPointerCapture(bo),Th(u),ze&&(vn.yaw=Et.yaw,vn.pitch=Et.pitch,ze=null),u.preventDefault(),Cr()}),ds.addEventListener("pointermove",u=>{u.pointerId===bo&&Th(u)});let Ah=()=>{bo=null,Os.x=Os.y=0,xh.style.transform=""};ds.addEventListener("pointerup",Ah),ds.addEventListener("pointercancel",Ah);let Rh={value:0};{let u=`uniform float ctime;
float csH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float csN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(csH(i),csH(i+vec2(1.,0.)),f.x),mix(csH(i+vec2(0.,1.)),csH(i+vec2(1.,1.)),f.x),f.y);}
float cloudShade(vec3 v){vec3 w=(vec4(v-viewMatrix[3].xyz,0.)*viewMatrix).xyz;vec2 p=(w.xz+ctime*vec2(-6.5,4.5))/520.+vec2(3.7,1.3);
float n=csN(p)*.55+csN(p*2.07+3.1)*.3+csN(p*4.3+7.7)*.15;return smoothstep(.55,.7,n);}
`,p=xe.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );",`getDirectionalLightInfo( directionalLight, directLight );
		directLight.color *= csh;`),y=new Set;nt.traverse(v=>{for(let b of[].concat(v.material||[])){if(!b.isMeshStandardMaterial||y.has(b))continue;y.add(b);let T=b.onBeforeCompile,D=T&&T!==Mi.prototype.onBeforeCompile?T.toString():"";b.onBeforeCompile=(L,I)=>{D&&T.call(b,L,I),L.uniforms.ctime=Rh,L.fragmentShader=u+L.fragmentShader.replace("#include <lights_fragment_begin>",`float cmask = cloudShade(-vViewPosition), csh = 1. - .72 * cmask;
`+p).replace("#include <aomap_fragment>",`reflectedLight.indirectDiffuse *= 1. - .3 * cmask; reflectedLight.indirectSpecular *= 1. - .3 * cmask;
#include <aomap_fragment>`)},b.customProgramCacheKey=()=>D+"|cs",b.needsUpdate=!0}})}function Eo(){let u=i.clientWidth,p=i.clientHeight;h.setSize(u,p,!1),it.aspect=u/p,it.updateProjectionMatrix()}Eo(),new ResizeObserver(Eo).observe(i);let ec=!0;new IntersectionObserver(u=>{ec=u[0].isIntersecting,ec&&(nc=performance.now())}).observe(i);let nc=performance.now(),en=0,Vi=0,Pr=!1,ic=!1,wo=0,To=0,sc=0,Ch=0,rc=new O,oc=new O;function Ph(u){if(requestAnimationFrame(Ph),!ec||document.hidden)return;let p=Math.min(.5,(u-nc)/1e3),y=Math.min(.05,p);nc=u,en+=y,p>.034?(wo+=p,To=0):p<.019&&(To+=p,wo=0),wo>1.2&&d>.6&&(d=Math.max(.6,d-.15),h.setPixelRatio(d),Eo(),wo=0),To>4&&d<f&&(d=Math.min(f,d+.1),h.setPixelRatio(d),Eo(),To=0);let v=0;if(ze){ze.t+=p/ze.dur;let H=ze.t>=1?1:(1-Math.cos(Math.PI*ze.t))/2;ze.jump?(vh.style.opacity=String(Math.sin(Math.min(1,ze.t)*Math.PI)),ze.t>=.5&&!ze.done&&(Object.assign(Et,ze.to),ze.done=!0,it.position.y=ja(Et.x,Et.z))):["x","z","yaw","pitch"].forEach(G=>{Et[G]=ze.from[G]+(ze.to[G]-ze.from[G])*H}),ze.t>=1&&(Object.assign(Et,ze.to),ze=null,vh.style.opacity="0"),vn.yaw=Et.yaw,vn.pitch=Et.pitch,Et.vx=Et.vz=0}else{let H=1-Math.exp(-y*16);Et.yaw+=(vn.yaw-Et.yaw)*H,Et.pitch+=(vn.pitch-Et.pitch)*H,(Cn.arrowleft||Cn.q)&&(vn.yaw+=1.8*y),(Cn.arrowright||Cn.e)&&(vn.yaw-=1.8*y);let G=Cn.shift?2.1:1,J=(Cn.w||Cn.arrowup?1:0)-(Cn.s||Cn.arrowdown?1:0)-Os.y,mt=(Cn.d?1:0)-(Cn.a?1:0)+Os.x,dt=Math.max(1,Math.hypot(J,mt));J/=dt,mt/=dt;let Xt=(-Math.sin(Et.yaw)*J+Math.cos(Et.yaw)*mt)*3.3*G,xt=(-Math.cos(Et.yaw)*J-Math.sin(Et.yaw)*mt)*3.3*G,Gt=1-Math.exp(-y*9);Et.vx+=(Xt-Et.vx)*Gt,Et.vz+=(xt-Et.vz)*Gt;let be=Math.hypot(Et.vx,Et.vz);be>.02&&([Et.x,Et.z]=td(Et.x+Et.vx*y,Et.z+Et.vz*y),v=Math.min(1,be/3.3)),Kn.forEach((oe,at)=>{let[[Ct,kt]]=vr[oe.id];at!==ai&&at!==Qa&&Math.hypot(Et.x-Ct,Et.z-kt)<1.8&&Sh(at)})}sc+=y*9*v;let b=Et.hy!=null?Et.hy:ja(Et.x,Et.z)+(a?0:Math.sin(sc)*.025*v);it.position.set(Et.x,it.position.y?it.position.y+(b-it.position.y)*Math.min(1,y*10):b,Et.z),it.rotation.set(Et.pitch,Et.yaw,0);let T=Et.fov||(s?68:60)-(ai>=0&&(Kn[ai].id==="wall"||Kn[ai].id==="sands")&&!ze?s?38:42:0);So&&(it.fov=T,it.updateProjectionMatrix(),So=!1),Math.abs(it.fov-T)>.05&&(it.fov+=(T-it.fov)*Math.min(1,y*2.5),it.updateProjectionMatrix());let D=me(Et.x,Et.z,-.3);Pr=ic=!1,D&&(Pr=Et.x>Xe.x0&&Et.x<Xe.x1&&Et.z>Xe.z0&&Et.z<Xe.z1,ic=Et.x>Mr.x0&&Et.x<Mr.x1&&Et.z>Mr.z0&&Et.z<Mr.z1),Vi+=((D?1:0)-Vi)*Math.min(1,y*2.2),h.toneMappingExposure=.62+Vi*.38;let L=1-Vi*.82;for(let H of Wt)H.envMapIntensity=L;hh.intensity=.15*L,Za.light.value=.35+(1-Vi)*.65,$a.k.value=.25+Vi*.45,rc.set(Et.x,0,Et.z);let I=76/x.shadow;oc.set(Math.round(rc.x/I)*I,0,Math.round(rc.z/I)*I),Jn.target.position.copy(oc),Jn.position.copy(oc).addScaledVector(_i,120),Jn.target.updateMatrixWorld();let B=1+Math.sin(en*11)*.07+Math.sin(en*23.7)*.05+(Math.random()-.5)*.09;ri.intensity=60*B,Ya.intensity=22*B,Xa.intensity=6*(1+Math.sin(en*13)*.08),qa.intensity=9*(1+Math.sin(en*9.3)*.07),ri.position.x=qn+Math.sin(en*7)*.05,ri.position.z=ve+Math.cos(en*9)*.05,dh.color.setRGB(1,.3+Math.sin(en*3)*.04,.08),fh.time.value=en,Za.time.value=en,eh.time.value=en,nh.time.value=en,sh.time.value=en,$a.time.value=en,Rh.value=en,Zf(en),Gf(y);{let H=Math.floor(sc/Math.PI);H!==Ch&&(Ch=H,v>.25&&id(Vi))}Ja.rotation.y=Math.sin(en*.05)*.02,Ja.position.y=Math.sin(en*.3)*.05,Ka.forEach((H,G)=>{H.rotation.y=en*1.4+G,H.position.y=H.userData.y+Math.sin(en*2+G)*.06,H.visible=G!==ai||!!ze}),sd(y),(en*10|0)%2===0&&rd(),h.render(nt,it)}i.classList.add("ready"),it.position.y=0,l.focus({preventScroll:!0}),xi&&Cr();let Ih={dem:X,ground:tt,goStop:(u,p)=>ps(u,p),renderer:h,me:Et,view:(u,p,y,v,b,T,D)=>{vi.hidden=!0,Et.fov=D||0,So=!0,ze=null,Et.x=u,Et.z=y,Et.hy=p,it.position.y=p,Et.yaw=vn.yaw=Math.atan2(-(v-u),-(T-y)),Et.pitch=vn.pitch=Math.atan2(b-p,Math.hypot(v-u,T-y))}};return requestAnimationFrame(Ph),setTimeout(()=>ps(0),300),window.LLYS3D=Ih,Ih}export{av as start};
/*! Bundled license information:

three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2023 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
