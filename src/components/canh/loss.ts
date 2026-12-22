import { BufferGeometry, Color, Group, Line, LineBasicMaterial, LineSegments, Mesh, MeshBasicMaterial, MeshStandardMaterial, PlaneGeometry, SphereGeometry, Vector3, WireframeGeometry, Float32BufferAttribute, DoubleSide } from 'three';
import type { Surface } from '../../lib/algos/descent';
import { don, dung, MAU, type Canh } from './khung';

export interface LossState { s: Surface; path: [number, number, number][] }
const N = 56;
/** Cao độ ép lại bằng căn bậc hai để chỗ dốc đứng không che mất đáy */
export const cao = (s: Surface) => { let hi = 0, lo = Infinity; for (let i = 0; i <= 24; i++) for (let j = 0; j <= 24; j++) { const z = s.f(-3 + i / 4, -3 + j / 4); hi = Math.max(hi, z); lo = Math.min(lo, z); } return (z: number) => Math.sqrt(Math.max(0, Math.min(1.15, (z - lo) / (hi - lo)))) * 2.6; };
export const tao = (c: HTMLCanvasElement): Canh<LossState> => dung<LossState>(c, { xa: 10.5, ngang: 0.7, cao: 0.62, nhin: [0, 0.75, 0] }, (scene) => {
  const mat = new Group(), duong = new Group(); scene.add(mat, duong); let cu: Surface | null = null, h = (z: number) => z;
  return ({ s, path }) => {
    if (cu !== s) {
      cu = s; h = cao(s); don(mat);
      const g = new PlaneGeometry(6, 6, N, N); g.rotateX(-Math.PI / 2);
      const p = g.attributes.position, col: number[] = [], a = new Color('#1b3850'), b = new Color('#8cc8ff'), t = new Color();
      for (let i = 0; i < p.count; i++) { const y = h(s.f(p.getX(i), -p.getZ(i))); p.setY(i, y); t.lerpColors(a, b, Math.min(1, y / 2.6)); col.push(t.r, t.g, t.b); }
      g.setAttribute('color', new Float32BufferAttribute(col, 3)); g.computeVertexNormals();
      mat.add(new Mesh(g, new MeshStandardMaterial({ vertexColors: true, side: DoubleSide, roughness: 0.85, transparent: true, opacity: 0.94 })));
      const thua = new PlaneGeometry(6, 6, 14, 14); thua.rotateX(-Math.PI / 2); const q = thua.attributes.position; for (let i = 0; i < q.count; i++) q.setY(i, h(s.f(q.getX(i), -q.getZ(i))) + 0.012);
      mat.add(new LineSegments(new WireframeGeometry(thua), new LineBasicMaterial({ color: MAU.nen, transparent: true, opacity: 0.35 })));
    }
    don(duong);
    const kep = (v: number) => Math.max(-3.4, Math.min(3.4, v)), v = path.map(([x, y, z]) => new Vector3(kep(x), h(z) + 0.09, -kep(y)));
    if (v.length > 1) duong.add(new Line(new BufferGeometry().setFromPoints(v), new LineBasicMaterial({ color: MAU.trang })));
    v.forEach((q, i) => { const cuoi = i === v.length - 1, m = new Mesh(new SphereGeometry(cuoi ? 0.15 : 0.06, 20, 14), new MeshBasicMaterial({ color: cuoi ? MAU.hot : MAU.trang })); m.position.copy(q); duong.add(m); });
  };
});
