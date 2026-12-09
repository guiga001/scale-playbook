"""Reproduce the researched publication: python3 scripts/generate-playbook.py /tmp/scale/book.pdf."""
import json
import re
import sys
import html
from pathlib import Path
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table, TableStyle, Flowable, KeepTogether

ROOT = Path(__file__).resolve().parent.parent
pdfmetrics.registerFont(TTFont('Editorial', '/usr/share/fonts/truetype/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('EditorialBold', '/usr/share/fonts/truetype/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFontFamily('Editorial', normal='Editorial', bold='EditorialBold', italic='Editorial', boldItalic='EditorialBold')
INK = colors.HexColor('#111312')
GREEN = colors.HexColor('#b6f82b')
GRAPHITE = colors.HexColor('#666b66')
LINE = colors.HexColor('#dfe3df')
PAPER = colors.white
PALE = colors.HexColor('#f3f5f2')
PAGE_W, PAGE_H = 595.28, 841.89
ROMAN = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII']
styles = {
 'body': ParagraphStyle('Body', fontName='Editorial', fontSize=10, leading=16.5, textColor=INK, spaceAfter=12, alignment=TA_LEFT, splitLongWords=True),
 'h2': ParagraphStyle('Heading', fontName='EditorialBold', fontSize=17, leading=23, textColor=INK, spaceBefore=21, spaceAfter=13, keepWithNext=True),
 'h3': ParagraphStyle('SmallHeading', fontName='EditorialBold', fontSize=11, leading=17, textColor=INK, spaceBefore=13, spaceAfter=8, keepWithNext=True),
 'small': ParagraphStyle('Small', fontName='Editorial', fontSize=8, leading=12, textColor=GRAPHITE, spaceAfter=8),
 'toc': ParagraphStyle('TOC', fontName='EditorialBold', fontSize=11, leading=17, textColor=INK, spaceAfter=9),
 'cell': ParagraphStyle('Cell', fontName='Editorial', fontSize=8, leading=12, textColor=INK),
 'cellhead': ParagraphStyle('Cellhead', fontName='EditorialBold', fontSize=8, leading=12, textColor=INK),
}

def safe(text):
 text = html.escape(str(text))
 text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
 return text.replace('\n', '<br/>')

class Divider(Flowable):
 def __init__(self, title, subtitle='', number=None, cover=False):
  Flowable.__init__(self)
  self.title, self.subtitle, self.number, self.cover = title, subtitle, number, cover
  self.width, self.height = 491, 665
 def draw(self):
  c = self.canv
  c.saveState()
  c.setFillColor(INK)
  c.rect(-52, -115, PAGE_W, PAGE_H + 41, fill=1, stroke=0)
  c.setFillColor(PAPER)
  c.setFont('EditorialBold', 24)
  c.drawString(0, 620, 'SCALE CLUB®')
  c.setFont('Editorial', 7)
  c.setFillColor(GRAPHITE)
  c.drawString(0, 596, 'THE ULTIMATE DIGITAL BUSINESS PLAYBOOK')
  c.setStrokeColor(colors.HexColor('#282d28'))
  for x in range(-52, 550, 40): c.line(x, 36, x, 228)
  for y in range(36, 229, 32): c.line(-52, y, 550, y)
  c.setFillColor(GREEN)
  c.setFont('EditorialBold', 9)
  c.drawString(0, 518, 'PUBLICAÇÃO DIGITAL · EDIÇÃO 2026' if self.cover else f'PARTE {ROMAN[self.number - 1]}')
  if self.cover:
   c.setFillColor(PAPER); c.setFont('EditorialBold', 59); c.drawString(0, 437, 'SCALE')
   c.setFillColor(GREEN); c.setFont('EditorialBold', 52); c.drawString(0, 372, 'PLAYBOOK')
   c.setFillColor(PAPER); c.setFont('EditorialBold', 14); c.drawString(0, 323, 'BUILD. MONETIZE. SCALE.')
  else:
   title_style = ParagraphStyle('DividerTitle', fontName='EditorialBold', fontSize=34, leading=42, textColor=PAPER)
   p = Paragraph(safe(self.title), title_style)
   _, h = p.wrap(480, 230); p.drawOn(c, 0, 460-h)
  sub = Paragraph(safe(self.subtitle), ParagraphStyle('DividerSubtitle', fontName='Editorial', fontSize=12, leading=20, textColor=colors.HexColor('#b9bfb9')))
  _, h = sub.wrap(420, 180); sub.drawOn(c, 0, 280-h)
  c.setStrokeColor(GREEN); c.setLineWidth(2)
  c.lines([(0,70,100,93),(100,93,200,100),(200,100,300,142),(300,142,395,174),(395,174,481,216)])
  c.setFillColor(GRAPHITE); c.setFont('Editorial', 8)
  c.drawString(0, -5, 'SCALE CLUB® — BUILD YOUR OWN DIGITAL EMPIRE.')
  c.restoreState()

class ProcessDiagram(Flowable):
 def __init__(self, labels):
  Flowable.__init__(self); self.labels=labels; self.width=491; self.height=100
 def draw(self):
  c=self.canv; n=len(self.labels); w=(491-(n-1)*15)/n
  for i,label in enumerate(self.labels):
   x=i*(w+15); c.setFillColor(GREEN if i==n-1 else PALE); c.setStrokeColor(LINE)
   c.rect(x,29,w,57,fill=1,stroke=1)
   p=Paragraph(safe(label),styles['cellhead']); _,h=p.wrap(w-14,50); p.drawOn(c,x+7,58-h/2)
   if i<n-1:
    c.setStrokeColor(GRAPHITE); c.line(x+w+3,57,x+w+12,57); c.line(x+w+9,60,x+w+12,57); c.line(x+w+9,54,x+w+12,57)

class FinanceChart(Flowable):
 def __init__(self):
  Flowable.__init__(self); self.width=491; self.height=210
 def draw(self):
  c=self.canv
  c.setFont('Editorial',8); c.setFillColor(GRAPHITE)
  c.drawString(0,190,'CENÁRIO FICTÍCIO · Receita e custo total mensal (R$)')
  left,bottom,w,h=50,38,405,125
  for value in [0,2000,4000,6000,8000]:
   y=bottom+value/8000*h; c.setStrokeColor(LINE); c.line(left,y,left+w,y)
   c.setFillColor(GRAPHITE); c.drawRightString(left-9,y-3,str(value))
  revenues=[2000,3000,4000,5000,6000,8000]; costs=[3500,3750,4000,4250,4500,5000]
  for series,color in [(costs,GRAPHITE),(revenues,GREEN)]:
   c.setStrokeColor(color); c.setLineWidth(2)
   for i in range(5): c.line(left+i*w/5,bottom+series[i]/8000*h,left+(i+1)*w/5,bottom+series[i+1]/8000*h)
  for i,label in enumerate(['20','30','40','50','60','80']):
   c.setFillColor(GRAPHITE); c.drawCentredString(left+i*w/5,bottom-15,label)
  c.drawString(left,bottom-29,'Número de contas a R$ 100/mês')
  c.setFillColor(GREEN); c.rect(290,190,12,3,fill=1,stroke=0)
  c.setFillColor(INK); c.drawString(308,188,'Receita')
  c.setFillColor(GRAPHITE); c.rect(368,190,12,3,fill=1,stroke=0); c.drawString(386,188,'Custo total')

def table(rows, widths):
 cells=[[Paragraph(safe(cell), styles['cellhead'] if i==0 else styles['cell']) for cell in row] for i,row in enumerate(rows)]
 t=Table(cells,colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),GREEN),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.4,LINE),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10),('ROWBACKGROUNDS',(0,1),(-1,-1),[PAPER,PALE])]))
 return t

