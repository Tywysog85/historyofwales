/* Soft shadow in the corners for the 3D courts: screen-space ambient occlusion (N8AO, CC0, vendored in tools/vendor/n8ao),
   so the light gathers less where walls meet the ground, under eaves and benches, between rafters and round people's feet.
   The scene is drawn off screen exactly as it would be to the screen (tone mapping and sRGB applied as it is drawn, by
   marking N8AO's picture as one the renderer treats like the screen), so the sky and the hand-written shaders keep their
   colours; then a soft glow is laid round the brightest lights (bloom), then the edges are smoothed (SMAA, since the browser's own antialiasing does not reach a picture drawn off screen). Used on larger screens only; phones keep the plain renderer.
   If frames stay slow, the court turns it off (off()) before it lowers the resolution.

   softlight({ THREE, renderer, scene, camera, radius, intensity }) -> { render(), size(w, h, dpr), off(), on, keep } */
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { SMAAPass } from "three/examples/jsm/postprocessing/SMAAPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { N8AOPass } from "./vendor/n8ao/N8AO.js";

export function softlight({ THREE, renderer, scene, camera, radius = 1.3, intensity = 3.0 }) {
  const composer = new EffectComposer(renderer);
  const ao = new N8AOPass(scene, camera, 2, 2);
  Object.assign(ao.configuration, { aoRadius: radius, distanceFalloff: 1.0, intensity, gammaCorrection: false, halfRes: true, color: new THREE.Color(0, 0, 0) });
  ao.setQualityMode("Medium");
  composer.addPass(ao);
  // tone map and encode while drawing the scene, as the screen would (three.js does this only for the screen or XR targets)
  const asScreen = () => { const t = ao.beautyRenderTarget; if (!t.isXRRenderTarget) { t.isXRRenderTarget = true; t.texture.colorSpace = renderer.outputColorSpace; } };
  asScreen();
  // a soft glow round the brightest things only (the fire, the flames of the torches, the sun on water), as a camera sees them
  const bloom = new UnrealBloomPass(new THREE.Vector2(2, 2), .28, .45, .93);
  composer.addPass(bloom);
  const smaa = new SMAAPass(2, 2);
  composer.addPass(smaa);
  const api = {
    on: true, pass: ao,
    render() { if (api.on) { asScreen(); composer.render(); } else renderer.render(scene, camera); },
    size(w, h, dpr) { composer.setPixelRatio(dpr); composer.setSize(w, h); },
    off() { if (!api.keep) api.on = false; },   // keep: for making the still pictures on a slow computer
  };
  return api;
}
