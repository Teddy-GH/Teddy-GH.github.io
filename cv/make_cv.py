from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, Table, TableStyle
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import sys
F='/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C',F+'Carlito-Regular.ttf'));pdfmetrics.registerFont(TTFont('CB',F+'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI',F+'Carlito-Italic.ttf'));pdfmetrics.registerFont(TTFont('CBI',F+'Carlito-BoldItalic.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('C',normal='C',bold='CB',italic='CI',boldItalic='CBI')
INK=HexColor('#111111');SOFT=HexColor('#55504a');BRICK=HexColor('#b8321b')
name=ParagraphStyle('n',fontName='CB',fontSize=24,leading=27,textColor=INK)
role=ParagraphStyle('r',fontName='CB',fontSize=12.5,leading=16,textColor=BRICK,spaceBefore=2)
contact=ParagraphStyle('c',fontName='C',fontSize=10,leading=14,textColor=SOFT,spaceBefore=4)
h=ParagraphStyle('h',fontName='CB',fontSize=11.5,leading=14,textColor=BRICK,spaceBefore=9,spaceAfter=2)
body=ParagraphStyle('b',fontName='C',fontSize=10.2,leading=13.3,textColor=INK)
jt=ParagraphStyle('jt',fontName='CB',fontSize=11,leading=14,textColor=INK,spaceBefore=6)
meta=ParagraphStyle('m',fontName='C',fontSize=9.5,leading=12.5,textColor=SOFT,spaceAfter=2)
bul=ParagraphStyle('bu',parent=body,leftIndent=11,bulletIndent=2,spaceBefore=1)
L=lambda url,text:f'<link href="{url}" color="#55504a"><u>{text}</u></link>'
rule=lambda:HRFlowable(width='100%',thickness=0.6,color=HexColor('#cfc9c1'),spaceBefore=1,spaceAfter=3)
def sec(t):return [Paragraph(t.upper(),h),rule()]
def job(title,where,points):
    head=[Paragraph(title,jt),Paragraph(where,meta)]
    items=[Paragraph(p,bul,bulletText='•') for p in points]
    return [KeepTogether(head+items[:1])]+items[1:]
s=[]
s+=[Paragraph('Tewodros Girma',name),Paragraph('Senior AI/Fullstack Engineer, 13+ years',role),
 Paragraph('Website: '+L('https://teddy-gh.github.io/','teddy-gh.github.io')+' &nbsp;·&nbsp; Email: '+L('mailto:teddygirma20@gmail.com','teddygirma20@gmail.com'),contact),
 Paragraph('LinkedIn: '+L('https://www.linkedin.com/in/tewodrosgirma/','linkedin.com/in/tewodrosgirma')+' &nbsp;·&nbsp; GitHub: '+L('https://github.com/Teddy-GH','github.com/Teddy-GH'),ParagraphStyle('c2',parent=contact,spaceBefore=0)),
 Paragraph('Addis Ababa, Ethiopia (UTC+3) &nbsp;·&nbsp; English and Amharic',ParagraphStyle('c3',parent=contact,spaceBefore=0))]
s+=sec('Profile')
s+=[Paragraph("I build AI systems that run in production: agents, the tools they call, and the full-stack products around them. Today I turn enterprise APIs into safe, governed tools for AI agents using the Model Context Protocol (MCP), Azure API Management and Python services. Before AI, I spent a decade shipping SaaS, fintech, healthcare and education platforms for clients in the US, Canada and Ethiopia, and leading the teams that built them.",body)]
s+=sec('Experience')
s+=job('AI/Fullstack Engineer, Internova Travel Group','Contract, remote (United States), 05/2026 to present',[
 'Exposed 10 to 15 travel provider and AI model APIs as MCP tools through a shared Azure API Management gateway, giving AI agents governed, audited access to live travel data.',
 'Architect a multi-tenant AI travel booking platform for corporate travel clients on FastAPI, PostgreSQL, Redis, Azure Service Bus and Microsoft Entra ID single sign-on.',
 'Build RAG pipelines, streaming AI chat in Next.js and tool-calling workflows across Anthropic, OpenAI and Azure OpenAI models.',
 'Lead design reviews on policy and rules engines, covering transactional safety, validation of AI output and data clean-up risk.'])
s+=job('Head of Customer Experience, Kifiya Financial Technology','Addis Ababa, 03/2026 to present',[
 'Lead product engineering for customer-facing platforms: design systems, micro-frontend architecture, performance and observability, with Product, Design and SRE teams; mentor engineers.'])
s+=job('Senior Software Engineer, Kifiya Financial Technology','Addis Ababa, 01/2025 to 03/2026',[
 'Led backend architecture for ShegaFre, an agricultural value chain platform, delivering contract, farmer profile and user management modules with Java Spring Boot and React 19.',
 "Built eVoucher's organization, region and farmer modules; eVoucher, delivered with the Agricultural Transformation Institute, distributes farm inputs and loans by credit score.",
 "Secured both platforms with Microsoft Identity and JWT, and set the team's unit testing standard."])
s+=job('Senior Software Engineer and Team Lead, Excellerent Solutions','08/2020 to 07/2025, including client projects for Engage2Excel (Canada, 02/2023 to 01/2025) and TeleTracking (United States, 01/2025 to 04/2025)',[
 'Architected a B2B recognition SaaS for Engage2Excel that grew revenue and customer satisfaction by 20%, at 98% uptime, and led the engineering team that built it.',
 'Brought in test-driven development, cutting production bugs by 25%; built a Storybook component library that cut development time by 25%.',
 "Shipped the company's first Progressive Web App in Next.js, lifting mobile engagement by 30%.",
 'Led delivery of the EPP platform (10,000+ users) and the Debias survey platform, which earned a client Certificate of Recognition, with React, Angular and .NET Core; Azure DevOps CI/CD cut deployment errors by 30%.',
 "Built The Pittsburgh Study's research survey platform: a .NET Core 3.1 API on clean architecture with an Angular 10 front end.",
 "Built metric and forecast features for TeleTracking's OPUS hospital operations platform in React, Redux and Tailwind CSS, and scenario and campus APIs in Python on AWS Lambda, Terraform and Snowflake, in a microservices and micro-frontend design."])
s+=job('Senior Software Engineer, contracts for Dusseauand and SETVI','05/2023 to 07/2023 and 08/2022 to 10/2022',[
 'Built a safety-policy survey platform with branching logic on Next.js, Supabase and Edge Functions; delivered a campaign management feature with React, TypeScript and GraphQL.'])
s+=job('Software Developer, Moha Softdrinks','10/2016 to 08/2020',[
 'Led a team of 3 to build Vehicle Gate Pass, a React fleet app with a Node.js GraphQL back end that tracks vehicles and fuel use, and an e-commerce app for retailers on the same stack.',
 'Gathered requirements, wrote requirement documents and customized Microsoft Dynamics NAV ERP workflows across departments with stakeholders.',
 'Automated A/B and multivariate testing.'])
s+=job('Application Developer, Hawassa University','11/2013 to 12/2016',[
 'Built an e-learning and campus platform (React, React Native, Node.js) earning over 1 million ETB a month, and integrated the Koha library system, cutting book procurement costs by 23% in the first quarter.',
 'Led the teams that built a hospital management system for Aynalem Primary Hospital (Angular, Node.js, PostgreSQL) and a revenue management system for the forestry campus (.NET MVC, SQL Server).',
 'Built LabSys, a chemical lab inventory and sales system, with Angular, Node.js and PostgreSQL.'])
s+=[KeepTogether(sec('Selected project')+[Paragraph('YeneGwezna, an Ethiopian road trip planner',jt),
 Paragraph('.NET 9 microservices with domain-driven design and CQRS, GPT-4o streaming over server-sent events, Amadeus travel data, Mapbox routing and Stripe payments, with a React, Vite and Tailwind CSS front end.',body)])]
sk=[('Agentic AI', 'MCP servers and tool design, agent orchestration, multi-agent systems, RAG, prompt engineering and evaluation, generative AI, LangChain, Anthropic, OpenAI and Azure OpenAI'), ('Architecture', 'Solution architecture, multi-tenant SaaS, schema-per-tenant PostgreSQL, microservices and micro-frontends, DDD and CQRS, clean architecture, Microsoft Entra ID, Redis, Azure Service Bus'), ('Backend', 'Python and FastAPI, .NET, ASP.NET Core and C#, Java and Spring Boot, Node.js, Express and NestJS, REST and GraphQL, Entity Framework, Dapper, TypeORM, Hangfire'), ('Frontend and mobile', 'React, Next.js, TypeScript, Angular, RxJS, Redux, NGXS, Tailwind CSS, Ant Design, React Native, PWAs, Storybook'), ('Data and ML', 'Machine learning, data engineering, fraud detection, credit scoring, time series forecasting, Snowflake, PostgreSQL, SQL Server, MongoDB'), ('Cloud and delivery', 'Azure, API Management and Azure Functions, AWS Lambda, Terraform, Docker, Kubernetes, Azure DevOps, GitHub Actions, GitLab CI, Bitbucket, TDD with Jest, RTL and xUnit')]
W=A4[0]-36*mm
t=Table([[Paragraph(f'<b>{a}</b>',body),Paragraph(b,body)] for a,b in sk],colWidths=[34*mm,W-34*mm],hAlign='LEFT')
t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
s+=[KeepTogether(sec('Skills')+[t])]
CERTS=[('GitHub Copilot for System-Level Development', 'LinkedIn', 'Dec 2026'), ('Software Development Life Cycle (SDLC)', 'LinkedIn', 'Dec 2026'), ('Kifiya AI Mastery Training Program (KAIM)', '10 Academy', 'Sep 2025'), ('JavaScript and Node.js certificate', 'HackerRank', 'Apr 2023'), ('React (Basic) certificate', 'HackerRank', 'Apr 2023'), ('Triplebyte Certified', 'Triplebyte', 'Nov 2022, renewed Apr 2023')]
s+=[KeepTogether(sec('Certifications')+[Paragraph(f'<b>{n}</b>, {i}, {d}',bul,bulletText='•') for n,i,d in CERTS])]
s+=[KeepTogether(sec('Education and recognition')+[Paragraph('<b>BSc in Information Science</b>, Jimma University, 2008 to 2010',body),Spacer(1,3),
 Paragraph('Client Certificate of Recognition for the Debias survey platform (2022); Certificate of Recognition for a digital advertising board (2018); Employee of the Month, Hawassa University (2015).',body)])]
def foot(c,d):
    c.saveState();c.setFont('C',8.5);c.setFillColor(SOFT)
    c.drawString(18*mm,8*mm,'Tewodros Girma · teddy-gh.github.io');c.drawRightString(A4[0]-18*mm,8*mm,f'Page {d.page}');c.restoreState()
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=13*mm,bottomMargin=15*mm,
 title='Tewodros Girma CV',author='Tewodros Girma',subject='Senior AI/Fullstack Engineer CV',keywords='AI engineer, MCP, agentic AI, fullstack, Azure, FastAPI')
doc.build(s,onFirstPage=foot,onLaterPages=foot)
print('ok')
