import { useSyncExternalStore } from 'react';
import { ProgressStore, browserBackend, empty } from './progress';
import { Syncer, type SyncStatus } from './sync';

export const store = new ProgressStore(browserBackend);
export const syncer = new Syncer(store);
if (typeof window !== 'undefined') {
  window.addEventListener('storage', (e) => { if (e.key === 'tang-duoi:progress') store.reload(); });
  syncer.start();
}
const none = empty(), off: SyncStatus = { state: 'off', message: '', at: 0 };
export const useProgress = () => useSyncExternalStore(store.subscribe, store.get, () => none);
export const useSync = () => useSyncExternalStore(syncer.subscribe, syncer.get, () => off);
export const useTask = (lesson: string, task: string) => useProgress().lessons[lesson]?.tasks[task];