class BookDoc(BaseDocTemplate):
 def __init__(self,path):
  BaseDocTemplate.__init__(self,str(path),pagesize=(PAGE_W,PAGE_H),leftMargin=52,rightMargin=52,topMargin=62,bottomMargin=57,title='SCALE PLAYBOOK — SCALE CLUB®',author='SCALE CLUB®',subject='Enciclopédia prática de negócios digitais em 17 partes')
  frame=Frame(52,57,491,PAGE_H-119,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
  self.addPageTemplates(PageTemplate(id='editorial',frames=frame,onPage=self.page_header))
  self.current_chapter='SCALE PLAYBOOK'; self.toc=[]; self.outline_key=0
 def page_header(self,c,doc):
  c.saveState(); c.setStrokeColor(LINE); c.line(52,799,543,799); c.line(52,41,543,41)
  c.setFillColor(GRAPHITE); c.setFont('Editorial',7)
  c.drawString(52,811,'SCALE CLUB® / SCALE PLAYBOOK'); c.drawRightString(543,811,'BUILD. MONETIZE. SCALE.')
  c.drawString(52,26,'EDIÇÃO 2026 · MATERIAL EDUCATIVO'); c.drawRightString(543,26,f'{doc.page:03d}'); c.restoreState()
 def afterFlowable(self,flowable):
  if isinstance(flowable,Divider):
   self.outline_key+=1; key=f'part-{self.outline_key}'; self.canv.bookmarkPage(key)
   self.canv.addOutlineEntry(flowable.title,key,0,False)
   if flowable.number: self.toc.append((flowable.number,flowable.title,self.page))

def make_story(chapters,toc=None):
 story=[Divider('SCALE PLAYBOOK','Uma biblioteca prática sobre como criar, monetizar, administrar e escalar negócios na economia digital.',cover=True),PageBreak()]
 story += [Paragraph('Antes de construir seu império',styles['h2']),Paragraph(safe('Este playbook organiza conhecimento em 17 partes complementares. Não existe um único caminho para empreender: competências, acesso ao mercado, capital disponível e tolerância ao risco alteram a escolha. Comece por uma hipótese concreta e use as métricas para revisar decisões, não para justificar uma narrativa.'),styles['body']),Paragraph(safe('Esta edição contém conteúdo educativo, casos fictícios e estimativas explicitamente identificadas. Exemplos numéricos não representam faturamentos reais nem garantias de desempenho. Referências oficiais estão ao final de cada parte; consulte-as novamente antes de contratar ferramentas, lançar campanhas, formalizar a operação ou disponibilizar dados de clientes.'),styles['body']),Paragraph(safe('Fontes pesquisadas em dezembro de 2026. Tarifas, recursos, elegibilidade, regulamentação e disponibilidade regional podem mudar. Informação técnica sobre uma ferramenta não substitui a leitura do contrato. Questões jurídicas, tributárias, societárias e financeiras precisam de orientação profissional adequada à operação e à jurisdição.'),styles['body']),Paragraph('Três movimentos. Um negócio sustentável.',styles['h2']),ProcessDiagram(['BUILD\nProblema e solução','MONETIZE\nReceita e margem','SCALE\nRepetibilidade e gestão']),Paragraph('Como navegar pela biblioteca',styles['h3']),Paragraph(safe('Leia as partes I, XV, XVI e XVII para estabelecer a base. Em seguida, escolha um modelo principal nas partes II a VI e IX a XIV. Use as partes VII e VIII para aquisição e vendas. Internacionalização é uma decisão operacional, não um atalho de receita. Retorne aos capítulos quando a evidência de mercado exigir uma mudança.'),styles['body']),PageBreak(),Paragraph('Índice editorial',styles['h2'])]
 toc_rows=[['PARTE','CAPÍTULO','PÁG.']]
 for ch in chapters:
  page=next((str(row[2]) for row in (toc or []) if row[0]==ch['id']), '—')
  toc_rows.append([ROMAN[ch['id']-1],ch['title'],page])
 story.append(table(toc_rows,[58,394,39]))
 story += [PageBreak(),Paragraph('Capital, complexidade e evidência',styles['h2']),Paragraph(safe('A comparação abaixo é qualitativa: capital baixo não significa risco baixo e capital elevado não torna um modelo superior. Custos dependem de escopo, geografia, fornecedores, equipe e tempo do fundador. Os exemplos não são cotações de mercado.'),styles['body']),table([['Modelo','Capital relativo','Principal restrição'],['Serviço ou consultoria especializada','Baixo, sem estoque','Capacidade, competência e distribuição'],['Conteúdo, afiliados ou produto digital','Baixo a intermediário','Audiência, confiança e conversão'],['Micro-SaaS ou automação vertical','Intermediário; possível início enxuto','Problema validado, suporte e custo tecnológico'],['E-commerce com estoque / marca própria','Intermediário a elevado','Giro, fornecedores, devoluções e logística'],['Marketplace / startup de plataforma','Elevado quando exige operação dos dois lados','Liquidez, confiança e efeitos de rede']],[151,147,193]),Spacer(1,20),Paragraph('O ciclo de validação',styles['h2']),ProcessDiagram(['Hipótese','Entrevista','Teste pago','Entrega','Decisão']),Paragraph(safe('Defina o sinal de aprovação e o limite de perda antes de executar. Uma entrevista positiva não equivale a uma compra; uma compra isolada não equivale a retenção; crescimento de receita não equivale a geração de caixa. A evidência necessária aumenta conforme o investimento se torna menos reversível.'),styles['body'])]
 for ch in chapters:
  story += [PageBreak(),Divider(ch['title'],ch['subtitle'],ch['id']),PageBreak()]
  story.append(Paragraph('Nesta parte',styles['h2']))
  story.append(Paragraph(safe(' · '.join(ch['topics'])),styles['small']))
  if ch['id']==1:
   story += [Paragraph('Business Model Canvas — mapa de decisões',styles['h2']),table([['Bloco','Pergunta a responder'],['Segmentos e proposta de valor','Quem sente o problema e por que escolheria esta solução?'],['Canais e relacionamento','Como o cliente chega, compra, recebe valor e permanece?'],['Receita e estrutura de custos','Quem paga, quanto, quando e quais recursos são consumidos?'],['Recursos, atividades e parceiros','O que é indispensável para entregar a promessa?']],[180,311]),Paragraph(safe('O mapa organiza nove blocos do Canvas em quatro grupos de decisão. Cada resposta inicial é uma hipótese: registre evidência, responsável e próximo teste, em vez de tratar o preenchimento como validação.'),styles['small'])]
  if ch['id']==17:
   story += [Paragraph('Da hipótese à expansão',styles['h2']),ProcessDiagram(['Descobrir','Validar','Entregar','Medir','Expandir'])]
  for section in ch['sections']:
   story.append(Paragraph(safe(section['title']),styles['h2']))
   for paragraph in section['paragraphs']:
    # Split only explicit paragraph breaks, never truncate content.
    for text in str(paragraph).split('\n\n'):
     if text.strip(): story.append(Paragraph(safe(text.strip()),styles['body']))
  if ch['id']==15:
   story += [Paragraph('Painel de economia unitária — exemplo fictício',styles['h2']),table([['Indicador','Fórmula / cálculo ilustrativo'],['MRR','50 contas × R$ 100 = R$ 5.000/mês'],['ARR','R$ 5.000 × 12 = R$ 60.000; não é receita realizada'],['CAC','R$ 2.000 de aquisição ÷ 10 novos clientes = R$ 200'],['Margem de contribuição','R$ 100 − R$ 25 de custos variáveis = R$ 75 (75%)'],['Payback simples do CAC','R$ 200 ÷ R$ 75 = 2,67 meses, antes de outros efeitos'],['LTV simplificado','R$ 100 × 75% ÷ 5% churn mensal = R$ 1.500; pressupõe estabilidade'],['Ponto de equilíbrio','R$ 3.000 de custos fixos ÷ R$ 75 de contribuição = 40 contas']],[147,344]),Paragraph(safe('O LTV acima é um modelo simplificado, não uma previsão. Em coortes pequenas ou com churn variável, prefira contribuição acumulada observada. Payback não inclui todos os efeitos de caixa, impostos, expansão, contração ou inadimplência; inclua-os no orçamento real.'),styles['small'])]
   story += [FinanceChart()]
  story += [Paragraph('Fontes oficiais e aprofundamento',styles['h2'])]
  for source in ch['sources']:
   url=html.escape(source['url'],quote=True)
   story.append(Paragraph(f'<b>{safe(source["title"])}</b><br/><link href="{url}" color="#3b5530">{safe(source["url"])}</link>',styles['small']))
  story.append(Paragraph('Consulte as condições e a disponibilidade atuais na sua região. Material educativo; busque orientação profissional nos temas regulatórios e jurídicos.',styles['small']))
 story += [PageBreak(),Divider('BUILD YOUR OWN DIGITAL EMPIRE.','Conhecimento sem execução é intenção. Execução sem evidência é risco. Construa, monetize e escale com método.',cover=False,number=17)]
 return story

if __name__=='__main__':
 output=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/scale/SCALE-PLAYBOOK.pdf')
 output.parent.mkdir(parents=True,exist_ok=True)
 chapters=json.loads((ROOT/'src/data/playbook.json').read_text())
 if len(chapters)!=17: raise ValueError('Publication requires all 17 parts')
 first=BookDoc(output); first.build(make_story(chapters))
 doc=BookDoc(output); doc.build(make_story(chapters,first.toc))
 metadata={'pages':doc.page,'words':sum(len(p.split()) for ch in chapters for s in ch['sections'] for p in s['paragraphs']),'chapterPages':doc.toc}
 (output.parent/'publication-stats.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2))
 print(json.dumps(metadata,ensure_ascii=False))