export type Section = { title: string; paragraphs: string[] };
export type Chapter = { id: number; title: string; subtitle: string; topics: string[]; sections: Section[]; sources: {title: string; url: string}[] };
export const chapterInfo = [
  { title: 'Digital Entrepreneurship', label: 'Empreendedorismo digital', category: 'Fundamentos', count: 15, description: 'Da primeira ideia à construção de uma empresa digital.', icon: 'orbit' },
  { title: 'SaaS & Software Business', label: 'SaaS e software', category: 'Modelos de negócio', count: 24, description: 'Crie, lance e escale produtos de receita recorrente.', icon: 'layers' },
  { title: 'AI Business & Automation', label: 'Inteligência artificial', category: 'Modelos de negócio', count: 20, description: 'Transforme inteligência e automação em valor real.', icon: 'spark' },
  { title: 'E-commerce Empire', label: 'E-commerce', category: 'Modelos de negócio', count: 28, description: 'Produtos, operação e marcas que vendem além das fronteiras.', icon: 'box' },
  { title: 'Brand Building & Brand Empire', label: 'Construção de marcas', category: 'Crescimento', count: 25, description: 'Construa marcas relevantes, distintas e duradouras.', icon: 'flag' },
  { title: 'Creator Economy', label: 'Economia dos criadores', category: 'Modelos de negócio', count: 22, description: 'Converta conteúdo e comunidade em um negócio.', icon: 'play' },
  { title: 'Digital Marketing & Growth', label: 'Marketing e growth', category: 'Crescimento', count: 25, description: 'Aquisição, conversão e retenção com método.', icon: 'chart' },
  { title: 'Sales & Client Acquisition', label: 'Vendas e aquisição', category: 'Crescimento', count: 22, description: 'Processos comerciais que conectam problemas a soluções.', icon: 'target' },
  { title: 'Digital Agency Business', label: 'Agências digitais', category: 'Modelos de negócio', count: 18, description: 'Da primeira proposta a uma operação de serviços escalável.', icon: 'grid' },
  { title: 'Information Business', label: 'Negócios de conhecimento', category: 'Modelos de negócio', count: 18, description: 'Organize conhecimento em produtos que geram valor.', icon: 'book' },
  { title: 'Affiliate & Performance Business', label: 'Afiliados e performance', category: 'Modelos de negócio', count: 19, description: 'Distribuição, comissões e performance responsável.', icon: 'link' },
  { title: 'International Digital Business', label: 'Negócios internacionais', category: 'Crescimento', count: 16, description: 'Localização, distribuição e operações globais.', icon: 'globe' },
  { title: 'Marketplace & Platform Economy', label: 'Marketplaces e plataformas', category: 'Modelos de negócio', count: 12, description: 'Conecte mercados e desenvolva efeitos de rede.', icon: 'network' },
  { title: 'Emerging Business Models', label: 'Modelos emergentes', category: 'Modelos de negócio', count: 18, description: 'Novas possibilidades, maturidade e riscos reais.', icon: 'spark' },
  { title: 'Finance, Metrics & Management', label: 'Finanças e gestão', category: 'Gestão e execução', count: 20, description: 'Domine os números por trás de um negócio saudável.', icon: 'chart' },
  { title: 'Legal, Security & Protection', label: 'Jurídico e segurança', category: 'Gestão e execução', count: 16, description: 'Proteja a operação, os dados e a propriedade intelectual.', icon: 'shield' },
  { title: 'Execution & Scale', label: 'Execução e escala', category: 'Gestão e execução', count: 15, description: 'Valide, execute e cresça com sustentabilidade.', icon: 'arrow' },
] as const;
export const categories = ['Todos os capítulos', 'Fundamentos', 'Modelos de negócio', 'Crescimento', 'Gestão e execução'] as const;
export function filterChapters(query: string, category: string, saved: number[] | null = null) {
  const normalized = query.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  return chapterInfo.map((chapter, index) => ({ ...chapter, id: index + 1 })).filter(chapter => {
    const text = `${chapter.title} ${chapter.label} ${chapter.description}`.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    return text.includes(normalized) && (category === categories[0] || chapter.category === category) && (saved === null || saved.includes(chapter.id));
  });
}