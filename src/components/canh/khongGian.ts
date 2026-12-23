import { BufferGeometry, Group, Line, LineBasicMaterial, Mesh, MeshStandardMaterial, SphereGeometry, Vector3 } from 'three';
import { chu, don, dung, MAU, type Canh } from './khung';

export interface TuState { diem: { tu: string; nhom: number; x: number[] }[]; chon: number; gan: number[]; mau: string[] }
export const tao = (c: HTMLCanvasElement): Canh<TuState> => dung<TuState>(c, { xa: 6.4, ngang: 0.5, cao: 0.32, nhin: [0, 0, 0] }, (scene) => {
  const nhom = new Group(); scene.add(nhom);
  return ({ diem, chon, gan, mau }) => {
    don(nhom);
    const giua = [0, 1, 2].map((k) => { const v = diem.map((d) => d.x[k]); return (Math.min(...v) + Math.max(...v)) / 2; });
    const P = diem.map((d) => new Vector3(d.x[0] - giua[0], d.x[2] - giua[2], giua[1] - d.x[1]).multiplyScalar(2.5));
    for (const j of gan) nhom.add(new Line(new BufferGeometry().setFromPoints([P[chon], P[j]]), new LineBasicMaterial({ color: MAU.hot })));
    diem.forEach((d, i) => {
      const nay = i === chon, ke = gan.includes(i), m = new Mesh(new SphereGeometry(nay ? 0.13 : 0.07, 18, 14), new MeshStandardMaterial({ color: nay ? MAU.hot : mau[d.nhom] }));
      m.position.copy(P[i]); nhom.add(m);
      const s = chu(d.tu, nay ? MAU.hot : ke ? MAU.trang : mau[d.nhom], nay ? 0.3 : ke ? 0.26 : 0.2); s.position.copy(P[i]).add(new Vector3(0, nay ? 0.27 : 0.18, 0)); nhom.add(s);
    });
  };
});
