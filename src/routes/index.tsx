import { createFileRoute } from '@tanstack/react-router';
import { useEffect, useRef, useState } from 'react';
import { ArrowDownToLine, ArrowRight, ArrowUpRight, BookOpen, Bookmark, Box, ChartNoAxesCombined, Check, ChevronLeft, ChevronRight, Compass, FileText, Flag, Globe2, Grid2X2, Layers3, Link2, Menu, Network, Orbit, Play, Search, ShieldCheck, Sparkles, Target, X } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { categories, chapterInfo, filterChapters, type Chapter } from '@/data/chapters';
import bookData from '@/data/playbook.json';
import publication from '@/data/publication.json';

export const Route = createFileRoute('/')({
  head: () => ({ meta: [
    { title: 'SCALE PLAYBOOK — Biblioteca de negócios digitais | SCALE CLUB®' },
    { name: 'description', content: 'Explore 17 partes sobre empreendedorismo, SaaS, IA, e-commerce, marketing e gestão. Leia o SCALE PLAYBOOK e construa seu negócio digital.' },
    { property: 'og:title', content: 'SCALE PLAYBOOK — BUILD. MONETIZE. SCALE.' },
    { property: 'og:description', content: 'A biblioteca prática de negócios modernos da SCALE CLUB®. Conhecimento para começar, monetizar e escalar.' },
    { property: 'og:type', content: 'website' },
    { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: Index,
});

const icons = { orbit: Orbit, layers: Layers3, spark: Sparkles, box: Box, flag: Flag, play: Play, chart: ChartNoAxesCombined, target: Target, grid: Grid2X2, book: BookOpen, link: Link2, globe: Globe2, network: Network, shield: ShieldCheck, arrow: ArrowUpRight };
const roman = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII'];
const chapters = bookData as Chapter[];

function Index() {
  const [view, setView] = useState<'library' | 'saved' | 'resources'>('library');
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState<string>(categories[0]);
  const [saved, setSaved] = useState<number[]>([]);
  const [reading, setReading] = useState<number | null>(null);
  const [menuOpen, setMenuOpen] = useState(false);
  const [showOutline, setShowOutline] = useState(false);
  const panelRef = useRef<HTMLDivElement>(null);
  const closeRef = useRef<HTMLButtonElement>(null);
  const visible = filterChapters(query, category, view === 'saved' ? saved : null);
  const activeChapter = chapters.find(chapter => chapter.id === reading);
  const activeInfo = reading === null ? undefined : chapterInfo[reading - 1];
  const topicCount = chapterInfo.reduce((total, chapter) => total + chapter.count, 0);

  useEffect(() => {
    if (reading === null) return;
    const focused = document.activeElement;
    const before = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    closeRef.current?.focus();
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') setReading(null);
      if (event.key === 'Tab') {
        const elements = panelRef.current?.querySelectorAll<HTMLElement>('button:not([disabled]), a[href]');
        const first = elements?.[0]; const last = elements?.[elements.length - 1];
        if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last?.focus(); }
        else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first?.focus(); }
      }
    };
    document.addEventListener('keydown', onKey);
    return () => { document.body.style.overflow = before; document.removeEventListener('keydown', onKey); if (focused instanceof HTMLElement) focused.focus(); };
  }, [reading]);

  const navigateView = (next: typeof view) => { setView(next); setMenuOpen(false); setQuery(''); setCategory(categories[0]); };
  const openChapter = (id: number) => { setReading(id); setShowOutline(false); panelRef.current?.scrollTo({ top: 0 }); };
  const toggleSaved = (id: number) => setSaved(current => current.includes(id) ? current.filter(item => item !== id) : [...current, id]);
  const download = <Button asChild className="feature-button"><a href={publication.pdfUrl || undefined} download="SCALE-PLAYBOOK.pdf" aria-disabled={!publication.pdfUrl}><ArrowDownToLine /> Baixar playbook completo</a></Button>;

  return <>
    <aside className="sidebar" data-open={menuOpen} aria-label="Navegação principal">
      <div className="flex items-center justify-between"><div className="brand">SCALE CLUB<sup>®</sup></div><Button className="mobile-menu text-on-ink" variant="ghost" size="icon" onClick={() => setMenuOpen(false)} aria-label="Fechar menu"><X /></Button></div>
      <div className="brand-caption">BUILD. MONETIZE. SCALE.</div>
      <div className="nav-label">SEU ECOSSISTEMA</div>
      <Button variant="ghost" className="nav-item" data-active={view === 'library'} onClick={() => navigateView('library')}><Grid2X2 /> Biblioteca <span className="ml-auto text-[9px]">17</span></Button>
      <Button variant="ghost" className="nav-item" data-active={view === 'saved'} onClick={() => navigateView('saved')}><Bookmark /> Meus salvos {saved.length > 0 && <span className="ml-auto text-[9px]">{saved.length}</span>}</Button>
      <Button variant="ghost" className="nav-item" data-active={view === 'resources'} onClick={() => navigateView('resources')}><FileText /> Recursos & ferramentas</Button>
      <div className="nav-label">COMECE POR AQUI</div>
      <Button variant="ghost" className="nav-item" onClick={() => openChapter(17)}><Compass /> Sua jornada de execução <ArrowUpRight className="ml-auto" /></Button>
      <div className="sidebar-bottom"><div className="sidebar-motto">BUILD YOUR<br />OWN DIGITAL<br /><span className="text-primary">EMPIRE.</span></div><div className="sidebar-version">SCALE PLAYBOOK · EDIÇÃO 2026<br /><span className="block mt-2">© SCALE CLUB®</span></div></div>
    </aside>
    <main className="app-main">
      <header className="topbar"><div className="flex items-center gap-2"><Button className="mobile-menu" variant="ghost" size="icon" aria-label="Abrir menu" onClick={() => setMenuOpen(true)}><Menu /></Button><span className="mobile-menu mobile-brand">SCALE CLUB®</span><span className="topbar-label">Seu próximo nível começa com conhecimento.</span></div><div className="edition"><span className="edition-dot" /> EDIÇÃO 2026 <span className="text-muted-foreground ml-3 hidden sm:inline">PT-BR</span><Globe2 className="size-3 text-muted-foreground" /></div></header>
      <div className="content">
        <div className="eyebrow">THE ULTIMATE DIGITAL BUSINESS PLAYBOOK</div>
        <h1 className="page-title">{view === 'saved' ? 'MEUS SALVOS' : view === 'resources' ? 'RECURSOS & FERRAMENTAS' : 'SCALE PLAYBOOK'}<span className="text-primary">.</span></h1>
        <p className="intro">{view === 'saved' ? 'Os capítulos que você selecionou para sua jornada nesta sessão.' : view === 'resources' ? 'Referências, ferramentas e materiais para transformar conhecimento em execução.' : 'O conhecimento para construir, monetizar e escalar na economia digital.\nDe sua primeira ideia à construção de um negócio global.'}</p>
        {view === 'library' && <>
          <section className="feature" aria-label="Playbook completo"><div className="feature-copy"><div className="feature-tag"><BookOpen className="size-3" /> CONHECIMENTO QUE VIRA NEGÓCIO</div><h2>Um playbook.<br />Infinitas possibilidades.</h2><p>17 partes. Estratégias, modelos de negócio e planos de execução para construir o seu próprio império digital.</p><div className="flex flex-wrap items-center gap-5">{download}<Button variant="ghost" className="text-on-ink text-[10px] px-0" onClick={() => openChapter(1)}>Começar a ler <ArrowRight /></Button></div></div><div className="book-stage" aria-hidden="true"><img src="/scale-cover.svg" alt="" className="w-[170px] h-[223px] object-cover rotate-[-12deg] shadow-lg border-r-4 border-on-ink" /></div></section>
          <div className="stats-band"><div className="stat"><Layers3 /><div><strong>17</strong><span>Partes do playbook</span></div></div><div className="stat"><BookOpen /><div><strong>{topicCount}</strong><span>Tópicos essenciais</span></div></div><div className="stat"><Target /><div><strong>Prático</strong><span>Do conceito à execução</span></div></div><div className="stat"><Globe2 /><div><strong>Global</strong><span>Sem fronteiras</span></div></div></div>
        </>}
        {view !== 'resources' ? <>
          <div className="library-heading"><h2>{view === 'saved' ? 'Sua seleção' : 'Explore o conhecimento'}<span>{visible.length} capítulos</span></h2><label className="search-field"><Search /><input type="search" value={query} onChange={event => setQuery(event.target.value)} placeholder="Buscar um assunto ou capítulo..." aria-label="Buscar capítulos" /></label></div>
          <div className="filters" aria-label="Categorias">{categories.map(item => <Button variant="ghost" className="filter" data-active={category === item} aria-pressed={category === item} key={item} onClick={() => setCategory(item)}>{item}</Button>)}</div>
          <div className="chapter-grid">{visible.map(chapter => { const Icon = icons[chapter.icon]; return <article className="chapter-card" key={chapter.id}><div className="chapter-art" data-art={(chapter.id - 1) % 6}><span className="part-tag">PARTE {roman[chapter.id - 1]}</span><Icon className="art-icon" /><Button variant="ghost" size="icon" className="save-button" data-saved={saved.includes(chapter.id)} aria-label={`${saved.includes(chapter.id) ? 'Remover dos salvos' : 'Salvar'} ${chapter.title}`} aria-pressed={saved.includes(chapter.id)} onClick={() => toggleSaved(chapter.id)}><Bookmark className="size-3.5" /></Button></div><div className="chapter-body"><div className="chapter-category">{chapter.category}</div><h3 className="chapter-title">{chapter.title}</h3><p className="chapter-description">{chapter.description}</p><div className="chapter-card-footer"><span><BookOpen className="size-3" /> {chapter.count} tópicos</span><Button variant="ghost" className="read-button" onClick={() => openChapter(chapter.id)} aria-label={`Ler ${chapter.title}`}>Explorar <ArrowRight /></Button></div></div></article>; })}</div>
          {visible.length === 0 && <div className="empty-state"><Bookmark className="mx-auto mb-3 size-6" /><p>{view === 'saved' && !query ? 'Nenhum capítulo salvo nesta sessão.' : 'Nenhum capítulo encontrado para esta busca.'}</p><Button variant="link" onClick={() => { setQuery(''); setCategory(categories[0]); if (view === 'saved') setView('library'); }}>Explorar a biblioteca</Button></div>}
        </> : <section className="resources"><div className="resource-row"><div><h3>SCALE PLAYBOOK — edição completa</h3><p>17 partes em português · {publication.pages > 0 ? `${publication.pages} páginas` : 'Publicação digital'} · PDF</p></div>{download}</div><div className="resource-row"><div><h3>Plano de execução e escala</h3><p>Validação, primeiros clientes e decisões de crescimento.</p></div><Button variant="outline" onClick={() => openChapter(17)}>Abrir parte XVII <ArrowRight /></Button></div><div className="resource-row"><div><h3>Finanças, métricas e gestão</h3><p>Economia unitária, margens e sustentabilidade financeira.</p></div><Button variant="outline" onClick={() => openChapter(15)}>Abrir parte XV <ArrowRight /></Button></div>{Array.from(new Map(chapters.flatMap(chapter => chapter.sources).map(source => [source.url, source])).values()).map(source => <div className="resource-row" key={source.url}><div><h3>{source.title}</h3><p className="break-all">{source.url}</p></div><Button variant="ghost" size="icon" asChild><a href={source.url} target="_blank" rel="noopener noreferrer" aria-label={`Abrir ${source.title}`}><ArrowUpRight /></a></Button></div>)}</section>}
        <footer className="page-footer"><span>© 2026 SCALE CLUB® · Todos os direitos reservados.</span><span>BUILD. MONETIZE. SCALE.</span></footer>
      </div>
    </main>
    {reading !== null && <div className="reader-overlay" onClick={event => { if (event.target === event.currentTarget) setReading(null); }}><div className="reader-panel" ref={panelRef} role="dialog" aria-modal="true" aria-labelledby="reader-title"><div className="reader-toolbar"><div className="eyebrow">SCALE PLAYBOOK · PARTE {roman[reading - 1]}</div><div className="flex gap-2"><Button variant="ghost" size="icon" aria-label="Sumário do capítulo" onClick={() => setShowOutline(current => !current)} aria-pressed={showOutline}><Layers3 /></Button><Button variant="ghost" size="icon" aria-label="Salvar capítulo" onClick={() => toggleSaved(reading)}>{saved.includes(reading) ? <Check /> : <Bookmark />}</Button><Button ref={closeRef} variant="ghost" size="icon" aria-label="Fechar leitura" onClick={() => setReading(null)}><X /></Button></div></div><div className="reader-content"><div className="text-muted-foreground text-[10px] uppercase">{activeInfo?.category}</div><h1 id="reader-title">{activeChapter?.title || activeInfo?.title}</h1><p className="reader-subtitle">{activeChapter?.subtitle || activeInfo?.description}</p>{showOutline && <nav aria-label="Sumário do capítulo" className="my-7 border-y border-border py-5"><h2 className="font-semibold mb-3">Neste capítulo</h2>{activeChapter?.sections.map((section, index) => <a className="block text-sm py-2 hover:underline" href={`#section-${reading}-${index}`} key={section.title} onClick={event => { event.preventDefault(); document.getElementById(`section-${reading}-${index}`)?.scrollIntoView({ behavior: 'smooth' }); }}>{section.title}</a>)}</nav>}{activeChapter?.sections.map((section, index) => <section id={`section-${reading}-${index}`} className="reader-section scroll-mt-24" key={`${section.title}-${index}`}><h2>{section.title}</h2>{section.paragraphs.map((paragraph, paragraphIndex) => <p key={paragraphIndex}>{paragraph}</p>)}</section>)}{activeChapter && <div className="reader-sources"><h2 className="font-semibold">Fontes e aprofundamento</h2><p className="text-xs text-muted-foreground mt-2">Fontes oficiais consultadas para esta edição. Regras, preços e disponibilidade podem mudar; confirme antes de implementar. Exemplos e projeções não são promessas de resultado.</p>{activeChapter.sources.map(source => <a href={source.url} key={source.url} target="_blank" rel="noopener noreferrer">{source.title} <ArrowUpRight className="inline size-3" /></a>)}</div>}<div className="reader-navigation"><Button variant="outline" disabled={reading === 1} onClick={() => openChapter(reading - 1)}><ChevronLeft /> Anterior</Button><Button variant="outline" disabled={reading === 17} onClick={() => openChapter(reading + 1)}>Próximo <ChevronRight /></Button></div></div></div></div>}
  </>;
}
