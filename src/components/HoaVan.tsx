import type { CSSProperties } from 'react';
/** Hoa văn của một tầng. Hình nằm ở HoaVanKho.astro, đây chỉ gọi ra ba lớp: nền mờ, phần đã học sáng lên, phần tín hiệu màu cam */
export default function HoaVan({ n, xong = 0, kho = 'hv' }: { n: number; /** Tỉ lệ đã học, 0 tới 1 */ xong?: number; /** hv: dải ngang. mat: mặt vuông của tấm trong khối */ kho?: 'hv' | 'mat' }) {
  const hinh = <use href={`#${kho}-${n}`} width="100%" height="100%" />;
  return <span className="hv" aria-hidden="true" style={{ '--xong': xong } as CSSProperties}><svg className="hv-nen">{hinh}</svg><svg className="hv-sang">{hinh}</svg><svg className="hv-tin">{hinh}</svg></span>;
}
