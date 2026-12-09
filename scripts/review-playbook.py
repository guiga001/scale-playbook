"""Render every PDF page and contact sheets, and report structural text problems."""
import json
import sys
from pathlib import Path
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image, ImageDraw

path=Path(sys.argv[1])
out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
document=pdfium.PdfDocument(str(path))
reader=PdfReader(str(path))
issues=[]
for i,page in enumerate(document):
 page.render(scale=1.35).to_pil().convert('RGB').save(out/f'page-{i+1:03d}.jpg',quality=90)
 text=reader.pages[i].extract_text() or ''
 if not text.strip(): issues.append({'page':i+1,'issue':'blank text'})
 if '\ufffd' in text or '\u25a0' in text: issues.append({'page':i+1,'issue':'unsupported glyph candidate'})
 if '/tmp/' in text: issues.append({'page':i+1,'issue':'internal path in text'})
 # pdfium geometric rectangles catch content clipping, excluding full-page divider drawings.
 textpage=page.get_textpage()
 count=textpage.count_rects()
 for j in range(count):
  left,bottom,right,top=textpage.get_rect(j)
  if left < -1 or right > 596.28 or bottom < -1 or top > 842.89:
   issues.append({'page':i+1,'issue':'text outside page','rect':[left,bottom,right,top]})

per_sheet=12
for first in range(0,len(document),per_sheet):
 sheet=Image.new('RGB',(4*310,3*455),'#e2e5e2')
 draw=ImageDraw.Draw(sheet)
 for slot,i in enumerate(range(first,min(first+per_sheet,len(document)))):
  page=Image.open(out/f'page-{i+1:03d}.jpg')
  page.thumbnail((294,416))
  x=(slot%4)*310+8; y=(slot//4)*455+23
  sheet.paste(page,(x,y)); draw.text((x,y-17),f'PAGE {i+1:03d}',fill='#111312')
 sheet.save(out/f'sheet-{first//per_sheet+1:02d}.jpg',quality=95)
summary={'pages':len(document),'sheets':(len(document)+per_sheet-1)//per_sheet,'issues':issues,'links':sum(len(p.get('/Annots',[])) for p in reader.pages)}
(out/'review.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False))