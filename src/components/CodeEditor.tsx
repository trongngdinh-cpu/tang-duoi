import { useEffect, useRef } from 'react';
import { defaultKeymap, history, historyKeymap, indentWithTab } from '@codemirror/commands';
import { python } from '@codemirror/lang-python';
import { HighlightStyle, bracketMatching, indentUnit, syntaxHighlighting } from '@codemirror/language';
import { EditorState } from '@codemirror/state';
import { EditorView, drawSelection, keymap, lineNumbers } from '@codemirror/view';
import { tags as t } from '@lezer/highlight';

const colors = HighlightStyle.define([
  { tag: [t.keyword, t.operatorKeyword, t.controlKeyword, t.definitionKeyword], color: '#8cc8ff' },
  { tag: [t.string, t.special(t.string)], color: '#ffc59b' },
  { tag: [t.number, t.bool, t.null], color: '#ff9d5c' },
  { tag: t.comment, color: '#94a1a9' },
  { tag: [t.function(t.variableName), t.function(t.definition(t.variableName))], color: '#ffffff', fontWeight: '600' },
]);

export default function CodeEditor({ value, onChange, onSubmit, label, rows = 9 }: { value: string; onChange: (v: string) => void; /** Ctrl + Enter */ onSubmit?: () => void; label: string; rows?: number }) {
  const host = useRef<HTMLDivElement>(null), view = useRef<EditorView | null>(null), change = useRef(onChange), send = useRef(onSubmit);
  change.current = onChange; send.current = onSubmit;
  useEffect(() => {
    view.current = new EditorView({
      parent: host.current!,
      state: EditorState.create({
        doc: value,
        extensions: [
          lineNumbers(), history(), drawSelection(), bracketMatching(), indentUnit.of('    '), EditorState.tabSize.of(4), python(), syntaxHighlighting(colors),
          keymap.of([{ key: 'Mod-Enter', run: () => { send.current?.(); return !!send.current; } }, ...defaultKeymap, ...historyKeymap, indentWithTab]), EditorView.lineWrapping,
          EditorView.contentAttributes.of({ 'aria-label': label, autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false' }),
          EditorView.updateListener.of((u) => { if (u.docChanged) change.current(u.state.doc.toString()); }),
        ],
      }),
    });
    return () => view.current?.destroy();
  }, []);
  useEffect(() => {
    const v = view.current;
    if (v && v.state.doc.toString() !== value) v.dispatch({ changes: { from: 0, to: v.state.doc.length, insert: value } });
  }, [value]);
  return <div className="editor" ref={host} style={{ minHeight: `${rows * 1.7 + 1.5}em` }} />;
}
