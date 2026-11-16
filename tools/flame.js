/* Fire for the 3D courts and Llys Rhosyr (Ifan: "make the fires more realistic").
   Each fire is a few cards that always face you, drawn by a shader: tongues of flame narrowing as they rise, torn by two
   layers of rising noise, white-yellow at the heart, orange, then deep red at the edges, with a hint of blue at the root;
   a soft glow round it; and sparks that rise, drift, cool and go out. All fires share one draw call for the flames, one
   for the glow and one for the sparks. Additive, not lit, no depth writes; the log depth chunks are there because both
   engines use a logarithmic depth buffer.

   flames(THREE, scene, { small }) -> { add(x, y, z, size), update(time) } */
const NOISE = `float fh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float fn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(fh(i),fh(i+vec2(1,0)),f.x),mix(fh(i+vec2(0,1)),fh(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*fn(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}`;

const CARD_V = `#include <common>
#include <logdepthbuf_pars_vertex>
attribute vec4 off;attribute float seed;varying vec2 vU;varying float vS;
void main(){vU=uv;vS=seed;vec4 mv=modelViewMatrix*vec4(off.xyz,1.);mv.xy+=position.xy*off.w;gl_Position=projectionMatrix*mv;
#include <logdepthbuf_vertex>
}`;

const FLAME_F = `#include <logdepthbuf_pars_fragment>
uniform float time;varying vec2 vU;varying float vS;
${NOISE}
void main(){
#include <logdepthbuf_fragment>
  vec2 p=vU;p.x-=.5;float t=time*1.5+vS*31.;
  float n1=fbm(vec2(p.x*3.2+vS*7.,p.y*2.4-t*1.9)),n2=fbm(vec2(p.x*7.5-vS*3.,p.y*5.5-t*3.4));
  float turb=n1*.65+n2*.35;
  float sway=(fn(vec2(t*.7,vS*5.))-.5)*.22*p.y*p.y;            // the whole flame leans and sways
  float w=.36*(1.-pow(p.y,1.25))*(.6+.4*smoothstep(0.,.22,p.y));  // narrow at the root, widest low down, to a point
  float body=w-abs(p.x-sway+(turb-.5)*.3*p.y)-(turb-.42)*.32*p.y;
  float a=smoothstep(0.,.1,body)*smoothstep(1.,.5,p.y+(turb-.5)*.55);
  float core=smoothstep(.05,.22,body)*(1.-p.y*.9);
  vec3 c=mix(vec3(.75,.1,.01),vec3(1.,.42,.06),smoothstep(0.,.12,body));
  c=mix(c,vec3(1.,.86,.52),core);
  c+=vec3(.02,.06,.3)*smoothstep(.14,0.,p.y)*smoothstep(.02,.08,body);
  gl_FragColor=vec4(c*a*1.7,a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;

const GLOW_F = `#include <logdepthbuf_pars_fragment>
uniform float time;varying vec2 vU;varying float vS;
void main(){
#include <logdepthbuf_fragment>
  vec2 p=vU-vec2(.5,.38);float d=length(p*vec2(1.,.8));
  float k=.9+.1*sin(time*9.+vS*20.)+.06*sin(time*23.+vS*7.);
  float a=pow(max(0.,1.-d*2.),2.2)*.16*k;
  gl_FragColor=vec4(vec3(1.,.45,.12)*a,a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;

const SPARK_V = `#include <common>
#include <logdepthbuf_pars_vertex>
uniform float time,scale;attribute vec4 off;attribute vec3 rnd;varying float vA;
void main(){
  float life=fract(time*(.35+rnd.x*.4)+rnd.y);
  vec3 p=off.xyz;float s=off.w;
  p.y+=life*life*.6*s+life*1.9*s;
  p.x+=sin(life*6.+rnd.z*20.)*.25*s*life+(rnd.z-.5)*.5*s*life;
  p.z+=cos(life*5.+rnd.x*20.)*.25*s*life+(rnd.x-.5)*.5*s*life;
  vA=(1.-life)*smoothstep(0.,.08,life)*step(.35,fract(rnd.y*7.+floor(time*(.35+rnd.x*.4)+rnd.y)*.37));
  vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;
  gl_PointSize=scale*(.035+.03*rnd.z)/-mv.z;
#include <logdepthbuf_vertex>
}`;
const SPARK_F = `#include <logdepthbuf_pars_fragment>
varying float vA;
void main(){
#include <logdepthbuf_fragment>
  float d=length(gl_PointCoord-.5);float a=smoothstep(.5,.1,d)*vA;
  gl_FragColor=vec4(vec3(1.,.55,.18)*a*1.6,a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;

export function flames(THREE, scene, { small = false } = {}) {
  const U = { time: { value: 0 }, scale: { value: 600 } };
  const mat = (f) => new THREE.ShaderMaterial({ uniforms: U, vertexShader: CARD_V, fragmentShader: f, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
  const flameM = mat(FLAME_F), glowM = mat(GLOW_F);
  const sparkM = new THREE.ShaderMaterial({ uniforms: U, vertexShader: SPARK_V, fragmentShader: SPARK_F, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
  const flame = [], glow = [], sparks = [];
  let built = null;
  const rand = Math.random;
  function add(x, y, z, size = 1) {
    const n = size > 1.4 ? 7 : size > .6 ? 5 : 3;
    for (let i = 0; i < n; i++) {
      const r = (i ? .22 : 0) * size, a = rand() * 6.3, k = i ? .55 + rand() * .4 : 1;
      flame.push([x + Math.cos(a) * r, y - .02, z + Math.sin(a) * r, size * 1.05 * k, rand()]);
    }
    glow.push([x, y - .3 * size, z, size * 3.2, rand()]);
    const ns = small ? 6 : size > 1.4 ? 26 : size > .6 ? 14 : 4;
    for (let i = 0; i < ns; i++) sparks.push([x + (rand() - .5) * .3 * size, y + .2 * size, z + (rand() - .5) * .3 * size, size, rand(), rand(), rand()]);
    if (built) build();
  }
  function cards(list, m, old) {
    if (old) { scene.remove(old); old.geometry.dispose(); }
    if (!list.length) return null;
    const g = new THREE.InstancedBufferGeometry(), q = new THREE.PlaneGeometry(1, 1); q.translate(0, .5, 0);
    g.setIndex(q.index); g.setAttribute("position", q.attributes.position); g.setAttribute("uv", q.attributes.uv);
    g.setAttribute("off", new THREE.InstancedBufferAttribute(new Float32Array(list.flatMap((f) => f.slice(0, 4))), 4));
    g.setAttribute("seed", new THREE.InstancedBufferAttribute(new Float32Array(list.map((f) => f[4])), 1)); g.instanceCount = list.length;
    const me = new THREE.Mesh(g, m); me.frustumCulled = false; me.renderOrder = 3; scene.add(me); return me;
  }
  function build() {
    built = built || {};
    built.glow = cards(glow, glowM, built.glow); built.flame = cards(flame, flameM, built.flame);
    if (built.sparks) { scene.remove(built.sparks); built.sparks.geometry.dispose(); }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(new Float32Array(sparks.length * 3), 3));
    g.setAttribute("off", new THREE.Float32BufferAttribute(new Float32Array(sparks.flatMap((s) => s.slice(0, 4))), 4));
    g.setAttribute("rnd", new THREE.Float32BufferAttribute(new Float32Array(sparks.flatMap((s) => s.slice(4))), 3));
    const pts = new THREE.Points(g, sparkM); pts.frustumCulled = false; pts.renderOrder = 4; scene.add(pts); built.sparks = pts;
  }
  return {
    add,
    build,
    update(time, renderer) { U.time.value = time; if (renderer) U.scale.value = renderer.domElement.height * .9; if (!built && flame.length) build(); },
  };
}
