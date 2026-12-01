from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,Spacer,KeepTogether,PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4
from pathlib import Path
P=Path('/mnt/data/PLOS_ONE_Updated_Initial_Submission/Supporting_information')
filename=P/'S2_File.pdf'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='MainTitle2',fontName='Helvetica-Bold',fontSize=15,leading=18,spaceAfter=8))
styles.add(ParagraphStyle(name='Sub2',fontName='Helvetica-Bold',fontSize=9.5,leading=13,spaceAfter=4))
styles.add(ParagraphStyle(name='Small2',fontName='Helvetica',fontSize=8.2,leading=11,spaceAfter=6))
styles.add(ParagraphStyle(name='Tcell',fontName='Helvetica',fontSize=7.4,leading=10,spaceAfter=0))
styles.add(ParagraphStyle(name='Titem',fontName='Helvetica-Bold',fontSize=7.7,leading=10))
styles.add(ParagraphStyle(name='Thd',fontName='Helvetica-Bold',textColor=colors.white,fontSize=8,leading=10))
styles.add(ParagraphStyle(name='Grp',fontName='Helvetica-Bold',textColor=colors.HexColor('#172C42'),fontSize=9,leading=12))
# status R=reported, P=partial, NR=not reported, NA=not applicable. Sections below use locations of revised 27 page manuscript and 9 page S1 File.
groups=[
('TITLE & ABSTRACT',[
('1','Model-prediction study title','P','M p.1','Names transplantation endpoint and OPOs; title does not explicitly identify prediction-model development/evaluation.'),
('2','Structured reporting in abstract','P','M pp.1-2','Study, total referrals, model contrast and central estimates supplied; detailed eligibility and intervals remain limited.'),
]),
('INTRODUCTION',[
('3a','Clinical context, existing models, rationale','R','M pp.2-4','Organ procurement, observation-process literature and rationale described.'),
('3b','Intended population, purpose, users','P','M pp.2-4; 22','Population and retrospective evaluation clear; specific intended clinical users and use-case not established.'),
('3c','Known health inequalities','NR','M p.21','Subgroup fairness is acknowledged as unevaluated, but contextual health inequalities are not documented.'),
('4','Objectives and model study type','R','M pp.3-4','Incremental representation question and cross-OPO held-out evaluation clearly specified.'),
]),
('METHODS',[
('5a','Sources and data representativeness','P','M pp.4,21; S pp.7-9','ORCHID sources and target folds identified; representativeness not quantitatively established.'),
('5b','Accrual dates and follow-up','P','M p.5; S pp.7-9','Source-year audit available; exact accrual dates and common endpoint horizon unavailable.'),
('6a','Study setting, site number and location','P','M pp.4,16','Six organ procurement organizations stated; geographic site locations not detailed.'),
('6b','Eligibility criteria','R','M pp.4-5; S p.9','Source cohort, exclusions and +6 h landmark risk set specified.'),
('6c','Treatments and handling','NR','M pp.4-9','Separate treatment-handling description not supplied; applicability requires author judgment.'),
('7','Preprocessing and quality checks','P','M pp.6-10; S pp.1-2','Data cleaning and imputation given; demographic-group-specific preprocessing comparisons not supplied.'),
('8a','Endpoint, horizon and assessment','P','M p.5; S p.9','Recorded transplantation defined; common follow-up horizon absent by data design.'),
('8b','Outcome-assessor qualifications','P','M p.5; S p.9','Existing dataset label reused; original outcome assessors not characterized.'),
('8c','Blinding of outcome assessment','NR','M pp.4-5','No blinding procedure or source-data protocol information established.'),
('9a','Initial predictor selection','R','M pp.3,7-9','Information blocks and representation rationale described.'),
('9b','Predictor definitions and measurement timing','P','M pp.5-9; S pp.1-2','Feature rules specified; timestamp may not equal real-time availability.'),
('9c','Subjective predictor-assessor qualifications','NA','M pp.6-9','Features computed algorithmically from recorded data; original data collection is outside scope.'),
('10','Study size and rationale','P','M pp.4-5,16; S pp.8-9','All available eligible referrals analyzed; no prospective sample-size justification.'),
('11','Missing-data handling','P','M pp.6-10; S pp.1-2','Train-only numeric imputation and categorical processing stated; complete missingness profiling limited.'),
('12a','Data partitioning and validation structure','R','M pp.4,9-10','Six outer held-out OPOs and inner organization-held-out selection described.'),
('12b','Predictor transformation and handling','R','M pp.6-10; S pp.1-2','Clinical values, presence indicators, frequency/timing features and fold-based preprocessing specified.'),
('12c','Model-building methods and tuning','P','M pp.9-10; S p.2','Primary and alternative learners, early stopping and search detailed; portable fitted artifact not provided.'),
('13','Class imbalance and clustering','R','M pp.9-13; S pp.2-3','Domain balancing, AP, paired bootstrap and held-out organizational evaluation described.'),
('14','Fairness methods','P','M p.21','No demographic subgroup evaluation; limitation is explicitly acknowledged.'),
('15','Predictions and how combined','R','M pp.9-11; S p.2','Predicted probabilities and seed aggregation specified.'),
('16','Development versus evaluation differences','R','M pp.4-5,16; S pp.7-9','All OPOs derive from one resource; held-out sites and outcome prevalences contrasted.'),
('17','Ethics approval and consent','P','M p.23','MIT source-study IRB and author-reported statement that secondary analysis needed no further approval included; no separate exemption letter supplied.'),
]),
('OPEN SCIENCE',[
('18a','Funding and role','R','M p.23','Authors confirm no specific funding.'),
('18b','Conflicts of interest','R','M p.24','No competing interests declared.'),
('18c','Protocol availability','NR','M pp.4-13','No accessible protocol or verified no-protocol statement provided.'),
('18d','Study registration','NR','M p.24','Clinical-trial registration identified as not applicable; observational study registration not confirmed.'),
('18e','Data availability','P','M pp.22-23','Restricted PhysioNet ORCHID source and publicly linked Kaggle results reported; the completeness and permissibility of individual files were not audited.'),
('18f','Code availability','P','M p.23','GitHub repository publicly lists orchid-ml.ipynb; code was not independently executed.'),
('19','Patient and public involvement','NR','M pp.4-23','No involvement statement verified; authors should confirm actual participation/nonparticipation.'),
]),
('RESULTS',[
('20a','Cohort flow and outcome counts','R','M pp.4-5,16; S p.9','133,101 source referrals, six exclusions and 8,968 positive labels described.'),
('20b','Participants, predictors and missingness','P','M p.16; S pp.7-9','OPO-level counts, outcomes and observation environments; demographic subgroup and missingness tables limited.'),
('20c','Development versus evaluation characteristics','P','M p.16; S pp.7-9','Target observation environment and prevalence shown; complete baseline covariate distributions not supplied.'),
('21','Sample sizes in each analysis','P','M pp.4,16; S pp.6,9','OPO outcome counts and alternative-landmark cohorts reported; full fit-by-fit event counts limited.'),
('22','Fully specified model for independent use','P','M pp.7-10; S pp.1-2','Algorithm and specifications given, but deployable prediction model object not supplied.'),
('23a','Performance estimates, uncertainty, subgroups','P','M pp.13-17; S pp.3-6','OPO performance and paired intervals reported; demographic subgroup metrics absent.'),
('23b','Heterogeneity across clusters','R','M pp.13-17; S pp.3-9','Performance and calibration are reported by held-out OPO.'),
('24','Model updating/recalibration results','P','M pp.14-16; S p.5','Target-blind Platt recalibration evaluated; operational updated-model artifact not supplied.'),
]),
('DISCUSSION',[
('25','Interpretation and fairness context','R','M pp.17-23','Modest heterogeneous gain, calibration trade-off and fairness limitations discussed.'),
('26','Limitations and generalizability','R','M pp.21-22','No common horizon, temporal availability, internal-external validation and bootstrap scope stated.'),
('27a','Unavailable inputs in intended use','P','M pp.6-10,22','Computational imputation rules defined; prospective implementation procedures not established.'),
('27b','User interaction and expertise','NR','M pp.22-23','User interface, handling and expertise requirements not studied.'),
('27c','Next studies before use','R','M pp.21-23','Prospective availability assessment, external validation, calibration and clinical-utility analysis proposed.'),
])
]
absmap=[
('1','Title','P','M p.1','Outcome stated, but study type not explicit in title.'),
('2','Context','R','M pp.1-2','OPO observation and documentation setting introduced.'),
('3','Objective','R','M pp.1-2','Increment beyond measurement presence and calibration evaluation.'),
('4','Source','R','M pp.1-2','ORCHID named.'),
('5','Setting and participants','P','M pp.1-2','Six OPOs and number of referrals; full eligibility detail in Methods.'),
('6','Outcome','P','M pp.1-2','Recorded transplantation; missing fixed horizon discussed outside abstract.'),
('7','Model methods','R','M pp.1-2','XGBoost/MLP and leave-one-OPO-out described.'),
('8','Performance metrics','R','M pp.1-2','AP effect, range, calibration example.'),
('9','Participants and events','P','M pp.1-2','N=133,095, without total positive outcome count in abstract.'),
('10','Predictor information','R','M pp.1-2','Reference and augmented representations described.'),
('11','Precision/uncertainty','P','M pp.1-2','Range of site-specific effects, but no confidence limits in abstract.'),
('12','Interpretation','R','M pp.1-2','Modest gains and calibration limitations acknowledged.'),
('13','Registration','NR','M pp.1-2','No verified observational-study registry/protocol record.')
]

