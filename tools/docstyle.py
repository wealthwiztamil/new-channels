"""docstyle.py file.docx: fonts (Tamil too), table lines, code boxes"""
import sys
from docx import Document
from docx.shared import Pt,RGBColor,Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(sys.argv[1])
def el(t,**k):
    e=OxmlElement(t)
    for a,v in k.items():e.set(qn('w:'+a),v)
    return e
for s in d.styles:
    if s.type not in(1,2):continue
    r=s.element.get_or_add_rPr();f=r.find(qn('w:rFonts'))
    if f is not None:r.remove(f)
    r.insert(0,el('w:rFonts',ascii='Arial',hAnsi='Arial',cs='Nirmala UI',eastAsia='Arial'))
ST={s.style_id:s for s in d.styles}
for n,z in(('Heading 1',20),('Heading 2',14.5),('Heading 3',12)):
    s=ST[n.replace(' ','')];s.font.size=Pt(z);s.font.bold=True;s.font.color.rgb=RGBColor(0x14,0x4a,0x6e);s.paragraph_format.space_before=Pt(16);s.paragraph_format.space_after=Pt(6);s.paragraph_format.keep_with_next=True
for n in('Normal','Body Text','First Paragraph','Compact'):
    s=ST[n.replace(' ','')];s.font.size=Pt(11);s.paragraph_format.space_after=Pt(3 if n=='Compact' else 7);s.paragraph_format.space_before=Pt(0)
for q in d.sections:q.gutter=Cm(0);q.header_distance=q.footer_distance=Cm(1.2);q.page_width,q.page_height=Cm(21),Cm(29.7);q.left_margin=q.right_margin=Cm(2);q.top_margin=q.bottom_margin=Cm(1.9)
for p in d.paragraphs:
    if p.style.style_id=='SourceCode':
        pp=p._p.get_or_add_pPr();b=el('w:pBdr')
        for x in('top','left','bottom','right'):b.append(el('w:'+x,val='single',sz='6',space='6',color='9AB4C6'))
        pp.append(b);pp.append(el('w:shd',val='clear',color='auto',fill='EEF4F8'))
        for r in p.runs:r.font.size=Pt(10)
    if p.style.style_id=='Heading1' and p is not d.paragraphs[0]:p.paragraph_format.page_break_before=True
for t in d.tables:
    n=len(t.columns);W={2:(4.5,12.5),3:(3,11,3),4:(2.4,4.8,4.8,5)}.get(n,(17/n,)*n);t.autofit=False
    for w in t.rows:
        for c,x in zip(w.cells,W):c.width=Cm(x)
    for c,x in zip(t.columns,W):c.width=Cm(x)
    pr=t._tbl.tblPr;b=el('w:tblBorders')
    for x in('top','left','bottom','right','insideH','insideV'):b.append(el('w:'+x,val='single',sz='4',space='0',color='B8C4CC'))
    pr.append(b)
    for c in t.rows[0].cells:
        c._tc.get_or_add_tcPr().append(el('w:shd',val='clear',color='auto',fill='DCE8F0'))
        for p in c.paragraphs:
            for r in p.runs:r.bold=True
    for w in t.rows:
        for c in w.cells:
            for p in c.paragraphs:p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(3)
O=dict(pPr='pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange',
 tblPr='tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription',
 tcPr='cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark',style='name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed qFormat locked personal personalCompose personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr')
for root in(d.element,d.styles.element):
    for k,o in O.items():
        o=o.split()
        for e in root.iter(qn('w:'+k)):
            c=sorted(e,key=lambda x:o.index(x.tag.split('}')[1]) if x.tag.split('}')[1] in o else 99)
            for x in c:e.remove(x)
            for x in c:e.append(x)
for e in d.part.numbering_part.element.iter(qn('w:nsid')):e.set(qn('w:val'),e.get(qn('w:val')).rjust(8,'0'))
d.core_properties.title="Handover: Jeeva's channels";d.save(sys.argv[1])
