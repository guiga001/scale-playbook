import { describe, expect, it } from 'vitest';
import { chapterInfo, filterChapters } from '@/data/chapters';

describe('Playbook catalog', () => {
  it('contains all 17 requested parts', () => { expect(chapterInfo).toHaveLength(17); });
  it('finds SaaS by its business name', () => { expect(filterChapters('SaaS', 'Todos os capítulos').map(chapter => chapter.id)).toEqual([2]); });
  it('finds Portuguese topics without accent marks', () => { expect(filterChapters('inteligencia artificial', 'Todos os capítulos').map(chapter => chapter.id)).toEqual([3]); });
  it('limits bookmarks to chapters selected in the session', () => { expect(filterChapters('', 'Todos os capítulos', [2, 17]).map(chapter => chapter.id)).toEqual([2, 17]); });
  it('only returns the selected business category', () => { expect(filterChapters('', 'Gestão e execução').map(chapter => chapter.id)).toEqual([15, 16, 17]); });
});