def p(t,sty='Tcell'):return Paragraph(t,styles[sty])
def info_table(entries, headers, widths):
 arr=[[p(x,'Thd') for x in headers]]
 for item,topic,status,loc,note in entries:
  if len(headers)==4:
   arr.append([p(item,'Titem'),p(topic,'Tcell'),p(status,'Titem'),p(f'<b>{loc}</b><br/>{note}')])
  else: raise RuntimeError()
 t=Table(arr,colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#17304B')),
                         ('LINEBELOW',(0,0),(-1,0),0.7,colors.HexColor('#17304B')),
                         ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
                         ('TOPPADDING',(0,0),(-1,0),7),('BOTTOMPADDING',(0,0),(-1,0),7),
                         ('TOPPADDING',(0,1),(-1,-1),5),('BOTTOMPADDING',(0,1),(-1,-1),5),
                         ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F2F5F8')]),
                         ('LINEBELOW',(0,1),(-1,-2),0.2,colors.HexColor('#DDE4EA'))]))
 return t
story=[p('S2 File. TRIPOD+AI reporting checklist','MainTitle2'),
       p('<b>Manuscript:</b> Measurement frequency and timing in predicting recorded transplantation across organ procurement organizations: Transportability and calibration','Small2'),
       p('<b>Journal:</b> PLOS ONE &nbsp;&nbsp; <b>Study:</b> retrospective prediction-model development and organization-held-out evaluation','Small2'),
       p('<b>Author list:</b> Nazmul Huda; Iftekhar Ahmed; Md Zahidul Islam; Md Mahfuzul Haque; Prime Biswajit Barua; Arijit Barua; Md. Zidan Talukder','Small2'),
       p('<b>Correspondence:</b> 23203097@iubat.edu; ORCID: 0009-0002-4945-7418 (provided by corresponding author). The seven author names and order are retained from the manuscript.','Small2'),
       p('<b>Legend:</b> R = reported; P = partially reported; NR = not reported or not established from materials; NA = not applicable with rationale. M = numbered page in revised <i>main.pdf</i>; S = numbered page in S1 File. All entries map the current 27-page main manuscript and 9-page S1 File.','Small2'),
       p('This is an item-by-item reporting map, <b>not</b> a certification of full TRIPOD+AI adherence. Missing study details, registration, approvals or reproducibility artifacts have not been invented. Item labels are abbreviated from Collins GS et al., <i>BMJ</i> 2024;385:e078378 (TRIPOD+AI; CC BY 4.0), DOI: 10.1136/bmj-2023-078378.','Small2'),Spacer(1,5)]
