import math, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle, FancyBboxPatch, Polygon

SISTEMA="LetterPlay"
COR="#233652"; FILL="#EEF2F8"
fig,ax=plt.subplots(figsize=(8.6,9.4),dpi=200)
ax.set_xlim(0.2,12.0); ax.set_ylim(-1.0,11.6); ax.set_aspect('equal'); ax.axis('off')

# sistema
ax.add_patch(FancyBboxPatch((2.9,-0.85),8.6,12.2,boxstyle="round,pad=0,rounding_size=0.25",fc='none',ec=COR,lw=1.6))
ax.text(7.2,11.0,SISTEMA,ha='center',va='center',fontsize=13,color='black')

cases={}
def case(key,label,x,y,a=1.3,b=0.28):
    ax.add_patch(Ellipse((x,y),2*a,2*b,fc=FILL,ec=COR,lw=1.1,zorder=3))
    ax.text(x,y,label,ha='center',va='center',fontsize=8.6,zorder=4,linespacing=1.15)
    cases[key]=(x,y,a,b)

X=5.4
gen=[("cad","Cadastrar-se"),("logout","Fazer logout"),("list","Listar jogos"),
     ("busca","Buscar jogo"),("det","Ver detalhes do jogo"),("avals","Ver avaliações do jogo")]
for i,(k,l) in enumerate(gen): case(k,l,X,10.4-0.8*i,a=1.7,b=0.3)
ylog=[("aval","Avaliar jogo\n(nota, comentário e estado)"),("bib","Ver Minha biblioteca"),
      ("perf","Ver perfil"),("rel","Consultar relatórios")]
for i,(k,l) in enumerate(ylog): case(k,l,X,5.0-0.8*i,a=1.7,b=0.38 if k=="aval" else 0.3)
adm=[("cjogo","Cadastrar jogo"),("ejogo","Editar jogo"),("xjogo","Excluir jogo")]
for i,(k,l) in enumerate(adm): case(k,l,X,1.3-0.8*i,a=1.7,b=0.3)
case("login","Fazer login",10.0,5.7,a=1.05,b=0.3)

def boundary(k,px,py):
    cx,cy,a,b=cases[k]; dx,dy=px-cx,py-cy
    t=1/math.sqrt((dx/a)**2+(dy/b)**2); return cx+t*dx,cy+t*dy

def actor(x,y,label):
    ax.add_patch(plt.Circle((x,y+0.38),0.16,fc='white',ec=COR,lw=1.8,zorder=3))
    for (xa,ya,xb,yb) in [(x,y+0.22,x,y-0.18),(x-0.3,y+0.1,x+0.3,y+0.1),(x,y-0.18,x-0.24,y-0.55),(x,y-0.18,x+0.24,y-0.55)]:
        ax.plot([xa,xb],[ya,yb],color=COR,lw=1.8,solid_capstyle='round',zorder=3)
    ax.text(x,y-0.82,label,ha='center',va='center',fontsize=10,fontweight='bold')
UX,UY=1.3,5.7; AX,AY=1.3,0.6
actor(UX,UY,"Usuário"); actor(AX,AY,"Admin")

for k,_ in gen+ylog+[("login","")]:
    cx,cy,a,b=cases[k]
    ax.plot([UX+0.3,cx-a],[UY-0.1 if k!="login" else UY,cy],color='black',lw=0.8,zorder=2)
for k,_ in adm:
    cx,cy,a,b=cases[k]
    ax.plot([AX+0.3,cx-a],[AY-0.1,cy],color='black',lw=0.8,zorder=2)

# generalização Admin -> Usuário (triângulo vazio no Usuário)
ax.plot([AX,AX],[AY+0.62,UY-1.05],color='black',lw=0.9,zorder=2)
ax.add_patch(Polygon([[AX,UY-0.97],[AX-0.14,UY-1.27],[AX+0.14,UY-1.27]],fc='white',ec='black',lw=0.9,zorder=3))

# include: tracejado com seta aberta para login
lx,ly,_,_=cases["login"]
for k,_ in ylog:
    cx,cy,a,b=cases[k]
    sx,sy=cx+a,cy; ex,ey=boundary("login",sx,sy)
    ax.annotate("",xy=(ex,ey),xytext=(sx,sy),arrowprops=dict(arrowstyle="->",ls=(0,(4,3)),lw=0.9,color='black',shrinkA=0,shrinkB=0),zorder=2)
    mx,my=(sx+ex)/2,(sy+ey)/2
    ax.text(mx,my,"«include»",fontsize=6.8,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=0.8),zorder=5)

fig.savefig('casouso.png',bbox_inches='tight',pad_inches=0.1)
fig.savefig('casouso.svg',bbox_inches='tight',pad_inches=0.1)
print('ok')
