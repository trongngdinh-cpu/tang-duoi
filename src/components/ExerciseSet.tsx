import { useEffect, useState } from 'react';
import { daQua } from '../lib/progress';
import { store, useProgress } from '../lib/useProgress';
import CodeLab from './CodeLab';
import StackPuzzle from './StackPuzzle';
import type { TaskSpec } from '../lib/types';

/** Bài xếp lệnh, không phải bài viết code nên không có đề trong tasks/ */
export const PUZZLE = { id: 'xep-bytecode', title: 'Làm compiler một lần', level: 'Khó' };
export default function ExerciseSet({ lesson, list }: { lesson: string; list: (TaskSpec | typeof PUZZLE)[] }) {
  const [at, setAt] = useState(0);
  const tasks = useProgress().lessons[lesson]?.tasks ?? {};
  const can = list.filter((t) => t.level !== 'Khó'), done = can.filter((t) => daQua(tasks[t.id])).length;
  useEffect(() => { if (done === can.length) store.finishStep(lesson, 8); }, [done]);
  return (
    <>
      <div className="exercise-tabs" role="tablist" aria-label="Bài tập">
        {list.map((t, i) => (
          <button key={t.id} type="button" role="tab" id={`ex-${t.id}`} aria-controls="ex-panel" aria-selected={i === at} onClick={() => setAt(i)}>
            <span>{t.level === 'Khó' ? 'Khó, làm thêm' : t.level === 'Thư viện' ? 'Dùng thư viện thật' : t.level}</span><strong>{t.title}</strong><small>{tasks[t.id]?.passed ? 'đã qua' : tasks[t.id]?.chep ? 'mai viết lại' : tasks[t.id]?.attempts ? 'đang làm' : 'chưa làm'}</small>
          </button>
        ))}
      </div>
      <div role="tabpanel" id="ex-panel" aria-labelledby={`ex-${list[at].id}`}>
        {'tests' in list[at] ? <CodeLab key={list[at].id} task={list[at]} /> : <StackPuzzle lesson={lesson} />}
      </div>
    </>
  );
}
