"""Typeset Beam-Clock-Cosmology-final.md -> .pdf (ReportLab, Noto Serif, A4).
Recovered from the v1.4 build script (/tmp/mkpdf.py), same method, plus two v1.5 fixes found by visual check:
Noto Serif lacks the math symbols below (v1.4 PDF silently dropped minus
signs etc.), so those glyphs fall back to Noto Sans Math; and theta*/z*
are protected from the italic-asterisk regex.
Needs reportlab, e.g. /tmp/pdfvenv/bin/python typeset_paper.py
"""
import re,html,pathlib
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER,TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,HRFlowable,KeepTogether
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F="/usr/share/fonts/truetype/noto/"
pdfmetrics.registerFont(TTFont("Serif",F+"NotoSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B",F+"NotoSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-I",F+"NotoSerif-Italic.ttf"))
try: pdfmetrics.registerFont(TTFont("Serif-BI",F+"NotoSerif-BoldItalic.ttf"))
except: pdfmetrics.registerFont(TTFont("Serif-BI",F+"NotoSerif-Bold.ttf"))
pdfmetrics.registerFontFamily("Serif",normal="Serif",bold="Serif-B",italic="Serif-I",boldItalic="Serif-BI")
pdfmetrics.registerFont(TTFont("Sym",F+"NotoSansMath-Regular.ttf"))
SYM="−∂≤√∇≲→≥∫≡≫∝≠∼∎≳≈"  # absent from Noto Serif cmap
root=pathlib.Path.home()/"workspace/beam-theory"
lines=(root/"Beam-Clock-Cosmology-final.md").read_text().splitlines()
def st(n,**k):
 d=dict(fontName="Serif",fontSize=10.5,leading=15,alignment=TA_JUSTIFY,spaceAfter=6);d.update(k);return ParagraphStyle(n,**d)
body=st("b"); title=st("t",fontName="Serif-B",fontSize=19,leading=24,alignment=TA_CENTER,spaceAfter=12)
h2=st("h2",fontName="Serif-B",fontSize=13,leading=17,spaceBefore=14,spaceAfter=6,alignment=0)
h3=st("h3",fontName="Serif-B",fontSize=11.5,leading=15,spaceBefore=10,alignment=0)
ctr=st("c",alignment=TA_CENTER); cell=st("cell",fontSize=8.5,leading=11,alignment=0,spaceAfter=0)
eq=st("eq",fontSize=10,leading=14,leftIndent=18,alignment=0)
def fmt(t):
 t=html.escape(t)
 for i,lit in enumerate(("θ*","z*","stage*.md","_*_*.py")): t=t.replace(lit,f"\x00{i}\x00")
 t=re.sub(r"`([^`]+)`",r"<font face='Serif-I'>\1</font>",t)
 t=re.sub(r"\*\*([^*]+)\*\*",r"<b>\1</b>",t)
 t=re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)",r"<i>\1</i>",t)
 for i,lit in enumerate(("θ*","z*","stage*.md","_*_*.py")): t=t.replace(f"\x00{i}\x00",lit)
 return re.sub("["+SYM+"]",lambda m:f"<font face='Sym'>{m.group(0)}</font>",t)
story=[];i=0;first=True
while i<len(lines):
 l=lines[i]
 if not l.strip(): i+=1;continue
 if l.startswith("# "): story.append(Paragraph(fmt(l[2:]),title));i+=1;continue
 if l.startswith("## "): story.append(Paragraph(fmt(l[3:]),h2));i+=1;continue
 if l.startswith("### "): story.append(Paragraph(fmt(l[4:]),h3));i+=1;continue
 if l.strip().startswith("|"):
  rows=[]
  while i<len(lines) and lines[i].strip().startswith("|"):
   cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
   if not all(set(c)<=set("-: ") for c in cells): rows.append(cells)
   i+=1
  ncol=max(len(r) for r in rows); W=170*mm
  data=[[Paragraph(fmt(c),cell) for c in r+[""]*(ncol-len(r))] for r in rows]
  widths=[30*mm,W-30*mm] if ncol==2 and rows[0][0]=="Channel" else [W/ncol]*ncol
  t=Table(data,colWidths=widths,repeatRows=1)
  t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#eeeeee")),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
  story += [t,Spacer(1,6)];continue
 # paragraph block
 block=[]
 while i<len(lines) and lines[i].strip() and not lines[i].startswith("#") and not lines[i].strip().startswith("|"):
  block.append(lines[i]);i+=1
 # indented equation lines separate
 buf=[]
 def flush():
  if buf:
   txt=" ".join(x.strip() for x in buf)
   story.append(Paragraph(fmt(txt), ctr if len(story)<8 and len(txt)<160 else body));buf.clear()
 for b in block:
  if b.startswith("    ") and b.strip():
   flush(); story.append(Paragraph(fmt(b.strip()),eq))
  else: buf.append(b)
 flush()
def footer(c,d):
 c.saveState();c.setFont("Serif",8.5);c.drawCentredString(A4[0]/2,13*mm,str(d.page));c.restoreState()
doc=SimpleDocTemplate(str(root/"Beam-Clock-Cosmology-final.pdf"),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=18*mm,bottomMargin=18*mm,title="Beam Clock Cosmology",author="Domenic Lipoma")
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print("built")
