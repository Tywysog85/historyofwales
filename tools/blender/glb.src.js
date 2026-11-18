// local only: the Dinefwr court plus a GLB exporter, for rendering it in Blender (not shipped)
import * as THREE from "three";
import { GLTFExporter } from "three/examples/jsm/exporters/GLTFExporter.js";
export { start } from "../court-dinefwr.src.js";
window.__glb = async (scene, keep) => {
  const root = new THREE.Group(); const skip = [];
  scene.traverse((o) => { if (!o.isMesh && !o.isInstancedMesh) return; const m = Array.isArray(o.material) ? o.material[0] : o.material;
    if (!o.visible || (m && (m.isShaderMaterial || m.isSpriteMaterial || m.isPointsMaterial || (window.__noBasic && m.isMeshBasicMaterial))) || o.isSprite || o.isPoints) skip.push(o); });
  const hidden = skip.map((o) => { const v = o.visible; o.visible = false; return [o, v]; });
  const ok = (im) => im && (im instanceof HTMLImageElement || im instanceof HTMLCanvasElement || im instanceof ImageBitmap || im instanceof OffscreenCanvas);
  const undo = []; scene.traverse((o) => { if (!o.material) return; (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => {
    for (const k of Object.keys(m)) { const t = m[k]; if (t && t.isTexture && !ok(t.image)) { undo.push([m, k, t]); m[k] = null; } } }); });
  const r = await new GLTFExporter().parseAsync(scene, { binary: true, onlyVisible: true, maxTextureSize: 2048 });
  undo.forEach(([m, k, t]) => { m[k] = t; });
  hidden.forEach(([o, v]) => o.visible = v);
  return { bytes: Array.from(new Uint8Array(r)), skipped: skip.map((o) => (o.name || o.type) + ":" + (o.material && o.material.type)) };
};
