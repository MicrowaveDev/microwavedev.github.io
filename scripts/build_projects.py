from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hex
from reportlab.lib.utils import simpleSplit
import argparse
from pathlib import Path
parser = argparse.ArgumentParser(description="Build the public one-page AI project overview")
parser.add_argument('--font-dir', type=Path, default=Path('/System/Library/Fonts/Supplemental'))
fonts = parser.parse_args().font_dir
for key,n in [('R','Arial'),('B','Arial Bold'),('S','Georgia')]:
 fm.registerFont(TTFont(key,str(fonts / (n+'.ttf'))))
file=str(Path(__file__).resolve().parents[1] / 'assets' / 'Evgenii_Panichev_Selected_AI_Projects.pdf')
w,h=A4
c=canvas.Canvas(file,pagesize=A4)
c.setTitle('Evgenii Panichev | Selected Projects in AI Engineering')
c.setAuthor('Evgenii Panichev')
ink='#122D40'; teal='#006B61'; body='#243E50'; muted='#475F70'
L=39;R=w-L
def txt(x,t,s,f='R',z=11,k=ink,right=False):
 width=fm.stringWidth(s,f,z)
 if right:x-=width
 assert x>=L-1 and x+width<=R+1,(s,x,width)
 c.setFont(f,z);c.setFillColor(hex(k));c.drawString(x,h-t,s)
 return width
def link(x,t,s,url):
 a=txt(x,t,s,'B',10,teal)
 c.linkURL(url,(x,h-t-3,x+a,h-t+10),relative=0,thickness=0)
def rule(t):
 c.setLineWidth(.65);c.setStrokeColor(hex('#B7CDCD'));c.line(L,h-t,R,h-t)
def section(t,title,role):
 rule(t)
 txt(L,t+29,title,'B',17)
 txt(R,t+28,role,'B',10.6,teal,True)
 return t+54
def para(t,s):
 for line in simpleSplit(s,'R',11.65,R-L-1):
  txt(L,t,line,'R',11.65,body)
  t+=16.6
 return t+9
txt(L,40,'EVGENII PANICHEV','B',12)
txt(R,40,'Senior Software Engineer    /    Porto, Portugal','R',10.6,muted,True)
txt(L,91,'Selected projects in AI engineering','S',27)
t=section(112,'Confidential startup','Developer tools and AI support')
t=para(t,'I designed and introduced Invariants Lab, a product requirements registry that links expected behaviour to code, automated tests and verification results across repositories. When an agent changes shared code, the system identifies affected user flows and checks that the test results match the current code revision.')
t=para(t,'I built tools to orchestrate week-long development workflows with Claude Code and Codex. I assign tasks, track dependencies and save checkpoints so agents can resume interrupted work. An independent agent reviews the implementation and test results before I accept a change.')
t=para(t,'I built a diagnostics MCP server that helps agents investigate production issues in our AI support chat. Agents trace incorrect answers back to their sources, implement assigned fixes and record test results. I use simulated conversations and an LLM judge to evaluate answers. An operator reviews the corrected response before closing the issue.')
t=section(t+4,'Wave Generator','Personal project  /  AI image studio')
t=para(t,'I built a command-line interface that lets an agent turn a story outline into editable scenes and estimate the cost of generating images on cloud GPUs. I can adjust the scenes in a visual editor. A paid run requires the original quote and explicit approval.')
t=para(t,'I built a GPU orchestration system that manages cloud GPU servers on RunPod, allowing multiple users to generate images concurrently using a shared catalog of models and LoRA adapters. I automated model installation, compatibility checks and GPU provisioning, with independent job queues, automatic recovery and configurable spending limits.')
t=section(t+4,'GeeSome','Personal project  /  Open-source publishing platform')
t=para(t,'I built an open-source publishing platform that automates the distribution of images created with Wave Generator. It generates static websites and galleries on IPFS and supports scheduled publishing across multiple social networks.')
t=para(t,'I designed a client-server architecture where the backend manages content and independent publishing queues. For locally connected accounts, the client publishes posts and keeps credentials on the user’s device. I also built a local MCP server that lets AI agents prepare drafts, submit posts for publication and track delivery status.')
assert t < 765, 'Project text overlaps footer'
link(L,t+2,'GeeSome backend on GitHub','https://github.com/galtproject/geesome-node')
link(228,t+2,'GeeSome frontend on GitHub','https://github.com/galtproject/geesome-ui')
rule(776)
link(L,803,'microwavedev.io','https://microwavedev.io/')
link(162,803,'GitHub','https://github.com/MicrowaveDev')
link(238,803,'LinkedIn','https://www.linkedin.com/in/evgenii-panichev/')
link(383,803,'microwave.developer@gmail.com','mailto:microwave.developer@gmail.com')
c.save()
