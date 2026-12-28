from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
root=Path(__file__).resolve().parents[1]
out=root/'dist/resume/Rick-Aversano-Resume.pdf'
styles={
 'name':ParagraphStyle('name',fontName='Helvetica-Bold',fontSize=25,leading=28,spaceAfter=7),
 'title':ParagraphStyle('title',fontName='Helvetica-Bold',fontSize=11,leading=14,spaceAfter=7),
 'contact':ParagraphStyle('contact',fontName='Helvetica',fontSize=9,leading=13,spaceAfter=12),
 'section':ParagraphStyle('section',fontName='Helvetica-Bold',fontSize=10,leading=13,spaceBefore=13,spaceAfter=8,textColor=HexColor('#24394b'),keepWithNext=True),
 'role':ParagraphStyle('role',fontName='Helvetica-Bold',fontSize=10.5,leading=14,spaceBefore=8,spaceAfter=2,keepWithNext=True),
 'date':ParagraphStyle('date',fontName='Helvetica',fontSize=9,leading=12,spaceAfter=6,keepWithNext=True),
 'body':ParagraphStyle('body',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=7),
 'bullet':ParagraphStyle('bullet',fontName='Helvetica',fontSize=10,leading=13.6,leftIndent=10,firstLineIndent=-10,spaceAfter=5),
}
story=[]
def p(t,k='body'):story.append(Paragraph(t,styles[k]))
def bullet(t):p('• '+t,'bullet')
def role(company,title,dates):p(company+' | '+title,'role');p(dates,'date')
p('RICK AVERSANO','name')
p('OPERATIONAL AND STRATEGIC LEADERSHIP','title')
p('Los Angeles, California | 310.483.4796 | <a href="mailto:raversano91@gmail.com">raversano91@gmail.com</a><br/><a href="https://arrowfinder.github.io/rick-aversano-career/">arrowfinder.github.io/rick-aversano-career</a>','contact')
p('EXECUTIVE PROFILE','section')
p('Operations leader with 10+ years of experience across collegiate athletics, major venues, live events, and entertainment technology. Builds teams, translates strategy into operating plans, and coordinates complex networks of employees, vendors, clients, and partners. Experience spans a 50-person studio, a Division I football program with $25M+ in annual operating budgets, and event workforces of up to 1,500.')
p('Immerses in the business to understand its people, dependencies, and priorities. Establishes shared expectations and communication across disciplines so teams can execute, adapt under pressure, and deliver.')
p('CORE EXPERTISE','section')
p('Strategic planning • Business operations • Cross-functional leadership • Team building and workforce planning • Budget administration • Vendor and contract management • Client and partner delivery • Venue and event operations • Travel logistics • Process improvement • Crisis response • Facilities coordination')
p('PROFESSIONAL EXPERIENCE','section')
role('AMGI Studios, Burbank, CA','General Manager / Director of Operations','February 2022 - Present')
bullet('Lead organization-wide operations and planning across production, engineering, creative, facilities, and administrative functions in a studio of approximately 50 employees.')
bullet('Recruited and onboarded 30+ employees, building cross-functional teams and a collaborative culture through rapid studio growth. Established workflows, accountability, and resource plans across concurrent projects.')
bullet('Drove operational improvements that contributed to more than $30M in revenue generation between 2023 and 2025; partnered with executives on priorities, operating plans, budgets, and organizational development.')
bullet('Coordinated client production including Coldplay animation and Netflix work, the development of the My Pet Hooligan universe, and ClickZero initiatives in agentic commerce.')
bullet('Managed partner requirements and team execution across payment networks, distribution platforms, exchange-listing initiatives, legal counsel, and external engineering and marketing firms. Relationships included Visa, Mastercard, Animoca Brands, Epic Games, Steam, and Fenwick &amp; West.')
bullet('Directed client coordination and delivery for Salesforce and Yum! Brands AI initiatives, connecting client needs with internal capabilities, project plans, and external resources.')
role('UCLA Football, Westwood, CA','Director of Football Operations &amp; NFL Liaison','January 2019 - January 2022')
bullet('Directed daily operations supporting 120+ student-athletes and 40+ full-time staff, with oversight of annual operating budgets exceeding $25M and a $15M annual travel budget.')
bullet('Led the program off the field: daily itineraries, academics, housing, team travel, family logistics, facilities, vendors, and coordination with media, compliance, conferences, and public agencies.')
story.append(PageBreak())
p('PROFESSIONAL EXPERIENCE CONTINUED','section')
role('UCLA Football','Director of Football Operations &amp; NFL Liaison, continued','January 2019 - January 2022')
bullet('Coordinated nationwide travel for parties exceeding 200 people, including charter flights, six-bus movements, hotels, meals, security, stadium access, equipment, and team schedules. Managed service delivery with United Airlines, Transportation Charter Services, Lux Bus America, Marriott, and other providers.')
bullet('Led operational coordination through the 2020 COVID-19 season, aligning testing logistics, protocols, communications, credentialing, and emergency response with medical, coaching, and administrative teams.')
bullet('Served as the primary liaison with NFL organizations for scouting, player evaluations, and athlete relations. Maintained relationships with campus leaders, alumni, donors, coaches, players, and families.')
bullet('Coordinated game-day operations and external stakeholders at the Rose Bowl; developed a comprehensive security and credentialing system for the Wasserman Football Center.')
role('UCLA Football, Westwood, CA','Assistant Director of Football Operations','September 2017 - December 2018')
bullet('Supported daily football operations, recruiting visits, team travel, scheduling, and facility issue resolution. Coordinated accommodations, transportation, meals, and events for prospective student-athletes and families.')
bullet('Managed study hall operations and academic-support coordination; assisted with NFL scouting and liaison activities and maintained working relationships across coaching, athletics, campus departments, and vendors.')
role('UCLA Athletics, Westwood, CA','Assistant Director of Operations, Events','January 2016 - September 2017')
bullet('Managed home-event operations for 11 NCAA Division I programs, including staffing, budgets, crowd management, security, and venue readiness across UCLA facilities.')
bullet('Coordinated concessions, custodial services, production crews, officials, team contacts, guest services, police, and fire personnel, holding service providers accountable to event requirements.')
bullet('Supported NCAA and MPSF events and championships hosted by UCLA. Coordinated broadcast arrivals, setup, camera positions, and operational requirements with Pac-12 Networks, ESPN, and Fox Sports.')
bullet('Delivered events across venues including Pauley Pavilion, Drake Stadium, Spieker Aquatics Center, Wooden Center, Easton Stadium, and Jackie Robinson Stadium; recruited, trained, and supervised event staff.')
role('Contemporary Services Corporation, Torrance, CA','Event Manager, Rose Bowl Stadium','April 2014 - January 2016')
bullet('Managed the daily Rose Bowl client relationship and live-event security operations; supervised and coordinated workforces of up to 1,500 across sporting events, concerts, and entertainment productions.')
bullet('Oversaw back-of-house live-event operations at the Hollywood Bowl and the Forum, plus overnight event security supervision at Coachella and Stagecoach.')
bullet('Improved recruiting and hiring workflows, onboarding 250+ employees in 12 months. Coordinated staffing, crowd management, venue leadership, production companies, and talent-management teams.')
p('EDUCATION','section')
p('<b>University of Northern Colorado</b><br/>Bachelor of Arts in Human Communication | Minor in Sports and Exercise Science<br/><b>NCAA Division I Scholarship Football Student-Athlete</b> | 2010 - 2013')
def footer(c,doc):
 c.saveState();c.setStrokeColor(HexColor('#b7bec3'));c.setLineWidth(.4);c.line(43,37,569,37);c.setFont('Helvetica',8);c.setFillColor(HexColor('#53606b'));c.drawString(43,25,'RICK AVERSANO | OPERATIONS LEADERSHIP');c.drawRightString(569,25,str(doc.page));c.restoreState()
doc=SimpleDocTemplate(str(out),pagesize=(612,792),rightMargin=43,leftMargin=43,topMargin=35,bottomMargin=47,title='Rick Aversano | Professional Resume',author='Rick Aversano')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
import fitz
pdf=fitz.open(out);print('Pages:',len(pdf))
for i,page in enumerate(pdf):
 page.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save('/tmp/rick-resume-page-'+str(i+1)+'.png')
print('Text characters:',sum(len(p.get_text()) for p in pdf))
