/** Khung chung cho các cảnh 3D: camera xoay bằng chuột, ngón tay hoặc phím mũi tên. Chỉ vẽ lại khi có gì thay đổi, không chạy vòng lặp nền. */
import { AmbientLight, CanvasTexture, DirectionalLight, PerspectiveCamera, Scene, Sprite, SpriteMaterial, SRGBColorSpace, Vector3, WebGLRenderer, type Mesh, type Object3D } from 'three';

export const MAU = { nen: '#14181b', hot: '#ff9d5c', zone: '#8cc8ff', trang: '#ffffff', mo: '#64717a', dem: '#1f262a' };
export interface Canh<S> { ve(s: S): void; xoay(dx: number, dy: number): void; gan(k: number): void; bo(): void }
export interface Goc { xa: number; ngang: number; cao: number; nhin?: [number, number, number] }

/** Nhãn chữ luôn quay mặt về phía người xem */
export function chu(text: string, mau: string = MAU.trang, to = 0.34): Sprite {
  const c = document.createElement('canvas'), g = c.getContext('2d')!, font = '600 48px "JetBrains Mono", monospace';
  g.font = font; c.width = Math.ceil(g.measureText(text).width) + 16; c.height = 64;
  g.font = font; g.fillStyle = mau; g.textBaseline = 'middle'; g.fillText(text, 8, 34);
  const map = new CanvasTexture(c); map.colorSpace = SRGBColorSpace;
  const s = new Sprite(new SpriteMaterial({ map, depthTest: false, transparent: true })); s.scale.set((c.width / 64) * to, to, 1); s.renderOrder = 9;
  return s;
}
export function don(o: Object3D) {
  o.traverse((x) => { const m = x as Mesh; m.geometry?.dispose(); for (const k of [m.material ?? []].flat()) { (k as SpriteMaterial).map?.dispose(); k.dispose(); } });
  o.clear();
}

export function dung<S>(canvas: HTMLCanvasElement, goc: Goc, dat: (scene: Scene) => (s: S) => void): Canh<S> {
  const r = new WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: false }), scene = new Scene(), cam = new PerspectiveCamera(38, 1, 0.1, 200), nhin = new Vector3(...(goc.nhin ?? [0, 0, 0]));
  r.setClearColor(MAU.nen); r.setPixelRatio(Math.min(2, devicePixelRatio));
  scene.add(new AmbientLight('#ffffff', 1.7)); const den = new DirectionalLight('#ffffff', 1.9); den.position.set(3, 8, 5); scene.add(den);
  let { xa, ngang, cao } = goc, cho = 0;
  const capNhat = dat(scene);
  const ve = () => { cho = 0; const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return; r.setSize(w, h, false); cam.aspect = w / h;
    const xaHon = w < h * 1.2 ? 1.25 : 1; cam.position.set(Math.sin(ngang) * Math.cos(cao) * xa * xaHon, Math.sin(cao) * xa * xaHon, Math.cos(ngang) * Math.cos(cao) * xa * xaHon).add(nhin); cam.lookAt(nhin); cam.updateProjectionMatrix(); r.render(scene, cam); };
  const hen = () => { cho ||= requestAnimationFrame(ve); };
  const ro = new ResizeObserver(hen); ro.observe(canvas);
  return {
    ve(s) { capNhat(s); hen(); },
    xoay(dx, dy) { ngang -= dx; cao = Math.max(-0.2, Math.min(1.5, cao + dy)); hen(); },
    gan(k) { xa = Math.max(goc.xa * 0.45, Math.min(goc.xa * 1.8, xa * k)); hen(); },
    bo() { ro.disconnect(); cancelAnimationFrame(cho); don(scene); r.dispose(); },
  };
}
