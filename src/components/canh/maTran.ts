import { ArrowHelper, BoxGeometry, BufferGeometry, DoubleSide, EdgesGeometry, GridHelper, Group, LineBasicMaterial, LineSegments, Matrix4, Mesh, MeshStandardMaterial, Vector3 } from 'three';
import { chu, don, dung, MAU, type Canh } from './khung';

/** Trục z trong toán chỉ lên trên, trục y của Three.js mới chỉ lên trên. Hàm này đổi giữa hai cách gọi. */
const T = (x: number, y: number, z: number) => new Vector3(x, z, -y);
export const tao = (c: HTMLCanvasElement): Canh<number[][]> => dung<number[][]>(c, { xa: 8.5, ngang: 0.62, cao: 0.42, nhin: [0.3, 0.6, -0.3] }, (scene) => {
  const nen = new GridHelper(8, 8, '#4a565d', '#2b3338'); scene.add(nen);
  const goc = new LineSegments(new EdgesGeometry(new BoxGeometry(1, 1, 1).translate(0.5, 0.5, -0.5)), new LineBasicMaterial({ color: MAU.mo })); scene.add(goc);
  const nhom = new Group(); scene.add(nhom);
  return (m) => {
    don(nhom);
    const cot = [0, 1, 2].map((k) => T(m[0][k], m[1][k], m[2][k]));
    // Hình hộp đơn vị có ba cạnh nằm dọc x, y (= -z) và z (= y), nên nhân với ba cột tương ứng
    const M = new Matrix4().makeBasis(cot[0], cot[2], cot[1].clone().negate()), hop = new BoxGeometry(1, 1, 1).translate(0.5, 0.5, -0.5).applyMatrix4(M);
    hop.computeVertexNormals();
    nhom.add(new Mesh(hop, new MeshStandardMaterial({ color: '#4f86b5', transparent: true, opacity: 0.42, side: DoubleSide, depthWrite: false })));
    const canh = new EdgesGeometry(new BoxGeometry(1, 1, 1).translate(0.5, 0.5, -0.5)); canh.applyMatrix4(M);
    nhom.add(new LineSegments(canh as BufferGeometry, new LineBasicMaterial({ color: MAU.zone })));
    (['x', 'y', 'z'] as const).forEach((ten, k) => { const v = cot[k], d = v.length(), mau = [MAU.hot, MAU.trang, MAU.zone][k]; if (d < 0.01) return;
      nhom.add(new ArrowHelper(v.clone().normalize(), new Vector3(), d, mau, Math.min(0.28, d * 0.4), 0.14)); const s = chu(ten, mau); s.position.copy(v.clone().multiplyScalar((d + 0.25) / d)); nhom.add(s); });
  };
});
