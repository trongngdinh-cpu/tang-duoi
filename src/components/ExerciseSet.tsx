import { useEffect, useState } from 'react';
import { TASKS } from '../lib/tasks';
import { store, useProgress } from '../lib/useProgress';
import CodeLab from './CodeLab';
import StackPuzzle from './StackPuzzle';

const PUZZLE = { id: 'xep-bytecode', title: 'Làm compiler một lần', level: 'Khó' };
export default function ExerciseSet({ lesson, ids }: { lesson: string; ids: string[] }) {
  const [at, setAt] = useState(0);
  const tasks = useProgress().lessons[lesson]?.tasks ?? {};
  const list = ids.map((id) => (id === PUZZLE.id ? PUZZLE : TASKS[id]));
  const done = list.filter((t) => tasks[t.id]?.passed).length;
  useEffect(() => { if (done === list.length) store.finishStep(lesson, 8); }, [done]);
  return (
    <>
      <div className="exercise-tabs" role="tablist" aria-label="Bài tập">
        {list.map((t, i) => (
          <button key={t.id} type="button" role="tab" id={`ex-${t.id}`} aria-controls="ex-panel" aria-selected={i === at} onClick={() => setAt(i)}>
            <span>{t.level}</span><strong>{t.title}</strong><small>{tasks[t.id]?.passed ? 'đã qua' : tasks[t.id]?.attempts ? 'đang làm' : 'chưa làm'}</small>
          </button>
        ))}
      </div>
      <div role="tabpanel" id="ex-panel" aria-labelledby={`ex-${list[at].id}`}>
        {list[at].id === PUZZLE.id ? <StackPuzzle lesson={lesson} /> : <CodeLab key={list[at].id} task={list[at].id} />}
      </div>
    </>
  );
}
