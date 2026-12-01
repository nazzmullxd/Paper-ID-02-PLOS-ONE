from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from PIL import Image
from io import BytesIO
import fitz
p=Path('/mnt/data/plos_submission_revised/figures_submission')
W,H=540,550
out=p/'Fig1_vector_source.pdf'
c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1)
c.setTitle('Study design and information decomposition')
ink=HexColor('#1D3040');blue=HexColor('#25628A');green=HexColor('#23756A');muted=HexColor('#657680');edge=HexColor('#B9C7D1')
styles={
 'h':ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=10.3,leading=13,textColor=ink,alignment=TA_LEFT),
 'b':ParagraphStyle('b',fontName='Helvetica',fontSize=8.8,leading=12,textColor=ink,alignment=TA_LEFT),
 'center':ParagraphStyle('center',fontName='Helvetica',fontSize=8.5,leading=11,textColor=ink,alignment=TA_CENTER),
 'small':ParagraphStyle('small',fontName='Helvetica',fontSize=8,leading=10,textColor=muted,alignment=TA_LEFT),
 }
def txt(t,x,top,width,sty='b'):
 a=Paragraph(t,styles[sty]);aw,ah=a.wrap(width,500);a.drawOn(c,x,top-ah);return ah

def card(x,y,w,h,title,lines,bg='#F4F8FC',stroke=edge):
 c.setStrokeColor(stroke);c.setFillColor(HexColor(bg));c.roundRect(x,y,w,h,6,fill=1,stroke=1)
 c.setStrokeColor(stroke);c.line(x+9,y+h-32,x+w-9,y+h-32)
 txt(title,x+10,y+h-10,w-20,'h')
 txt(lines,x+10,y+h-40,w-20,'b')

def arrow(x1,y1,x2,y2,col=blue):
 c.setStrokeColor(col);c.setFillColor(col);c.setLineWidth(1.4)
 c.line(x1,y1,x2,y2)
 import math
 ang=math.atan2(y2-y1,x2-x1)
 a=5;pts=[(x2,y2),(x2-a*math.cos(ang-.42),y2-a*math.sin(ang-.42)),(x2-a*math.cos(ang+.42),y2-a*math.sin(ang+.42))]
 pp=c.beginPath();pp.moveTo(*pts[0]);pp.lineTo(*pts[1]);pp.lineTo(*pts[2]);pp.close();c.drawPath(pp,fill=1,stroke=0)

card(20,452,500,75,'1  Timestamp-defined observations',
     '<b>Observation window:</b> -48 h before referral through +6 h after referral. '
     '<b>Risk set:</b> 133,095 eligible referrals; label = recorded downstream transplantation.',bg='#EAF2F8')
arrow(270,451,270,423)
card(20,297,244,123,'2a  Reference: S + C + M',
     '<b>S</b> - baseline demographics and pathway state<br/>'
     '<b>C</b> - numerical/categorical clinical content<br/>'
     '<b>M</b> - binary measurement presence<br/><br/>'
     'Clinical state plus whether measurements occurred.',bg='#F2F5F8')
card(276,297,244,123,'2b  Augmented: S + C + M + O*',
     '<b>All reference predictors</b> plus richer observation descriptors (<b>O*</b>):'
     '<br/>measurement frequency; recency; observation span; referral-relative timing.',bg='#E9F5F1',stroke=HexColor('#A9CDC3'))
c.setStrokeColor(muted);c.setLineWidth(1.2);c.line(142,297,142,279);c.line(398,297,398,279);c.line(142,279,398,279);arrow(270,279,270,263)
card(20,157,154,102,'3a  Outer evaluation',
     'Six folds: hold <b>one OPO</b> completely untouched as the target; use the other five for development.',bg='#F5F7FC')
card(193,157,154,102,'3b  Model development',
     'Five inner OPO-held-out splits for selection; final fit on development OPOs only.',bg='#F5F7FC')
card(366,157,154,102,'3c  Target prediction',
     'Evaluate XGBoost on the held-out OPO; MLP is a learner-family sensitivity.',bg='#F5F7FC')
arrow(174,202,192,202);arrow(347,202,365,202)
arrow(270,155,270,140)
card(20,52,244,84,'4a  Primary comparison',
     '<b>Discrimination:</b> within-target AP difference (augmented minus reference), AUROC.<br/>'
     '<b>Calibration:</b> Brier score, CITL and calibration slope.',bg='#F2F7FA')
card(276,52,244,84,'4b  Supporting analyses',
     '0 h and +3 h landmarks; pathway exclusion; MLP; '
     'OPO-identification probe; exact-M correspondence perturbation.',bg='#F2F7FA')
c.setFillColor(muted);c.setFont('Helvetica-Oblique',7.6)
c.drawString(21,25,'Time eligibility follows recorded event timestamps; real-time feature availability was not verified.')
c.showPage();c.save()
# Provide a flattened 300 DPI TIFF for journal upload.
d=fitz.open(out); page=d[0]
scale=300/72
pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
Image.open(BytesIO(pix.tobytes('png'))).convert('RGB').save(p/'Fig1.tif',compression='tiff_lzw',dpi=(300,300))
print('generated',pix.width,pix.height,'pixels')