for name,entries in groups:
 story.append(p(name,'Grp'));story.append(Spacer(1,5))
 story.append(info_table(entries,['Item','TRIPOD+AI reporting topic','Status','Where reported / limitation'],[31,146,43,291]))
 story.append(Spacer(1,11))
story.append(Spacer(1,12));story.append(p('Appendix. TRIPOD+AI for Abstracts mapping','MainTitle2'))
story.append(p('Supplementary mapping of the 13 abstract items; full study limitations and reporting gaps are described in the main checklist.','Small2'))
story.append(info_table(absmap,['Item','Abstract reporting topic','Status','Where reported / limitation'],[31,146,43,291]))
story.append(Spacer(1,10))
story.append(p('<b>Editorial notes:</b> Seven authors, corresponding contact and ORCID, funding, competing interests and contributions were confirmed by the supplying author; approval by each listed coauthor is not independently verified. Authors report no separate ethics approval was needed for their secondary analysis. Protocol/registration and patient/public involvement remain unresolved. GitHub and Kaggle are linked, but code and results were not independently reproduced or audited for the complete minimal data set.','Small2'))
def footer(c,doc):
 c.saveState();w,h=A4
 c.setStrokeColor(colors.HexColor('#D5DDE5'));c.line(42,37,w-42,37)
 c.setFont('Helvetica',7.5);c.setFillColor(colors.HexColor('#66788B'))
 c.drawString(42,25,'S2 File | TRIPOD+AI reporting map | PLOS ONE initial submission')
 c.drawRightString(w-42,25,str(doc.page))
 c.restoreState()
doc=SimpleDocTemplate(str(filename),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=45,bottomMargin=53,title='TRIPOD+AI Checklist - PLOS ONE',author='Nazmul Huda and coauthors')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('created',filename)
