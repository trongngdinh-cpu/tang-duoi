import { fn, lesson } from './_make';
export default lesson('merge-sort', [
  fn('tron-hai-day', 'Trộn hai dãy đã sắp', undefined, 'tron(a, b)', ['Trả về một list đã sắp gồm mọi số của `a` và `b`. Hai list này đã tăng dần.'],
    [['Xen kẽ', '[1, 4, 6], [2, 3, 9]', '[1, 2, 3, 4, 6, 9]'], ['Một bên rỗng', '[], [1, 2]', '[1, 2]'], ['Rỗng cả hai', '[], []', '[]'], ['Số trùng', '[1, 1], [1]', '[1, 1, 1]']],
    ['Số nhỏ nhất còn lại chỉ có thể nằm ở hai chỗ. Hai chỗ nào?', 'Dùng hai chỉ số i và j, mỗi lần lấy số nhỏ hơn thì tăng chỉ số của bên đó.', 'Khi một bên hết, phần còn lại của bên kia đã xếp rồi, nối thẳng vào.']),
]);
