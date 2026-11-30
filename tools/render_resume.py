"""Export the public résumé HTML to a matching, text-selectable PDF."""
from pathlib import Path
from html import escape
from lxml import html
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph
import sys

root=Path(__file__).resolve().parents[1]
fonts=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('ResumeSans',str(fonts/'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('ResumeSans-Bold',str(fonts/'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('ResumeSans',normal='ResumeSans',bold='ResumeSans-Bold',italic='ResumeSans',boldItalic='ResumeSans-Bold')
ink=colors.HexColor('#283331')
green=colors.HexColor('#235e4c')
def style(key,size,lead,before=0,after=0,bold=False,color=ink,hold=False,indent=0):
 return ParagraphStyle(key,fontName='ResumeSans-Bold' if bold else 'ResumeSans',fontSize=size,leading=lead,spaceBefore=before,spaceAfter=after,textColor=color,keepWithNext=hold,leftIndent=indent,alignment=TA_LEFT)
sty={
'h1':style('name',22,25,after=3,bold=True,hold=True),
'h2':style('section',11.5,14,before=7,after=2,bold=True,color=green,hold=True),
'h3':style('role',9.3,11,before=2,after=1,bold=True,hold=True),
'p':style('paragraph',8.8,11,after=2),
'li':style('bullet',8.8,11,after=1,indent=9),
}
def inline(e):
 out=escape(e.text or '')
 for ch in e:
  if ch.tag=='a':
   out+=f'<a color="#235e4c" href="{escape(ch.get("href") or "", quote=True)}"><u>{inline(ch)}</u></a>'
  elif ch.tag in ['strong','b']: out+='<b>'+inline(ch)+'</b>'
  elif ch.tag=='br':out+='<br/>'
  elif isinstance(ch.tag,str):out+=inline(ch)
  out+=escape(ch.tail or '')
 return out
body=html.parse(str(root/'JAY_HEFFLEY_RESUME.html')).find('body')
items=[]
for e in body:
 if e.tag in sty:items.append(Paragraph(inline(e),sty[e.tag]))
 elif e.tag=='ul':
  for li in e.findall('li'):items.append(Paragraph(inline(li),sty['li'],bulletText='•'))
out=SimpleDocTemplate(str(root/'Jay_Heffley_Resume.pdf'),title='Jay Kenee Heffley | Resume',author='Jay Kenee Heffley',pagesize=letter,leftMargin=43,rightMargin=43,topMargin=31,bottomMargin=31)
out.build(items)
