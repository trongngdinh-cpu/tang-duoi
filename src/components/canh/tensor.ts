import { BoxGeometry, EdgesGeometry, Group, LineBasicMaterial, LineSegments, Mesh, MeshStandardMaterial } from 'three';
import { chu as ghi, type Lop } from '../../lib/algos/tensor';
import { chu, don, dung, MAU, type Canh } from './khung';

export interface TensorState { lop: Lop[]; at: number }
const dai = (n: number) => 0.14 + Math.log2(Math.max(1, n)) * 0.24;
export const tao = (c: HTMLCanvasElement): Canh<TensorState> => dung<TensorState>(c, { xa: 11, ngang: -0.4, cao: 0.34, nhin: [0, 0, 0] }, (scene) => {
  const nhom = new Group(); scene.add(nhom);
  return ({ lop, at }) => {
    don(nhom);
    // Chiều cuối vẽ thành bề cao, chiều kế cuối thành bề sâu, số kênh thành số tấm xếp cạnh nhau
    const co = lop.map(({ shape: s }) => ({ cao: dai(s.at(-1)!), sau: dai(s.at(-2) ?? 1), tam: s.length === 3 ? Math.min(s[0], 8) : 1 })), rong = co.map((x) => (x.tam > 1 ? x.tam * 0.12 : 0.16)), cach = 0.72, tong = rong.reduce((a, b) => a + b, 0) + cach * (lop.length - 1);
    nhom.scale.setScalar(Math.min(1.75, 8.4 / tong)); // vừa khung, nhiều lớp hay ít lớp cũng to như nhau
    let x = -tong / 2;
    lop.forEach((l, i) => {
      const { cao, sau, tam } = co[i], now = i === at, qua = i < at;
      for (let k = 0; k < tam; k++) {
        const g = new BoxGeometry(tam > 1 ? 0.07 : 0.16, cao, sau), m = new Mesh(g, new MeshStandardMaterial({ color: now ? MAU.hot : qua ? '#4f86b5' : MAU.dem, transparent: true, opacity: now ? 0.95 : qua ? 0.8 : 0.35 }));
        const vien = new LineSegments(new EdgesGeometry(g), new LineBasicMaterial({ color: now ? '#ffd9bd' : qua ? MAU.zone : MAU.mo })), px = x + (tam > 1 ? k * 0.12 + 0.06 : 0.08);
        m.position.x = px; vien.position.x = px; nhom.add(m, vien);
      }
      if (now || i === 0) { const s = chu(ghi(l.shape), now ? MAU.hot : '#a9b4bb', now ? 0.3 : 0.22); s.position.set(x + rong[i] / 2, cao / 2 + 0.34, 0); nhom.add(s); }
      x += rong[i] + cach;
    });
  };
});
