/** So bài tự viết với một ý cần có: trả về các từ chính của ý đó mà bài đã nhắc tới. Chỉ để gợi ý, người học vẫn tự chấm */
const BO = new Set('là của và có không được cho với các một những khi thì mà này đó để từ trong ra vào ở như nên cũng bị rồi mỗi hai ba nó phải làm gì nào đã đang sẽ hay hoặc vì nếu trên dưới tới đi lại còn chỉ theo bằng nhau thứ cái việc điều tức qua lên xuống sau trước nhiều ít hơn rất cả mọi'.split(' '));
const tach = (t: string) => t.toLowerCase().normalize('NFC').match(/[\p{L}\p{N}_]+/gu) ?? [];
const goc = (t: string) => t.normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd');
export function coY(bai: string, y: string): string[] {
  const co = new Set(tach(bai).map(goc)), chinh = [...new Set(tach(y.replace(/[`*]/g, ' ')).filter((w) => w.length > 1 && !BO.has(w)))];
  const thay = chinh.filter((w) => co.has(goc(w)));
  return thay.length >= Math.min(2, chinh.length) && thay.length >= chinh.length * 0.15 ? thay : [];
}
