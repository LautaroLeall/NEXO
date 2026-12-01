"""Piezas visuales del manual de marca NEXO (dibujadas con reportlab, vectoriales)."""
import os
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Flowable

HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "fonts")
def _reg(n, f):
    try: pdfmetrics.getFont(n)
    except KeyError: pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f)))
for n, f in [("PJS","PJS-Regular.ttf"),("PJS-B","PJS-Bold.ttf"),("PJS-XB","PJS-ExtraBold.ttf"),("Inter","Inter-Regular.ttf"),
             ("Inter-SB","Inter-SemiBold.ttf"),("Inter-B","Inter-Bold.ttf"),("Inter-I","Inter-Italic.ttf"),
             ("Mono","DejaVuSansMono.ttf"),("DJ","DejaVuSans.ttf"),("DJ-B","DejaVuSans-Bold.ttf")]: _reg(n, f)

H = colors.HexColor
INK=H("#0B1B3A"); BLUE=H("#2547E8"); BLUED=H("#1B35B8"); MINT=H("#12C28D"); MIST=H("#F5F7FB"); LINE=H("#E3E8F2")
SLATE=H("#5B6785"); WHITE=colors.white; BLUEL=H("#E8ECFF"); MINTBG=H("#E3F7F0"); MINTFG=H("#087A58")
WARNBG=H("#FFF4DB"); WARNFG=H("#8A5300"); DANBG=H("#FDECEC"); DANFG=H("#B3262E"); NAVY2=H("#1D3566"); SOFT=H("#B8C4E0")

# ---------- primitivas ----------
def rr(c,x,y,w,h,r=8,fill=None,stroke=None,lw=0.8):
    c.saveState()
    if fill is not None: c.setFillColor(fill)
    if stroke is not None: c.setStrokeColor(stroke); c.setLineWidth(lw)
    c.roundRect(x,y,w,h,r,stroke=1 if stroke is not None else 0,fill=1 if fill is not None else 0); c.restoreState()
def tx(c,s,x,y,font="Inter",size=8,color=INK,align="l"):
    c.saveState(); c.setFont(font,size); c.setFillColor(color)
    {"l":c.drawString,"c":c.drawCentredString,"r":c.drawRightString}[align](x,y,s); c.restoreState()
def sw(s,font,size): return pdfmetrics.stringWidth(s,font,size)
def wrap(s,font,size,maxw):
    out=[];cur=""
    for w in s.split():
        t=(cur+" "+w).strip()
        if sw(t,font,size)>maxw and cur: out.append(cur);cur=w
        else: cur=t
    if cur: out.append(cur)
    return out
def para(c,s,x,y,maxw,font="Inter",size=8,color=INK,lead=None):
    lead=lead or size*1.35
    for ln in wrap(s,font,size,maxw): tx(c,ln,x,y,font,size,color); y-=lead
    return y

def ic(c,kind,x,y,s,color=INK,lw=1.6):
    k=s/24.0
    P=lambda u,v:(x+u*k,y+(24-v)*k)
    c.saveState(); c.setStrokeColor(color); c.setFillColor(color); c.setLineWidth(lw*k*1.0+0.2); c.setLineCap(1); c.setLineJoin(1)
    def poly(pts,close=False):
        p=c.beginPath(); p.moveTo(*P(*pts[0]))
        for q in pts[1:]: p.lineTo(*P(*q))
        if close: p.close()
        c.drawPath(p,stroke=1,fill=0)
    def circ(u,v,r): c.circle(*P(u,v),r*k,stroke=1,fill=0)
    if kind=="check": poly([(5,12.5),(10,17),(19,7)])
    elif kind=="x": poly([(6,6),(18,18)]); poly([(18,6),(6,18)])
    elif kind=="clock": circ(12,12,9); poly([(12,7),(12,12),(16,14)])
    elif kind=="alert": poly([(12,3),(22,20),(2,20)],True); poly([(12,9),(12,14)]); c.circle(*P(12,17),0.9*k,stroke=0,fill=1)
    elif kind=="pencil": poly([(4,20),(8,19),(19,8),(16,5),(5,16)],True)
    elif kind=="cal": rr(c,*P(4,21),16*k,16*k,3*k,None,color,c._lineWidth); poly([(4,10),(20,10)]); poly([(8,3),(8,7)]); poly([(16,3),(16,7)])
    elif kind=="calcheck": ic(c,"cal",x,y,s,color,lw); poly([(8.5,15.5),(11,18),(15.5,13)])
    elif kind=="calx": ic(c,"cal",x,y,s,color,lw); poly([(9,13),(15,19)]); poly([(15,13),(9,19)])
    elif kind=="calclock": ic(c,"cal",x,y,s,color,lw); circ(12,15.5,3)
    elif kind=="timer": circ(12,13,8); poly([(12,9),(12,13)]); poly([(9,3),(15,3)])
    elif kind=="octagon": poly([(8,3),(16,3),(21,8),(21,16),(16,21),(8,21),(3,16),(3,8)],True); poly([(12,8),(12,13)]); c.circle(*P(12,16),0.9*k,stroke=0,fill=1)
    elif kind=="plus": poly([(12,5),(12,19)]); poly([(5,12),(19,12)])
    elif kind=="user": circ(12,8,4); p=c.beginPath(); p.moveTo(*P(4,21)); p.curveTo(*P(4,14),*P(20,14),*P(20,21)); c.drawPath(p,stroke=1,fill=0)
    elif kind=="home": poly([(3,11),(12,3),(21,11)]); poly([(5,10),(5,21),(19,21),(19,10)])
    elif kind=="bell": poly([(6,17),(6,11),(8,6),(16,6),(18,11),(18,17),(20,18),(4,18),(6,17)]); poly([(10,21),(14,21)])
    elif kind=="list": poly([(8,6),(20,6)]); poly([(8,12),(20,12)]); poly([(8,18),(20,18)]); c.circle(*P(4,6),1*k,stroke=0,fill=1); c.circle(*P(4,12),1*k,stroke=0,fill=1); c.circle(*P(4,18),1*k,stroke=0,fill=1)
    elif kind=="chart": poly([(4,20),(4,4)]); poly([(4,20),(20,20)]); poly([(8,16),(8,11)]); poly([(12,16),(12,7)]); poly([(16,16),(16,13)])
    elif kind=="swap": poly([(4,8),(18,8)]); poly([(15,5),(18,8),(15,11)]); poly([(20,16),(6,16)]); poly([(9,13),(6,16),(9,19)])
    elif kind=="users": circ(9,8,3.5); circ(17,9,2.8); p=c.beginPath(); p.moveTo(*P(2,20)); p.curveTo(*P(2,13),*P(16,13),*P(16,20)); c.drawPath(p,stroke=1,fill=0)
    elif kind=="settings": circ(12,12,3); circ(12,12,8)
    elif kind=="shield": poly([(12,3),(20,6),(20,12),(12,21),(4,12),(4,6)],True)
    c.restoreState()

STATE_ICON={"Borrador":("pencil",BLUEL,BLUE),"Publicado":("calcheck",MINTBG,MINTFG),"Modificado":("calclock",WARNBG,WARNFG),
 "Cancelado":("calx",DANBG,DANFG),"En curso":("timer",BLUEL,BLUE),"Falta salida":("alert",WARNBG,WARNFG),
 "Pendiente":("clock",WARNBG,WARNFG),"Aprobada":("check",MINTBG,MINTFG),"Rechazada":("x",DANBG,DANFG),"Superposición":("octagon",DANBG,DANFG)}
def badge(c,label,x,y,size=7.5,h=None):
    kind,bg,fg=STATE_ICON[label]; h=h or size*2.3; w=sw(label,"Inter-SB",size)+size*3.3
    rr(c,x,y,w,h,h/2,bg); ic(c,kind,x+size*0.7,y+(h-size*1.2)/2,size*1.2,fg,1.8); tx(c,label,x+size*2.35,y+h/2-size*0.34,"Inter-SB",size,fg); return w

def logo_icon(c,x,y,size,bg=INK,fg=WHITE,dot=MINT,plate=True):
    s=size/64.0; c.saveState()
    if plate: c.setFillColor(bg); c.roundRect(x,y,size,size,16*s,stroke=0,fill=1)
    p=c.beginPath(); P=lambda a,b:(x+a*s,y+(64-b)*s)
    p.moveTo(*P(19,46)); p.lineTo(*P(19,18)); p.lineTo(*P(45,46)); p.lineTo(*P(45,18))
    c.setStrokeColor(fg); c.setLineWidth(6*s); c.setLineCap(1); c.setLineJoin(1); c.drawPath(p,stroke=1,fill=0)
    c.setFillColor(dot); c.circle(*P(45,18),5.5*s,stroke=0,fill=1); c.restoreState()
def logo_h(c,x,y,h,bg=INK,fg=WHITE,dot=MINT,word=INK,plate=True):
    logo_icon(c,x,y,h,bg,fg,dot,plate); tx(c,"NEXO",x+h*1.28,y+h*0.22,"PJS-XB",h*0.60,word)
def logo_w(h): return h*1.28+sw("NEXO","PJS-XB",h*0.60)

# ---------- registro ----------
VIS={}
def vis(name,w,h):
    def d(fn): VIS[name]=(w,h,fn); return fn
    return d

class VisFlowable(Flowable):
    def __init__(self,name,avail,caption=""):
        super().__init__(); self.name=name; nw,nh,self.fn=VIS[name]; self.nw,self.nh=nw,nh
        self.k=min(1.0,avail/nw); self.width=nw*self.k
        self.cap=wrap(caption,"Inter",7.4,max(avail,100)) if caption else []
        self.capH=(len(self.cap)*10+8) if self.cap else 6
        self.height=nh*self.k+self.capH+10
    def draw(self):
        c=self.canv; c.saveState(); c.translate(0,self.capH+4); c.scale(self.k,self.k); self.fn(c,self.nw,self.nh); c.restoreState()
        y=self.capH-6
        for ln in self.cap: tx(c,ln,0,y,"Inter",7.4,SLATE); y-=10

def caption(c,s,x,y): tx(c,s,x,y,"Inter",7,SLATE)
def label(c,s,x,y,color=SLATE): tx(c,s,x,y,"Inter-B",6.8,color)
def check(c,x,y,ok=True,r=7):
    c.saveState(); c.setFillColor(MINTFG if ok else DANFG); c.circle(x,y,r,stroke=0,fill=1); c.restoreState()
    ic(c,"check" if ok else "x",x-r*0.62,y-r*0.62,r*1.24,WHITE,2.2)

# ============ LOGO ============
@vis("01-anatomia",482,210)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    logo_icon(c,40,52,120); 
    # anotaciones
    c.saveState(); c.setStrokeColor(BLUE); c.setLineWidth(0.8)
    for (px,py,tx_,ty,t1,t2) in [(160,160,200,180,"Placa redondeada","Radio = 25 % del lado. Color Tinta."),
                                 (96,100,200,130,"La N de un solo trazo","Es el 'nexo': un recorrido continuo que une los puntos."),
                                 (118,142,200,80,"Punto Menta","El turno confirmado, el equipo conectado.")]:
        c.line(px,py,tx_-4,ty-3); c.circle(px,py,2.2,stroke=0,fill=1)
        tx(c,t1,tx_,ty,"Inter-B",8.5,INK); tx(c,t2,tx_,ty-11,"Inter",7.5,SLATE)
    c.restoreState()
    rr(c,40,14,w-80,0.8,0,LINE); logo_h(c,40,12,0,)
    caption(c,"Ícono sobre fondo claro",40,196); 
    logo_h(c,w-190,126,34); caption(c,"Logo horizontal",w-190,114)
    tx(c,"Palabra: Plus Jakarta Sans ExtraBold, mayúsculas.",w-190,100,"Inter",7.2,SLATE); tx(c,"Convertida a vectores en los archivos SVG.",w-190,90,"Inter",7.2,SLATE)

@vis("02-zona-respeto",482,200)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    hh=60; x0=150; y0=70; u=hh*0.25
    logo_h(c,x0,y0,hh)
    wd=logo_w(hh)
    c.saveState(); c.setStrokeColor(BLUE); c.setDash(3,2); c.setLineWidth(0.8)
    c.rect(x0-u,y0-u,wd+2*u,hh+2*u,stroke=1,fill=0); c.setDash(); c.restoreState()
    # marcas X
    for (ax,ay,bx,by) in [(x0-u,y0+hh/2,x0,y0+hh/2),(x0+wd,y0+hh/2,x0+wd+u,y0+hh/2),(x0+hh/2,y0+hh,x0+hh/2,y0+hh+u),(x0+hh/2,y0-u,x0+hh/2,y0)]:
        rr(c,min(ax,bx),min(ay,by),max(abs(bx-ax),5),max(abs(by-ay),5),0,colors.Color(37/255,71/255,232/255,0.18))
        tx(c,"x",(ax+bx)/2,(ay+by)/2-2.5,"Inter-B",8,BLUE,"c")
    tx(c,"x = ¼ de la altura del ícono",x0+wd/2,y0-u-14,"Inter-B",8,BLUE,"c")
    tx(c,"Nada (texto, bordes, imágenes) entra en la zona punteada.",w/2,24,"Inter",8,SLATE,"c")
    tx(c,"ZONA DE RESPETO",14,h-18,"Inter-B",7.5,SLATE)

@vis("03-versiones",482,262)
def _(c,w,h):
    cw=(w-3*10)/4; ch=104
    items=[("Principal","Fondo claro",WHITE,dict(),LINE),("Oscura","Fondo Tinta",INK,dict(bg=WHITE,fg=INK,word=WHITE),None),
           ("Sobre Azul Nexo","Fondo Azul",BLUE,dict(bg=WHITE,fg=INK,word=WHITE),None),("Monocromo Tinta","1 tinta / fax / sello",WHITE,dict(bg=INK,fg=WHITE,dot=WHITE),LINE)]
    items2=[("Monocromo blanco","Sobre foto oscura o color",INK,dict(bg=WHITE,fg=INK,dot=INK,word=WHITE),None),("Solo ícono","Avatar, favicon, app",MIST,None,LINE),
            ("Ícono sobre Azul","Placa blanca",BLUE,"iconwhite",None),("Ícono sobre Tinta","Placa blanca",INK,"iconwhite",None)]
    for row,(its,y) in enumerate([(items,h-ch),(items2,h-2*ch-18)]):
        for i,(t,sub,bgc,kw,st) in enumerate(its):
            x=i*(cw+10); rr(c,x,y,cw,ch-18,10,bgc,st)
            dark=bgc in (INK,BLUE)
            if kw is None: logo_icon(c,x+cw/2-22,y+(ch-18)/2-22,44)
            elif kw=="iconwhite": logo_icon(c,x+cw/2-22,y+(ch-18)/2-22,44,bg=WHITE,fg=INK)
            else: 
                hh=24; ww=logo_w(hh); logo_h(c,x+(cw-ww)/2,y+(ch-18)/2-hh/2,hh,**kw)
            tx(c,t,x,y-11,"Inter-B",7.6,INK); tx(c,sub,x,y-20,"Inter",6.8,SLATE)

@vis("04-tamanos-minimos",482,170)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    tx(c,"TAMAÑOS MÍNIMOS",14,h-18,"Inter-B",7.5,SLATE)
    x=24
    for s in (96,64,48,32,24,16):
        logo_icon(c,x,60+ (96-s)/2*0.0,s); tx(c,f"{s} px",x+s/2,44,"Inter-B",7.5,INK,"c"); x+=s+22
    tx(c,"Ícono: no usar por debajo de 24 px en pantalla (16 px solo como favicon).",24,24,"Inter",7.8,SLATE)
    xh=300
    for hh in (30,22,15):
        logo_h(c,xh,h-60-(30-hh)*0.0 - (30-hh)*1.0 - ({30:0,22:36,15:62}[hh]) ,hh); 
    tx(c,"Logo horizontal: mínimo 96 px de ancho (≈ 25 mm en impreso).",xh,24,"Inter",7.8,SLATE)
    tx(c,"120 px   /   96 px   /   mínimo",xh,h-18,"Inter-B",7.2,SLATE)

@vis("05-usos-incorrectos",482,296)
def _(c,w,h):
    cw=(w-3*10)/4; ch=118
    cases=["Estirar o deformar","Rotar o inclinar","Cambiar los colores","Agregar sombra o brillo","Sobre fondo de bajo contraste","Sobre foto con mucho ruido","Cambiar la tipografía","Reordenar o recortar elementos"]
    for i,t in enumerate(cases):
        r,cn=divmod(i,4); x=cn*(cw+10); y=h-(r+1)*ch-r*4+ (0)
        rr(c,x,y+22,cw,ch-26,10,WHITE,LINE)
        cx=x+cw/2; cy=y+22+(ch-26)/2
        c.saveState()
        if i==0: c.translate(cx,cy); c.scale(1.7,0.7); logo_h(c,-logo_w(22)/2,-11,22); 
        elif i==1: c.translate(cx,cy); c.rotate(14); logo_h(c,-logo_w(22)/2,-11,22)
        elif i==2: logo_h(c,cx-logo_w(22)/2,cy-11,22,bg=H("#E5484D"),fg=H("#FFD60A"),dot=H("#7C3AED"),word=H("#16A34A"))
        elif i==3:
            c.setFillColor(colors.Color(0,0,0,0.22)); c.roundRect(cx-logo_w(22)/2+3,cy-11-3,22,22,5.5,stroke=0,fill=1)
            logo_h(c,cx-logo_w(22)/2,cy-11,22)
        elif i==4:
            rr(c,x+8,y+30,cw-16,ch-42,8,H("#1B35B8")); logo_h(c,cx-logo_w(22)/2,cy-11,22,bg=BLUED,fg=H("#24409F"),dot=H("#2A47B5"),word=H("#2F4DC0"))
        elif i==5:
            for k in range(26):
                c.setFillColor(H(["#C7A98A","#5A7D6B","#E2B6A0","#7D8DB5","#B8584E"][k%5])); c.rect(x+8+(k%7)*((cw-16)/7),y+30+(k//7)*((ch-42)/4),(cw-16)/7,(ch-42)/4,stroke=0,fill=1)
            logo_h(c,cx-logo_w(22)/2,cy-11,22)
        elif i==6:
            logo_icon(c,cx-34,cy-11,22); tx(c,"NEXO",cx-34+22*1.28,cy-5,"DJ-B",13,INK)
        elif i==7:
            logo_icon(c,cx-logo_w(22)/2,cy+2,22); tx(c,"NEXO",cx-logo_w(22)/2+2,cy-16,"PJS-XB",13,INK)
        c.restoreState()
        check(c,x+14,y+ch-16,False,6.5); tx(c,t,x,y+9,"Inter-B",7.4,INK)

# ============ COLOR ============
@vis("06-paleta",482,196)
def _(c,w,h):
    groups=[[("Tinta","#0B1B3A",WHITE,"Texto, títulos, fondos oscuros"),("Azul Nexo","#2547E8",WHITE,"Acción primaria, links"),("Azul Profundo","#1B35B8",WHITE,"Hover / presionado"),("Menta","#12C28D",INK,"Acento y confirmación")],
            [("Blanco","#FFFFFF",INK,"Superficies"),("Niebla","#F5F7FB",INK,"Fondo de la app"),("Borde","#E3E8F2",INK,"Líneas, divisores"),("Pizarra","#5B6785",WHITE,"Texto secundario")],
            [("Éxito","#E3F7F0",MINTFG,"Fondo · texto #087A58"),("Atención","#FFF4DB",WARNFG,"Fondo · texto #8A5300"),("Error","#FDECEC",DANFG,"Fondo · texto #B3262E"),("Información","#E8ECFF",BLUE,"Fondo · texto #2547E8")]]
    gap=8; sw_=(w-3*gap)/4
    for r,g in enumerate(groups):
        y=h-(r+1)*64
        for i,(n,hx,fg,use) in enumerate(g):
            x=i*(sw_+gap); rr(c,x,y,sw_,58,8,H(hx),LINE)
            tx(c,n,x+8,y+40,"Inter-B",8.5,fg); tx(c,hx,x+8,y+28,"Mono",7.2,fg); tx(c,use,x+8,y+9,"Inter",6.4,fg)

@vis("07-proporcion",482,86)
def _(c,w,h):
    tx(c,"PROPORCIÓN DE USO EN UNA PANTALLA O PIEZA",0,h-10,"Inter-B",7.5,SLATE)
    parts=[("Neutros 60 %",.60,WHITE,INK),("Tinta 25 %",.25,INK,WHITE),("Azul Nexo 12 %",.12,BLUE,WHITE),("3 %",.03,MINT,INK)]
    x=0; ww=w
    for t,p,bg,fg in parts:
        rr(c,x,22,ww*p-(2 if p>0.05 else 0),38,6,bg,LINE); 
        if p>0.05: tx(c,t,x+8,36,"Inter-B",8,fg)
        x+=ww*p
    tx(c,"Menta + estados",w-4,10,"Inter",7,SLATE,"r")

@vis("08-contraste",482,240)
def _(c,w,h):
    bgs=[("Blanco","#FFFFFF"),("Niebla","#F5F7FB"),("Tinta","#0B1B3A"),("Azul Nexo","#2547E8"),("Menta","#12C28D")]
    fgs=[("Tinta","#0B1B3A"),("Pizarra","#5B6785"),("Azul Nexo","#2547E8"),("Menta","#12C28D"),("Blanco","#FFFFFF"),("Verde texto","#087A58")]
    def lum(hx):
        r,g,b=[int(hx[i:i+2],16)/255 for i in (1,3,5)]
        f=lambda v:v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4
        return .2126*f(r)+.7152*f(g)+.0722*f(b)
    def cr(a,b):
        la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+.05)/(lb+.05)
    x0=82; cw=(w-x0)/len(bgs); rh=29
    for j,(bn,bh) in enumerate(bgs): tx(c,bn,x0+j*cw+cw/2,h-12,"Inter-B",7.6,INK,"c")
    for i,(fn,fh) in enumerate(fgs):
        y=h-30-(i+1)*rh; tx(c,fn,0,y+rh/2-3,"Inter-B",7.6,INK)
        for j,(bn,bh) in enumerate(bgs):
            r=cr(fh,bh); ok=r>=4.5; big=r>=3
            rr(c,x0+j*cw+2,y+2,cw-4,rh-4,6,H(bh),LINE)
            if fh.lower()==bh.lower(): tx(c,"—",x0+j*cw+cw/2,y+rh/2-3,"Inter",8,SLATE,"c"); continue
            tx(c,f"Aa  {r:.1f}",x0+j*cw+cw/2-14,y+rh/2-3,"Inter-B",8.2,H(fh),"c")
            col=MINTFG if ok else (WARNFG if big else DANFG); rr(c,x0+j*cw+cw-30,y+rh-14,26,10,5,WHITE,LINE,0.4)
            tx(c,"AA" if ok else ("Grande" if big else "No"),x0+j*cw+cw-17,y+rh-11.5,"Inter-B",5.6,col,"c")
    tx(c,"AA = texto normal (≥ 4.5:1) · Grande = solo texto ≥ 24 px o 19 px en negrita (≥ 3:1) · No = no usar para texto",0,2,"Inter",6.6,SLATE)

@vis("09-combinaciones",482,200)
def _(c,w,h):
    cw=(w-30)/4; ch=76
    good=[("Tinta sobre Blanco",WHITE,INK),("Blanco sobre Azul Nexo",BLUE,WHITE),("Blanco sobre Tinta",INK,WHITE),("Tinta sobre Menta",MINT,INK)]
    bad=[("Menta sobre Blanco",WHITE,MINT),("Pizarra sobre Azul",BLUE,SLATE),("Azul sobre Tinta",INK,BLUE),("Blanco sobre Menta",MINT,WHITE)]
    for row,(lst,ok) in enumerate([(good,True),(bad,False)]):
        y=h-(row+1)*ch-row*14-0
        for i,(t,bg,fg) in enumerate(lst):
            x=i*(cw+10); rr(c,x,y,cw,ch-22,8,bg,LINE); tx(c,"Horarios del equipo",x+10,y+(ch-22)/2-2,"Inter-B",9,fg); tx(c,"Turno 09:00 a 17:00",x+10,y+(ch-22)/2-14,"Inter",7.5,fg)
            check(c,x+cw-14,y+ch-22-12,ok,6); tx(c,t,x,y-10,"Inter-B",7.3,INK)

# ============ TIPOGRAFÍA ============
@vis("10-tipografia",482,150)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    tx(c,"Aa",20,h-62,"PJS-XB",52,INK); tx(c,"Plus Jakarta Sans",98,h-34,"PJS-XB",17,INK); tx(c,"ExtraBold 800 · Bold 700 · títulos y marca",98,h-48,"Inter",8,SLATE)
    tx(c,"ABCDEFGHIJKLMNÑOPQRSTUVWXYZ",98,h-68,"PJS-B",9.5,INK); tx(c,"abcdefghijklmnñopqrstuvwxyz 0123456789",98,h-82,"PJS",9.5,INK)
    c.setStrokeColor(LINE); c.line(14,h-96,w-14,h-96)
    tx(c,"Aa",20,h-134,"Inter",44,INK); tx(c,"Inter",98,h-112,"Inter-B",15,INK); tx(c,"Regular 400 · SemiBold 600 · Bold 700 · texto e interfaz",98,h-125,"Inter",8,SLATE)
    tx(c,"Horarios, asistencia y solicitudes · 09:02 · 14:30 · 22:00 · ¿Quién cubre el turno?",98,h-140+4,"Inter",8.6,INK)

@vis("11-escala-tipografica",482,258)
def _(c,w,h):
    rows=[("Display","40 / 48 · 800","PJS-XB",24,"Todo tu equipo"),("H1","28 / 36 · 700","PJS-B",19,"Horarios de la semana"),("H2","22 / 30 · 700","PJS-B",15,"Turnos de hoy"),
          ("H3","18 / 26 · 600","Inter-SB",12.5,"Solicitudes pendientes"),("Cuerpo","16 / 24 · 400","Inter",10.5,"Tu próximo turno empieza a las 09:00 en Sucursal Centro."),
          ("Cuerpo chico","14 / 20 · 400","Inter",9.2,"Publicado por Ana Pérez el 12/03 a las 10:15."),("Etiqueta","12 / 16 · 600","Inter-SB",7.8,"ESTADO · SECTOR · SUCURSAL"),("Números","tabular-nums","Mono",9.2,"08:30  09:02  12:45  17:00  = 08:15 h")]
    y=h-6
    for n,spec,f,s,sample in rows:
        y-=30; tx(c,n,0,y+4,"Inter-B",7.8,INK); tx(c,spec,0,y-6,"Inter",6.8,SLATE); tx(c,sample,110,y+2,f,s,INK)
        c.setStrokeColor(LINE); c.line(0,y-14,w,y-14)

@vis("12-espaciado-radios",482,176)
def _(c,w,h):
    tx(c,"ESCALA DE ESPACIADO (múltiplos de 4 px)",0,h-10,"Inter-B",7.5,SLATE)
    x=0
    for v in (4,8,12,16,24,32,48):
        rr(c,x,h-26-v*0.9-0,v*0.9+0.0,v*0.9,2,BLUE); tx(c,f"{v}",x+v*0.45,h-40-v*0.9,"Inter-B",7,INK,"c"); x+=v*0.9+22
    tx(c,"RADIOS",0,h-92,"Inter-B",7.5,SLATE)
    for i,(r,n) in enumerate([(8,"8 · chips, tags"),(12,"12 · botones, inputs"),(16,"16 · tarjetas"),(999,"Pastilla · estados")]):
        rr(c,i*112,h-132,100,34,min(r,17),WHITE,LINE); tx(c,n,i*112+50,h-146,"Inter",7,INK,"c")
    tx(c,"SOMBRA DE TARJETA",250+0,h-92+0,"Inter-B",0.1,WHITE)
    rr(c,0+2,h-172,100,26,12,WHITE,None); c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(2,h-175,100,26,12,stroke=0,fill=1); c.restoreState(); rr(c,0,h-172,100,26,12,WHITE,LINE)
    tx(c,"Tarjeta con sombra suave: 0 1 2 / 0 4 12 · tinta al 6 %",110,h-162,"Inter",7.2,SLATE)

# ============ COMPONENTES ============
def button(c,x,y,w,hh,t,kind="primary",focus=False,size=8.6):
    bg,fg,st={"primary":(BLUE,WHITE,None),"hover":(BLUED,WHITE,None),"secondary":(WHITE,INK,LINE),"danger":(DANBG,DANFG,None),"disabled":(LINE,SLATE,None),"ink":(INK,WHITE,None)}[kind]
    if focus: rr(c,x-3,y-3,w+6,hh+6,hh*0.3+3,None,BLUE,1.6)
    rr(c,x,y,w,hh,hh*0.27,bg,st); tx(c,t,x+w/2,y+hh/2-size*0.33,"Inter-SB",size,fg,"c")

@vis("13-botones",482,206)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"VARIANTES",16,h-20,"Inter-B",7.5,SLATE)
    items=[("Primario","primary","Publicar semana"),("Hover / presionado","hover","Publicar semana"),("Secundario","secondary","Cancelar"),("Destructivo","danger","Cancelar turno"),("Deshabilitado","disabled","Publicar semana")]
    for i,(n,k,t) in enumerate(items):
        x=16+i*93; button(c,x,h-58,86,32,t,k,size=7.2); tx(c,n,x,h-72,"Inter",6.8,SLATE)
    tx(c,"FOCO Y TAMAÑOS",16,h-100,"Inter-B",7.5,SLATE)
    button(c,19,h-140,110,32,"Con foco visible","primary",True); tx(c,"Anillo 2 px Azul Nexo",16,h-154,"Inter",6.8,SLATE)
    button(c,160,h-140,90,40,"Móvil · 44 px","primary"); tx(c,"Alto 44 en móvil",160,h-154,"Inter",6.8,SLATE)
    button(c,275,h-136,90,32,"Escritorio · 40","primary"); tx(c,"Alto 40 en escritorio",275,h-154,"Inter",6.8,SLATE)
    button(c,390,h-146,80,60,"Marcar entrada","primary",size=8.4); tx(c,"Botón de marcación (64)",378,h-160,"Inter",6.8,SLATE)
    tx(c,"Regla: una sola acción primaria por pantalla. Texto con verbo: «Publicar», «Aprobar», «Marcar salida».",16,14,"Inter-B",7.4,INK)

@vis("14-estados-badges",482,168)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"TURNOS",16,h-20,"Inter-B",7.5,SLATE); x=16
    for s in ("Borrador","Publicado","Modificado","Cancelado"): x+=badge(c,s,x,h-44)+8
    tx(c,"ASISTENCIA",16,h-72,"Inter-B",7.5,SLATE); x=16
    for s in ("En curso","Falta salida","Pendiente","Aprobada"): x+=badge(c,s,x,h-96)+8
    tx(c,"SOLICITUDES Y CONFLICTOS",16,h-122,"Inter-B",7.5,SLATE); x=16
    for s in ("Pendiente","Aprobada","Rechazada","Superposición"): x+=badge(c,s,x,h-146)+8
    tx(c,"Siempre: ícono + palabra + color. Nunca solo color.",w-16,16,"Inter-B",7.2,INK,"r")

@vis("15-formularios",482,196)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    cw=(w-5*14)/4
    for i,(lab,val,st,hint) in enumerate([("Nombre","Ana",None,"Estado normal"),("Hora de entrada","09:00","focus","Con foco"),("Hora de salida","08:00","error","Con error"),("Código interno","—","disabled","Deshabilitado")]):
        x=14+i*(cw+14); y=h-90
        tx(c,lab,x,y+46,"Inter-SB",7.6,INK)
        stroke={None:LINE,"focus":BLUE,"error":DANFG,"disabled":LINE}[st]; fill=MIST if st=="disabled" else WHITE
        if st=="focus": rr(c,x-2.5,y-2.5,cw+5,36,12,None,BLUEL,3)
        rr(c,x,y,cw,31,9,fill,stroke,1.4 if st in("focus","error") else 0.8); tx(c,val,x+10,y+11,"Inter",8.6,SLATE if st=="disabled" else INK)
        if st=="error": ic(c,"alert",x,y-14,9,DANFG,2); tx(c,"La salida debe ser posterior",x+12,y-11,"Inter",6.5,DANFG)
        tx(c,hint,x,y-(28 if st=="error" else 12),"Inter",6.6,SLATE)
    tx(c,"REGLAS",14,h-120,"Inter-B",7.5,SLATE)
    for i,t in enumerate(["Etiqueta siempre visible arriba (nunca solo placeholder).","Texto de entrada de 16 px como mínimo en móvil.","El error explica cómo arreglarlo, con ícono y texto.","Alto de 44 px y borde de 12 px de radio."]):
        tx(c,"•  "+t,14,h-136-i*13,"Inter",7.8,INK)

@vis("16-avisos",482,218)
def _(c,w,h):
    items=[("info","pencil",BLUEL,BLUE,"Esta semana está en borrador","Todavía nadie la ve. Publicala cuando esté lista."),
           ("ok","check",MINTBG,MINTFG,"Semana publicada","Avisamos a 12 personas por la app y por email."),
           ("warn","alert",WARNBG,WARNFG,"Hay 3 jornadas sin salida","Resolvelas antes de cerrar el período."),
           ("err","octagon",DANBG,DANFG,"Superposición de turnos","Ana ya tiene un turno de 09:00 a 13:00 ese día.")]
    for i,(k,icn,bg,fg,t,d) in enumerate(items):
        y=h-(i+1)*48
        rr(c,0,y,w,42,10,bg); ic(c,icn,14,y+13,16,fg,1.9); tx(c,t,40,y+24,"Inter-B",8.8,fg); tx(c,d,40,y+10,"Inter",7.8,INK)
    tx(c,"Mensaje = qué pasó + qué hacer. Sin culpa y sin jerga técnica.",0,6,"Inter-B",7.2,SLATE)

@vis("17-tarjetas",482,186)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    # tarjeta turno
    x=16; y=24; cw=214; ch=138
    c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(x,y-2,cw,ch,14,stroke=0,fill=1); c.restoreState(); rr(c,x,y,cw,ch,14,WHITE,LINE)
    tx(c,"TU PRÓXIMO TURNO",x+14,y+ch-20,"Inter-B",6.8,SLATE); tx(c,"Hoy · 09:00 a 17:00",x+14,y+ch-42,"PJS-B",14,INK)
    tx(c,"Sucursal Centro · Salón",x+14,y+ch-57,"Inter",8,SLATE); badge(c,"Publicado",x+14,y+ch-86)
    button(c,x+14,y+14,cw-28,34,"Marcar entrada","primary",size=9)
    # tarjeta persona
    x2=250; cw2=216
    c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(x2,y-2,cw2,ch,14,stroke=0,fill=1); c.restoreState(); rr(c,x2,y,cw2,ch,14,WHITE,LINE)
    c.setFillColor(BLUEL); c.circle(x2+32,y+ch-34,18,stroke=0,fill=1); tx(c,"AP",x2+32,y+ch-38,"PJS-B",10.5,BLUE,"c")
    tx(c,"Ana Pérez",x2+58,y+ch-30,"Inter-B",10,INK); tx(c,"Mozo · Salón",x2+58,y+ch-43,"Inter",7.8,SLATE)
    tx(c,"Hoy",x2+14,y+ch-70,"Inter-B",7,SLATE); tx(c,"09:02 → en curso",x2+14,y+ch-84,"Mono",8.6,INK); badge(c,"En curso",x2+cw2-90,y+ch-90)
    tx(c,"Semana",x2+14,y+ch-106,"Inter-B",7,SLATE); tx(c,"31:45 h registradas · 2 pendientes",x2+14,y+ch-119,"Inter",8,INK)

@vis("18-vacios",482,150)
def _(c,w,h):
    cw=(w-20)/3
    items=[("users","Todavía no cargaste a nadie","Sumá a tu primera persona para armar la semana.","Sumar persona"),
           ("cal","No hay turnos esta semana","Armá la semana o copiá la anterior.","Crear turno"),
           ("bell","Estás al día","No tenés notificaciones nuevas.",None)]
    for i,(icn,t,d,b) in enumerate(items):
        x=i*(cw+10); rr(c,x,0,cw,h,12,WHITE,LINE)
        c.setFillColor(BLUEL); c.circle(x+cw/2,h-34,20,stroke=0,fill=1); ic(c,icn,x+cw/2-11,h-45,22,BLUE,1.8)
        tx(c,t,x+cw/2,h-76,"Inter-B",8.6,INK,"c"); 
        yy=h-90
        for ln in wrap(d,"Inter",7.5,cw-24): tx(c,ln,x+cw/2,yy,"Inter",7.5,SLATE,"c"); yy-=10
        if b: button(c,x+cw/2-46,14,92,28,b,"primary",size=7.6)

# ============ PANTALLAS ============
def phone(c,x,y,w=150,h=300,title=None):
    rr(c,x-3,y-3,w+6,h+6,22,INK); rr(c,x,y,w,h,19,MIST)
    rr(c,x+w/2-22,y+h-10,44,6,3,INK); tx(c,"09:41",x+14,y+h-20,"Inter-B",6.4,INK)
    c.saveState(); c.setFillColor(INK); c.rect(x+w-30,y+h-21,14,6,stroke=0,fill=1); c.restoreState()
def navbar(c,x,y,w,items,active):
    rr(c,x,y,w,34,0,WHITE); c.setStrokeColor(LINE); c.line(x,y+34,x+w,y+34)
    n=len(items)
    for i,(icn,lab) in enumerate(items):
        cx=x+w*(i+.5)/n; col=BLUE if i==active else SLATE
        ic(c,icn,cx-6,y+17,12,col,1.8); tx(c,lab,cx,y+6,"Inter-SB" if i==active else "Inter",5.2,col,"c")

@vis("19-movil-empleado",482,330)
def _(c,w,h):
    items=[("home","Inicio"),("cal","Horarios"),("clock","Marcar"),("list","Pedidos"),("user","Perfil")]
    for k,(px,state) in enumerate([(20,"idle"),(190,"ok"),(350,"open")]):
        phone(c,px,12,126+ (0),306)
        x=px; ww=126
        tx(c,"Hola, Ana" if state!="open" else "Jornada en curso",x+10,282,"PJS-B",10,INK)
        rr(c,x+8,208,ww-16,62,10,WHITE,LINE); tx(c,"TU PRÓXIMO TURNO",x+16,258,"Inter-B",5.4,SLATE); tx(c,"Hoy · 09:00–17:00",x+16,243,"PJS-B",9,INK); tx(c,"Sucursal Centro",x+16,232,"Inter",6.2,SLATE); badge(c,"Publicado",x+16,214,5.8)
        if state=="idle":
            button(c,x+8,160,ww-16,40,"Marcar entrada","primary",size=8.4); tx(c,"Todavía no marcaste hoy",x+ww/2,148,"Inter",6.2,SLATE,"c")
        elif state=="ok":
            rr(c,x+8,160,ww-16,40,10,MINTBG); ic(c,"check",x+14,172,14,MINTFG,2.2); tx(c,"Entrada registrada",x+32,183,"Inter-B",6.8,MINTFG); tx(c,"a las 09:02",x+32,173,"Inter",6.4,MINTFG)
            button(c,x+8,112,ww-16,40,"Marcar salida","ink",size=8.4)
        else:
            tx(c,"En curso desde 09:02",x+ww/2,186,"Inter-B",7.2,INK,"c"); badge(c,"En curso",x+ww/2-30,164,6)
            button(c,x+8,112,ww-16,40,"Marcar salida","ink",size=8.4)
        tx(c,"Esta semana",x+10,98 if state!="idle" else 128,"Inter-B",6,SLATE); 
        yy=(86 if state!="idle" else 116)
        for t,dd in [("Mar","09:00–17:00"),("Mié","Franco")]:
            tx(c,t,x+10,yy,"Inter-B",6.4,INK); tx(c,dd,x+34,yy,"Inter",6.4,SLATE); yy-=11
        navbar(c,x,12,ww,items,2)
    tx(c,"Estado inicial",20,2,"Inter-B",6.8,SLATE); tx(c,"Marcación exitosa (hora del servidor)",190,2,"Inter-B",6.8,SLATE); tx(c,"Jornada abierta",350,2,"Inter-B",6.8,SLATE)

@vis("20-movil-error",482,330)
def _(c,w,h):
    items=[("home","Inicio"),("cal","Horarios"),("clock","Marcar"),("list","Pedidos"),("user","Perfil")]
    phone(c,20,12,126,306); x=20; ww=126
    tx(c,"Marcar entrada",x+10,282,"PJS-B",10,INK)
    rr(c,x+8,194,ww-16,70,10,DANBG); ic(c,"alert",x+14,238,14,DANFG,2); tx(c,"No se registró",x+32,243,"Inter-B",7.2,DANFG)
    for i,l in enumerate(wrap("No pudimos conectarnos. Revisá tu conexión y tocá Reintentar.","Inter",6.2,ww-34)): tx(c,l,x+16,226-i*9,"Inter",6.2,INK)
    button(c,x+8,146,ww-16,40,"Reintentar","primary",size=8.4); navbar(c,x,12,ww,items,2)
    tx(c,"Falla de red: queda claro que NO se registró",20,2,"Inter-B",6.8,SLATE)
    # panel de reglas
    x=180
    rr(c,x,12,w-x,306,12,WHITE,LINE)
    tx(c,"POR QUÉ ESTA PANTALLA IMPORTA",x+16,h-36,"Inter-B",7.5,SLATE)
    y=h-60
    for t in ["El peor error posible: que la persona crea que marcó y no.","Mensaje en rojo, con ícono y la frase «No se registró».","El botón principal pasa a ser «Reintentar».","El reintento usa el mismo identificador: no duplica la marcación.","Nunca se muestra éxito hasta que el servidor responde.","La hora que se muestra es la hora oficial del servidor."]:
        ys=wrap(t,"Inter",8,w-x-52); tx(c,"•",x+16,y,"Inter-B",8,BLUE)
        for ln in ys: tx(c,ln,x+28,y,"Inter",8,INK); y-=11
        y-=8

@vis("21-movil-admin",482,330)
def _(c,w,h):
    items=[("home","Inicio"),("users","Equipo"),("cal","Horarios"),("clock","Asistencia"),("settings","Más")]
    phone(c,20,12,126,306); x=20; ww=126
    tx(c,"Buen día",x+10,282,"Inter",6.6,SLATE); tx(c,"Resumen de hoy",x+10,270,"PJS-B",9.6,INK)
    for i,(n,l,col) in enumerate([("9","Personas hoy",BLUE),("3","Solicitudes",WARNFG),("2","Sin salida",DANFG),("1","Correcciones",WARNFG)]):
        cx=x+8+(i%2)*((ww-22)/2+6); cy=222-(i//2)*50
        rr(c,cx,cy,(ww-22)/2,44,9,WHITE,LINE); tx(c,n,cx+9,cy+22,"PJS-XB",15,col); tx(c,l,cx+9,cy+9,"Inter",5.8,SLATE)
    tx(c,"Para resolver",x+10,122,"Inter-B",6.4,SLATE)
    for i,(t,s) in enumerate([("Ana · falta salida","Falta salida"),("Luis · corrección","Pendiente")]):
        yy=100-i*34; rr(c,x+8,yy,ww-16,30,8,WHITE,LINE); tx(c,t,x+14,yy+17,"Inter-B",6.2,INK); badge(c,s,x+14,yy+3,5)
    navbar(c,x,12,ww,items,0)
    x=180
    rr(c,x,12,w-x,306,12,WHITE,LINE); tx(c,"INICIO DEL ADMINISTRADOR / ENCARGADO",x+16,h-36,"Inter-B",7.5,SLATE)
    y=h-60
    for t in ["Cada tarjeta lleva directo a la acción: tocar «3 Solicitudes» abre la bandeja.","Pocos datos y todos accionables: nada de gráficos decorativos.","Los números usan Plus Jakarta Sans ExtraBold y el color del estado.","Consultar y aprobar funciona perfecto con una mano.","Armar la grilla de turnos es más cómodo en pantalla grande, pero existe vista por día en el celular."]:
        for j,ln in enumerate(wrap(t,"Inter",8,w-x-52)):
            if j==0: tx(c,"•",x+16,y,"Inter-B",8,BLUE)
            tx(c,ln,x+28,y,"Inter",8,INK); y-=11
        y-=8

@vis("22-calendario",482,262)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"Semana del 9 al 15 de marzo",14,h-22,"PJS-B",10.5,INK); button(c,w-112,h-34,98,24,"Publicar semana","primary",size=7)
    x0=88; cw=(w-x0-12)/7; days=["Lun 9","Mar 10","Mié 11","Jue 12","Vie 13","Sáb 14","Dom 15"]
    for i,d in enumerate(days): tx(c,d,x0+i*cw+cw/2,h-52,"Inter-B",7,INK,"c")
    c.setStrokeColor(LINE); c.line(10,h-58,w-10,h-58)
    people=[("Ana Pérez",{0:("09–17","pub"),1:("09–17","pub"),2:("14–22","mod"),4:("09–17","pub")}),
            ("Luis Gómez",{0:("14–22","pub"),2:("14–22","draft"),3:("14–22","draft"),5:("10–18","pub")}),
            ("Sofía Díaz",{1:("22–06","pub"),3:("11–15 / 19–23","pub"),4:("19–23","cancel"),6:("10–18","pub")}),
            ("Marcos Ríos",{0:("09–17","pub"),1:("09–13","pub"),2:("Franco","off"),5:("10–18","draft")})]
    for r,(n,sh) in enumerate(people):
        y=h-58-(r+1)*38; tx(c,n,14,y+14,"Inter-B",7.4,INK); c.setStrokeColor(LINE); c.line(10,y,w-10,y)
        for d,(t,k) in sh.items():
            x=x0+d*cw+2; ww_=cw-4
            if k=="off": rr(c,x,y+5,ww_,28,6,MIST,LINE); tx(c,t,x+ww_/2,y+16,"Inter-SB",6.4,SLATE,"c"); continue
            bg,fg,st,dash={"pub":(MINTBG,MINTFG,MINTFG,False),"draft":(BLUEL,BLUE,BLUE,True),"mod":(WARNBG,WARNFG,WARNFG,False),"cancel":(DANBG,DANFG,DANFG,False)}[k]
            c.saveState()
            if dash: c.setDash(2.5,2)
            rr(c,x,y+5,ww_,28,6,bg,st,0.9); c.restoreState()
            for j,ln in enumerate(wrap(t,"Inter-B",6.2,ww_-6)[:2]): 
                tx(c,ln,x+4,y+22-j*8,"Inter-B",6.2,fg)
            if k=="cancel": c.setStrokeColor(DANFG); c.line(x+4,y+19,x+ww_-4,y+19)
    y=30; xx=14
    for lab,bg,fg,dash in [("Borrador",BLUEL,BLUE,True),("Publicado",MINTBG,MINTFG,False),("Modificado",WARNBG,WARNFG,False),("Cancelado",DANBG,DANFG,False)]:
        c.saveState()
        if dash: c.setDash(2,1.6)
        rr(c,xx,y,16,10,3,bg,fg,0.9); c.restoreState(); tx(c,lab,xx+21,y+2.5,"Inter",6.8,INK); xx+=sw(lab,"Inter",6.8)+42
    tx(c,"El estado se distingue por texto, borde y color, nunca solo por color.",14,10,"Inter-B",6.8,SLATE)

@vis("23-iconografia",482,176)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE); tx(c,"LUCIDE · trazo 1.75–2 px · esquinas redondeadas · 20 px en interfaz, 24 px en navegación",14,h-20,"Inter-B",7.2,SLATE)
    names=[("home","Inicio"),("users","Equipo"),("cal","Horarios"),("clock","Asistencia"),("list","Solicitudes"),("chart","Reportes"),("bell","Avisos"),("settings","Configuración"),
           ("pencil","Borrador"),("calcheck","Publicado"),("calclock","Modificado"),("calx","Cancelado"),("timer","En curso"),("alert","Atención"),("octagon","Conflicto"),("shield","Seguridad")]
    cw=(w-28)/8
    for i,(k,n) in enumerate(names):
        r,cn=divmod(i,8); x=14+cn*cw; y=h-70-r*58
        rr(c,x+cw/2-18,y-4,36,36,10,MIST); ic(c,k,x+cw/2-10,y+4,20,INK,1.8); tx(c,n,x+cw/2,y-16,"Inter",6.6,INK,"c")
    tx(c,"Nunca solo un ícono para un estado: siempre acompaña a una palabra.",14,12,"Inter-B",7.2,INK)

@vis("24-icono-app",482,196)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    x=16
    for s in (96,64,40,24,16):
        logo_icon(c,x,h-24-96+(96-s)/2+0,s); tx(c,f"{s}",x+s/2,h-134-(0),"Inter-B",6.8,INK,"c"); x+=s+16
    # maskable
    mx=w-190; my=h-130; ms=96
    rr(c,mx,my,ms,ms,0,INK); logo_icon(c,mx+ms*0.2,my+ms*0.2,ms*0.6,plate=False)
    c.saveState(); c.setStrokeColor(MINT); c.setDash(3,2); c.circle(mx+ms/2,my+ms/2,ms*0.4,stroke=1,fill=0); c.restoreState()
    tx(c,"Maskable (PWA)",mx,my-12,"Inter-B",7,INK); tx(c,"Ícono al 60 %, dentro del círculo de seguridad",mx,my-22,"Inter",6.4,SLATE)
    # icono redondo
    rx=w-70; logo_icon(c,rx,h-130,56); tx(c,"Formato iOS/Android",rx-26,h-146,"Inter",6.4,SLATE)
    tx(c,"Tamaños: 16 · 32 · 48 · 180 (iOS) · 192 · 512 (Android/PWA). Todos incluidos en branding/png/.",16,16,"Inter",7.4,INK)

# ============ PIEZAS DE COMUNICACIÓN ============
@vis("25-papeleria",482,236)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    # tarjeta frente / dorso
    for i,(x,front) in enumerate([(16,True),(150,False)]):
        y=h-110; cw=126; ch=72
        c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(x+1,y-2,cw,ch,5,stroke=0,fill=1); c.restoreState()
        if front:
            rr(c,x,y,cw,ch,5,INK); logo_h(c,x+12,y+ch-34,18,bg=WHITE,fg=INK,word=WHITE); tx(c,"Todo tu equipo,",x+12,y+18,"Inter",6,SOFT); tx(c,"en un solo lugar.",x+12,y+10,"Inter",6,SOFT)
            c.setFillColor(MINT); c.rect(x,y,cw,2.5,stroke=0,fill=1)
        else:
            rr(c,x,y,cw,ch,5,WHITE,LINE); tx(c,"Nombre Apellido",x+12,y+ch-18,"PJS-B",8.6,INK); tx(c,"Rol · NEXO",x+12,y+ch-29,"Inter",6.4,SLATE)
            tx(c,"+54 9 000 000 0000",x+12,y+26,"Inter",6.2,INK); tx(c,"nombre@dominio.com",x+12,y+16,"Inter",6.2,INK); tx(c,"nexo.com.ar",x+12,y+6,"Inter-B",6.2,BLUE)
    caption(c,"Tarjeta personal 90 × 50 mm: frente Tinta / dorso blanco (datos de ejemplo)",16,h-124)
    # hoja membretada
    hx=300; hy=14; hw=160; hh=200
    c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(hx+2,hy-2,hw,hh,3,stroke=0,fill=1); c.restoreState()
    rr(c,hx,hy,hw,hh,3,WHITE,LINE); logo_h(c,hx+14,hy+hh-30,14); c.setFillColor(MINT); c.rect(hx,hy+hh-5,hw,5,stroke=0,fill=1)
    for k in range(14): rr(c,hx+14,hy+hh-56-k*9,hw-28-(k%4)*22 if k not in(6,) else 60,3,1.5,LINE)
    tx(c,"NEXO · Todo tu equipo, en un solo lugar",hx+14,hy+10,"Inter",5.4,SLATE)
    caption(c,"Hoja A4 membretada",hx,hy-8+0)
    # sobre / sticker
    y=h-218
    rr(c,16,y,126,70,6,WHITE,LINE); rr(c,16,y+46,126,24,6,INK); logo_icon(c,22,y+50,16,bg=WHITE,fg=INK); tx(c,"NEXO",44,y+55,"PJS-XB",9,WHITE); tx(c,"Nombre del negocio",26,y+30,"Inter-B",6.4,INK); tx(c,"Calle 123 · San Miguel de Tucumán",26,y+20,"Inter",5.8,SLATE); tx(c,"Propuesta de piloto",26,y+8,"Inter",5.8,BLUE)
    tx(c,"Sobre con placa Tinta",16,y-10,"Inter",7,SLATE)
    c.setFillColor(INK); c.circle(190,y+34,30,stroke=0,fill=1); logo_icon(c,190-15,y+34-15,30,bg=WHITE,fg=INK)
    tx(c,"Sticker Ø 60 mm",190,y-10,"Inter",7,SLATE,"c")

@vis("26-firma-mail",482,150)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"Asunto: Propuesta de piloto para tu negocio",16,h-24,"Inter-SB",8.4,INK); c.setStrokeColor(LINE); c.line(16,h-34,w-16,h-34)
    tx(c,"Hola Marcela, gracias por tu tiempo de ayer. Te dejo la propuesta del piloto.",16,h-54,"Inter",8.2,INK); tx(c,"Cualquier duda, escribime por acá o por WhatsApp.",16,h-67,"Inter",8.2,INK)
    c.setFillColor(MINT); c.rect(16,16,3,50,stroke=0,fill=1)
    logo_icon(c,28,34,32); tx(c,"Nombre Apellido",70,h-86,"PJS-B",9.6,INK); tx(c,"Rol · NEXO",70,h-98,"Inter",7.6,SLATE)
    tx(c,"Todo tu equipo, en un solo lugar.",70,h-110,"Inter-SB",7.6,BLUE); tx(c,"WhatsApp +54 9 000 000 0000  ·  nombre@dominio.com",70,h-122,"Inter",7.4,INK)
    tx(c,"Firma de mail: ícono, nombre en Plus Jakarta Sans,",300,h-86,"Inter",7.2,SLATE); tx(c,"tagline en Azul Nexo. Sin imágenes pesadas ni",300,h-96,"Inter",7.2,SLATE); tx(c,"frases legales largas. Ancho máximo 520 px.",300,h-106,"Inter",7.2,SLATE)

def _social_tag(c,x,y): tx(c,"nexo.com.ar",x,y,"Inter-B",8,SOFT)
@vis("27-ig-1",540,540)
def _(c,w,h):
    c.setFillColor(INK); c.rect(0,0,w,h,stroke=0,fill=1); c.setFillColor(MINT); c.rect(0,h-14,w,14,stroke=0,fill=1)
    logo_h(c,48,h-110,40,bg=WHITE,fg=INK,word=WHITE)
    yy=h-190
    for ln in ["¿Todavía mandás","el horario por","WhatsApp?"]: tx(c,ln,48,yy,"PJS-XB",48,WHITE); yy-=56
    c.setFillColor(MINT); c.roundRect(48,yy+8,70,6,3,stroke=0,fill=1)
    tx(c,"Un calendario único que tu equipo",48,yy-30,"Inter",18,SOFT); tx(c,"ve en el celular.",48,yy-54,"Inter",18,SOFT)
    _social_tag(c,48,44); tx(c,"Horarios · Asistencia · Solicitudes",w-48,44,"Inter",11,SOFT,"r")
@vis("28-ig-2",540,540)
def _(c,w,h):
    c.setFillColor(MIST); c.rect(0,0,w,h,stroke=0,fill=1); logo_h(c,48,h-100,36)
    yy=h-170
    for ln in ["Tu horario y","tus horas,","siempre a mano."]: tx(c,ln,48,yy,"PJS-XB",46,INK); yy-=54
    c.setFillColor(MINT); c.roundRect(48,yy+8,70,6,3,stroke=0,fill=1)
    rr(c,48,70,w-96,112,16,WHITE,LINE); tx(c,"TU PRÓXIMO TURNO",70,150,"Inter-B",10,SLATE); tx(c,"Hoy · 09:00 a 17:00",70,122,"PJS-B",24,INK); badge(c,"Publicado",70,84,11)
    button(c,w-48-190,84,170,44,"Marcar entrada","primary",size=13)
    tx(c,"Para cada persona del equipo.",48,36,"Inter-B",12,BLUE)
@vis("29-ig-3",540,540)
def _(c,w,h):
    c.setFillColor(BLUE); c.rect(0,0,w,h,stroke=0,fill=1); logo_h(c,48,h-100,36,bg=WHITE,fg=INK,word=WHITE)
    yy=h-170
    for ln in ["Publicá la semana.","Tu equipo","se entera."]: tx(c,ln,48,yy,"PJS-XB",44,WHITE); yy-=52
    for i,(t,k) in enumerate([("Ana · 09–17","Publicado"),("Luis · 14–22","Publicado"),("Sofía · 22–06","Modificado")]):
        y=150-i*44; rr(c,48,y,w-96,36,10,WHITE); tx(c,t,64,y+13,"Inter-B",13,INK); badge(c,k,w-48-130,y+7,9.5)
    tx(c,"nexo.com.ar",w-48,32,"Inter-B",11,WHITE,"r")

@vis("30-linkedin",792,198)
def _(c,w,h):
    c.setFillColor(INK); c.rect(0,0,w,h,stroke=0,fill=1); c.setFillColor(MINT); c.rect(0,0,w,6,stroke=0,fill=1)
    c.setStrokeColor(NAVY2); c.setLineWidth(1.4)
    pts=[(w-250,150),(w-340,95),(w-190,60),(w-290,30),(w-90,120)]
    for a,b in [(0,1),(1,2),(1,3),(2,3),(0,4),(2,4)]: c.line(*pts[a],*pts[b])
    for j,(px,py) in enumerate(pts): c.setFillColor(MINT if j==0 else NAVY2); c.circle(px,py,5 if j==0 else 4,stroke=0,fill=1)
    logo_h(c,110,h-84,42,bg=WHITE,fg=INK,word=WHITE); tx(c,"Todo tu equipo, en un solo lugar.",110,h-120,"Inter-SB",15,SOFT); tx(c,"Horarios · Asistencia · Solicitudes para equipos chicos",110,h-140,"Inter",11,H("#8FA0C8"))
@vis("31-avatar",200,200)
def _(c,w,h):
    c.setFillColor(WHITE); c.rect(0,0,w,h,stroke=0,fill=1); logo_icon(c,22,22,156)
@vis("32-og",600,315)
def _(c,w,h):
    c.setFillColor(INK); c.rect(0,0,w,h,stroke=0,fill=1); c.setFillColor(MINT); c.rect(0,h-8,w,8,stroke=0,fill=1)
    c.setStrokeColor(NAVY2); c.setLineWidth(1.5)
    pts=[(w-120,230),(w-200,160),(w-80,110),(w-170,60)]
    for a,b in [(0,1),(1,2),(1,3),(2,3)]: c.line(*pts[a],*pts[b])
    for j,(px,py) in enumerate(pts): c.setFillColor(MINT if j==0 else NAVY2); c.circle(px,py,6 if j==0 else 5,stroke=0,fill=1)
    logo_h(c,40,h-76,34,bg=WHITE,fg=INK,word=WHITE)
    yy=h-130
    for ln in ["Todo tu equipo,","en un solo lugar."]: tx(c,ln,40,yy,"PJS-XB",36,WHITE); yy-=42
    tx(c,"Horarios, asistencia y solicitudes desde el celular.",40,yy-6,"Inter",14,SOFT); tx(c,"nexo.com.ar",40,32,"Inter-B",12,MINT)

@vis("33-documentos",482,230)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    # portada
    x=20; y=18; pw=124; ph=176
    rr(c,x,y,pw,ph,4,INK); c.setFillColor(MINT); c.rect(x,y+ph-6,pw,6,stroke=0,fill=1); logo_h(c,x+12,y+ph-40,14,bg=WHITE,fg=INK,word=WHITE)
    for i,ln in enumerate(["Propuesta de valor","y programa piloto"]): tx(c,ln,x+12,y+82-i*17,"PJS-XB",12,WHITE)
    c.setFillColor(MINT); c.roundRect(x+12,y+56,24,3,1.5,stroke=0,fill=1); tx(c,"Subtítulo en Inter Regular",x+12,y+44,"Inter",5.8,SOFT); tx(c,"Versión 2.1 · fecha · audiencia",x+12,y+14,"Inter",5,H("#8FA0C8"))
    # interior
    x2=170
    rr(c,x2,y,pw,ph,4,WHITE,LINE); c.setStrokeColor(LINE); c.line(x2+10,y+ph-16,x2+pw-10,y+ph-16); logo_icon(c,x2+10,y+ph-14,8); tx(c,"NEXO",x2+21,y+ph-12,"PJS-XB",5,INK); tx(c,"Título del doc",x2+pw-10,y+ph-12,"Inter",4.6,SLATE,"r")
    tx(c,"1. Por qué existe NEXO",x2+12,y+ph-36,"PJS-XB",9,INK); c.setFillColor(MINT); c.roundRect(x2+12,y+ph-42,22,2.4,1.2,stroke=0,fill=1)
    for k in range(7): rr(c,x2+12,y+ph-56-k*7,pw-24-(k%3)*18,2.6,1.3,LINE)
    tx(c,"Subtítulo",x2+12,y+ph-112,"Inter-B",6.4,BLUE)
    rr(c,x2+12,y+34,pw-24,38,2,None,LINE); c.setFillColor(INK); c.rect(x2+12,y+60,pw-24,12,stroke=0,fill=1)
    for k in range(2): rr(c,x2+14,y+50-k*10,pw-28,2.6,1.3,LINE)
    c.line(x2+10,y+14,x2+pw-10,y+14); tx(c,"v2.1 · fecha",x2+10,y+6,"Inter",4.4,SLATE); tx(c,"Página 3",x2+pw-10,y+6,"Inter",4.4,SLATE,"r")
    # notas
    nx=320
    tx(c,"ESTRUCTURA",nx,h-26,"Inter-B",7.5,SLATE)
    for i,t in enumerate(["Portada Tinta con filete Menta y logo blanco.","Títulos en Plus Jakarta Sans ExtraBold, con barra Menta.","Cuerpo en Inter 9.5–10.5 pt, interlineado 1.5.","Tablas con encabezado Tinta y filas alternas Niebla.","Pie: versión, fecha y número de página.","Un máximo de 3 niveles de título por página."]):
        yy=h-48-i*20
        tx(c,"•",nx,yy,"Inter-B",8,BLUE)
        for j,ln in enumerate(wrap(t,"Inter",7.6,w-nx-20)): tx(c,ln,nx+10,yy-j*9,"Inter",7.6,INK)

@vis("35-voz",482,250)
def _(c,w,h):
    pairs=[("Procedí a realizar la publicación del cronograma.","Publicá la semana.",),("Error 500: operación fallida.","No pudimos guardar tu marcación. Probá de nuevo."),("Solicitud en estado PENDING.","Tu solicitud está pendiente."),("Evento IN registrado para el empleado 4521.","Ana marcó entrada a las 09:02."),("Controlá a tu gente en tiempo real.","Tené el registro claro, para vos y para tu equipo.")]
    cw=(w-16)/2
    tx(c,"EVITÁ",0,h-10,"Inter-B",7.5,DANFG); tx(c,"HACELO ASÍ",cw+16,h-10,"Inter-B",7.5,MINTFG)
    for i,(bad,good) in enumerate(pairs):
        y=h-24-(i+1)*44
        rr(c,0,y,cw,38,10,DANBG); check(c,14,y+19,False,6); 
        for j,ln in enumerate(wrap(bad,"Inter",7.8,cw-44)[:2]): tx(c,ln,28,y+23-j*10,"Inter",7.8,INK)
        rr(c,cw+16,y,cw,38,10,MINTBG); check(c,cw+30,y+19,True,6)
        for j,ln in enumerate(wrap(good,"Inter-SB",7.8,cw-44)[:2]): tx(c,ln,cw+44,y+23-j*10,"Inter-SB",7.8,INK)


# ===== versiones corregidas (sobrescriben las anteriores) =====
@vis("01-anatomia",482,210)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    ix,iy,isz=34,50,124; s_=isz/64.0
    logo_icon(c,ix,iy,isz)
    P=lambda a,b:(ix+a*s_,iy+(64-b)*s_)
    notes=[(P(63,40),198,h-52,"Placa redondeada","Radio = 25 % del lado. Color Tinta."),
           (P(45,18),198,h-96,"Punto Menta","El turno confirmado, el equipo conectado."),
           (P(32,32),198,h-140,"La N de un solo trazo","Es el 'nexo': un recorrido continuo que une los puntos.")]
    for (px,py),lx,ly,t1,t2 in notes:
        c.saveState(); c.setStrokeColor(BLUE); c.setFillColor(BLUE); c.setLineWidth(0.8); c.line(px,py,lx-6,ly+3); c.circle(px,py,2.4,stroke=0,fill=1); c.restoreState()
        tx(c,t1,lx,ly,"Inter-B",8.6,INK); tx(c,t2,lx,ly-11,"Inter",7.5,SLATE)
    c.setStrokeColor(LINE); c.line(198,40,w-18,40)
    logo_h(c,198,8,26); tx(c,"Logo horizontal: ícono + NEXO en Plus Jakarta Sans ExtraBold (vectorizado en los SVG).",198+logo_w(26)+12,16,"Inter",6.6,SLATE)

@vis("04-tamanos-minimos",482,236)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    tx(c,"ÍCONO (1 pt = 1 px)",16,h-22,"Inter-B",7.5,SLATE)
    x=16
    for sz in (80,56,40,24,16):
        logo_icon(c,x,h-34-sz,sz); tx(c,f"{sz} px",x+sz/2,h-48-80,"Inter-B",7.4,INK,"c"); x+=sz+18
    tx(c,"Mínimo 24 px en pantalla.",16,70,"Inter-B",7.6,INK); tx(c,"16 px solo como favicon.",16,58,"Inter",7.4,SLATE)
    tx(c,"LOGO HORIZONTAL",316,h-22,"Inter-B",7.5,SLATE)
    y=h-34
    for hh,lab in ((46,"≈ 140 px"),(38,"≈ 115 px"),(32,"≈ 96 px · mínimo")):
        y-=hh; logo_h(c,316,y,hh); tx(c,lab,316+logo_w(hh)+8 if logo_w(hh)+8<130 else 316,y-10 if False else y+hh/2-3,"Inter",6.8,SLATE) if False else tx(c,lab,316,y-10,"Inter",6.8,SLATE); y-=18
    tx(c,"En impreso: logo horizontal de 25 mm de ancho como mínimo.",16,24,"Inter",7.4,INK)

@vis("07-proporcion",482,92)
def _(c,w,h):
    tx(c,"PROPORCIÓN DE USO EN UNA PANTALLA O PIEZA",0,h-10,"Inter-B",7.5,SLATE)
    parts=[("60 %",.60,WHITE,INK,"Neutros (Blanco y Niebla)"),("25 %",.25,INK,WHITE,"Tinta"),("12 %",.12,BLUE,WHITE,"Azul Nexo"),("3 %",.03,MINT,INK,"Menta y estados")]
    x=0
    for t,p,bg,fg,n in parts:
        ww=w*p; rr(c,x,34,ww-3,38,6,bg,LINE)
        if p>0.05: tx(c,t,x+8,49,"Inter-B",9,fg)
        tx(c,n,x,20,"Inter",6.6,SLATE) if p>0.05 else tx(c,n,w,20,"Inter",6.6,SLATE,"r")
        x+=ww

@vis("12-espaciado-radios",482,218)
def _(c,w,h):
    tx(c,"ESCALA DE ESPACIADO · múltiplos de 4 px",0,h-10,"Inter-B",7.5,SLATE)
    x=0; base=h-30
    for v in (4,8,12,16,24,32,48):
        rr(c,x,base-v,v,v,min(2,v/4),BLUE); tx(c,str(v),x+v/2,base-58,"Inter-B",7,INK,"c"); x+=v+26
    tx(c,"RADIOS",0,h-92,"Inter-B",7.5,SLATE)
    for i,(r,n) in enumerate([(8,"8 · chips y tags"),(12,"12 · botones e inputs"),(16,"16 · tarjetas"),(17,"Pastilla · estados")]):
        rr(c,i*122,h-136,110,34,r,WHITE,LINE); tx(c,n,i*122+55,h-150,"Inter",7,INK,"c")
    tx(c,"SOMBRA DE TARJETA",0,h-168,"Inter-B",7.5,SLATE)
    c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(1,h-210,110,30,12,stroke=0,fill=1); c.restoreState()
    rr(c,0,h-208,110,30,12,WHITE,LINE)
    tx(c,"0 1 2 / 0 4 12 · tinta al 6 %",126,h-196,"Inter",7.4,SLATE)

@vis("14-estados-badges",482,190)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"TURNOS",16,h-20,"Inter-B",7.5,SLATE); x=16
    for s_ in ("Borrador","Publicado","Modificado","Cancelado"): x+=badge(c,s_,x,h-44)+8
    tx(c,"ASISTENCIA",16,h-72,"Inter-B",7.5,SLATE); x=16
    for s_ in ("En curso","Falta salida","Pendiente","Aprobada"): x+=badge(c,s_,x,h-96)+8
    tx(c,"SOLICITUDES Y CONFLICTOS",16,h-122,"Inter-B",7.5,SLATE); x=16
    for s_ in ("Pendiente","Aprobada","Rechazada","Superposición"): x+=badge(c,s_,x,h-146)+8
    tx(c,"Siempre: ícono + palabra + color. Nunca solo color.",16,10,"Inter-B",7.2,INK)

@vis("24-icono-app",482,196)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    x=16
    for sz in (80,56,40,24,16):
        logo_icon(c,x,h-24-sz,sz); tx(c,str(sz),x+sz/2,h-114,"Inter-B",6.8,INK,"c"); x+=sz+16
    mx=300; my=h-24-84; ms=84
    rr(c,mx,my,ms,ms,0,INK); logo_icon(c,mx+ms*0.2,my+ms*0.2,ms*0.6,plate=False)
    c.saveState(); c.setStrokeColor(MINT); c.setDash(3,2); c.circle(mx+ms/2,my+ms/2,ms*0.4,stroke=1,fill=0); c.restoreState()
    tx(c,"Maskable (PWA)",mx,my-12,"Inter-B",7,INK); tx(c,"N al 60 %, dentro del círculo",mx,my-22,"Inter",6.4,SLATE)
    logo_icon(c,410,h-24-60,60); tx(c,"iOS / Android",410,h-24-72,"Inter",6.6,SLATE)
    tx(c,"Tamaños incluidos: 16 · 32 · 48 · 64 · 128 · 180 (iOS) · 192 · 256 · 512 · 1024 en branding/png/.",16,16,"Inter",7.4,INK)

# ===== ajustes finos =====
_old01=VIS["01-anatomia"][2]
@vis("01-anatomia",482,210)
def _(c,w,h):
    _old01(c,w,h)
    rr(c,198+logo_w(26)+8,6,w-198-logo_w(26)-8-6,30,0,MIST)   # tapa el texto largo
    tx(c,"Logo horizontal: ícono + NEXO en",198+logo_w(26)+12,22,"Inter",6.6,SLATE); tx(c,"Plus Jakarta Sans ExtraBold.",198+logo_w(26)+12,13,"Inter",6.6,SLATE)

@vis("07-proporcion",482,92)
def _(c,w,h):
    tx(c,"PROPORCIÓN DE USO EN UNA PANTALLA O PIEZA",0,h-10,"Inter-B",7.5,SLATE)
    parts=[("60 %",.60,WHITE,INK,"Neutros (Blanco y Niebla)"),("25 %",.25,INK,WHITE,"Tinta"),("12 %",.12,BLUE,WHITE,"Azul Nexo"),("3 %",.03,MINT,INK,"")]
    x=0
    for t,p,bg,fg,n in parts:
        ww=w*p; rr(c,x,34,ww-3,38,6,bg,LINE)
        if p>0.05: tx(c,t,x+8,49,"Inter-B",9,fg); tx(c,n,x,22,"Inter",6.6,SLATE)
        x+=ww
    tx(c,"Menta y estados: 3 %",w,8,"Inter",6.6,SLATE,"r")

@vis("12-espaciado-radios",482,236)
def _(c,w,h):
    tx(c,"ESCALA DE ESPACIADO · múltiplos de 4 px",0,h-10,"Inter-B",7.5,SLATE)
    x=4; base=h-30
    for v in (4,8,12,16,24,32,48):
        rr(c,x,base-v,v,v,min(2,v/4),BLUE); tx(c,str(v),x+v/2,base-62,"Inter-B",7,INK,"c"); x+=v+26
    tx(c,"RADIOS",0,h-110,"Inter-B",7.5,SLATE)
    for i,(r,n) in enumerate([(8,"8 · chips y tags"),(12,"12 · botones e inputs"),(16,"16 · tarjetas"),(17,"Pastilla · estados")]):
        rr(c,i*122,h-154,110,34,r,WHITE,LINE); tx(c,n,i*122+55,h-168,"Inter",7,INK,"c")
    tx(c,"SOMBRA DE TARJETA",0,h-188,"Inter-B",7.5,SLATE)
    c.saveState(); c.setFillColor(colors.Color(11/255,27/255,58/255,0.09)); c.roundRect(1,h-230,110,30,12,stroke=0,fill=1); c.restoreState()
    rr(c,0,h-228,110,30,12,WHITE,LINE)
    tx(c,"0 1 2 / 0 4 12 · tinta al 6 %",126,h-216,"Inter",7.4,SLATE)

# ===================== MÓDULO COSTOS =====================
STATE_ICON["Estimación"]=("chart",BLUEL,BLUE)
def money(n): 
    s=f"{abs(n):,.0f}".replace(",","."); return ("-$" if n<0 else "$")+s
def stat_card(c,x,y,w,h,title,big,sub,subcol=SLATE,bigcol=INK,bigsize=15):
    rr(c,x,y,w,h,10,WHITE,LINE); tx(c,title,x+10,y+h-14,"Inter-B",6.2,SLATE); tx(c,big,x+10,y+h-36,"PJS-XB",bigsize,bigcol)
    for i,l in enumerate(wrap(sub,"Inter",6.4,w-20)[:2]): tx(c,l,x+10,y+11+ (10 if len(wrap(sub,"Inter",6.4,w-20))>1 else 0)-i*9,"Inter",6.4,subcol)

@vis("36-costos-calendario",482,300)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"Semana del 9 al 15 de marzo",14,h-20,"PJS-B",10,INK); badge(c,"Estimación",w-96,h-27,6.4)
    # barra de costo
    rr(c,12,h-84,w-24,50,10,MIST,LINE)
    tx(c,"COSTO PROYECTADO",24,h-52,"Inter-B",5.8,SLATE); tx(c,"$1.275.000",24,h-72,"PJS-XB",16,INK)
    tx(c,"PRESUPUESTO",150,h-52,"Inter-B",5.8,SLATE); tx(c,"$1.200.000",150,h-70,"PJS-B",11,INK)
    tx(c,"DESVÍO",252,h-52,"Inter-B",5.8,SLATE); tx(c,"+$75.000 (+6,25 %)",252,h-70,"PJS-B",11,WARNFG)
    # barra progreso
    c.setFillColor(LINE); c.roundRect(24,h-80,w-48-0,3,1.5,stroke=0,fill=1) if False else None
    rr(c,w-112,h-62,88,8,4,LINE); rr(c,w-112,h-62,88,8,4,WARNBG,WARNFG,0.8); 
    tx(c,"106 % del presupuesto",w-24,h-74,"Inter-B",6,WARNFG,"r")
    # alerta
    rr(c,12,h-116,w-24,24,8,WARNBG); ic(c,"alert",20,h-110,12,WARNFG,2); tx(c,"El horario proyecta 30 horas extra. Estás $75.000 por encima del presupuesto semanal.",38,h-107,"Inter-B",7.2,WARNFG)
    # grilla
    x0=84; cw=(w-x0-86)/7; days=["Lun 9","Mar 10","Mié 11","Jue 12","Vie 13","Sáb 14","Dom 15"]
    for i,d in enumerate(days): tx(c,d,x0+i*cw+cw/2,h-132,"Inter-B",6.6,INK,"c")
    tx(c,"Costo",w-14,h-132,"Inter-B",6.6,INK,"r")
    c.setStrokeColor(LINE); c.line(10,h-138,w-10,h-138)
    people=[("Ana Pérez","46 h",{0:"09–17",1:"09–17",2:"09–19",3:"09–17",4:"09–17",6:"10–18"},"$292.500",True),
            ("Luis Gómez","38 h",{0:"14–22",2:"14–22",3:"14–22",4:"14–22",5:"10–16"},"$214.000",False),
            ("Sofía Díaz","40 h",{1:"22–06",2:"22–06",3:"22–06",5:"10–18",6:"10–18"},"$268.000",False),
            ("+ 3 personas","",{},"$500.500",False)]
    for r,(n,hh,sh,cost,ot) in enumerate(people):
        y=h-138-(r+1)*30; tx(c,n,14,y+14,"Inter-B",7,INK if r<3 else SLATE); 
        if hh: tx(c,hh,14,y+5,"Inter",6.2,SLATE)
        c.setStrokeColor(LINE); c.line(10,y,w-10,y)
        for d,t in sh.items():
            x=x0+d*cw+2; rr(c,x,y+4,cw-4,22,5,MINTBG,MINTFG,0.8); tx(c,t,x+(cw-4)/2+2,y+12,"Inter-B",5.6,MINTFG,"c")
        tx(c,cost,w-14,y+17,"Inter-B",7.6,INK,"r")
        if ot: badge(c,"Falta salida" if False else "Modificado",w-72,y+2,5.2) if False else None
        if ot: rr(c,w-58,y+3,44,10,5,WARNBG); tx(c,"6 h extra",w-36,y+5.5,"Inter-B",5.6,WARNFG,"c")
    y=h-138-5*30+4
    tx(c,"Costo por día",14,y+6,"Inter-B",6.4,SLATE)
    vals=["$168.000","$171.000","$232.500","$190.000","$198.000","$162.000","$153.500"]
    for i,v in enumerate(vals): tx(c,v,x0+i*cw+cw/2,y+6,"Inter-B",5.8,INK,"c")
    tx(c,"Se actualiza al crear, mover o borrar un turno. Estimación: no es una liquidación.",14,8,"Inter",6.4,SLATE)

@vis("37-costos-panel",482,330)
def _(c,w,h):
    rr(c,0,0,w,h,12,MIST,LINE)
    tx(c,"Costos · Marzo",14,h-22,"PJS-B",11,INK); badge(c,"Estimación",w-96,h-29,6.4)
    cw=(w-24-16)/3; chh=62
    cards=[("COSTO DEL MES","$3.480.000","Proyección a fin de mes: $4.250.000",SLATE,INK),
           ("COSTO POR HORA TRABAJADA","$5.729","Costo total ÷ horas trabajadas",SLATE,INK),
           ("HORAS EXTRA","9,4 %","$410.000 · 82 h en el mes",WARNFG,WARNFG),
           ("AUSENTISMO","3,1 %","$98.000 en ausencias pagas",SLATE,INK),
           ("PLANIFICADO VS. REAL","+3,4 %","Extras +$52.500 · ausencias −$9.000",WARNFG,WARNFG),
           ("PRESUPUESTO DEL MES","82 %","consumido · proyecta 99 %",MINTFG,MINTFG)]
    for i,(t,b,s_,sc,bc) in enumerate(cards):
        r,cn=divmod(i,3); stat_card(c,12+cn*(cw+8),h-40-(r+1)*chh-r*8,cw,chh,t,b,s_,sc,bc)
    # barras por sector
    y0=h-40-2*chh-8-18
    rr(c,12,12,(w-32)/2,y0-12,10,WHITE,LINE); tx(c,"COSTO POR SECTOR",24,y0-14,"Inter-B",6.2,SLATE)
    for i,(n,v,p) in enumerate([("Salón",1520000,.82),("Cocina",1260000,.68),("Barra",700000,.38)]):
        yy=y0-38-i*26; tx(c,n,24,yy+2,"Inter-B",6.8,INK); rr(c,64,yy-1,(w-32)/2-140,10,5,LINE); rr(c,64,yy-1,((w-32)/2-140)*p,10,5,BLUE)
        tx(c,money(v),(w-32)/2-12+12,yy+2,"Inter-B",6.6,INK,"r")
    # tendencia
    x1=12+(w-32)/2+8; ww=(w-32)/2
    rr(c,x1,12,ww,y0-12,10,WHITE,LINE); tx(c,"ÚLTIMOS 6 MESES (estimación)",x1+12,y0-14,"Inter-B",6.2,SLATE)
    vals=[3.1,3.3,3.2,3.6,3.9,4.25]; mx=4.6; bx=x1+16; bw=(ww-40)/6
    for i,v in enumerate(vals):
        bh=(y0-60)*(v/mx); last=i==5
        rr(c,bx+i*bw,26,bw-8,bh,4,BLUE if last else BLUEL); tx(c,["Oct","Nov","Dic","Ene","Feb","Mar"][i],bx+i*bw+(bw-8)/2,16,"Inter",5.8,SLATE,"c")

@vis("38-costos-comprobante",482,330)
def _(c,w,h):
    items=[("home","Inicio"),("cal","Horarios"),("clock","Marcar"),("list","Pedidos"),("user","Perfil")]
    # teléfono 1: desglose
    phone(c,20,12,126,306); x=20; ww=126
    tx(c,"Mi estimación",x+10,282,"PJS-B",10,INK); tx(c,"Marzo · hasta hoy",x+10,271,"Inter",6.2,SLATE); badge(c,"Estimación",x+ww-60,266,5.2)
    rr(c,x+8,196,ww-16,64,10,WHITE,LINE); tx(c,"MONTO ESTIMADO",x+16,248,"Inter-B",5.4,SLATE); tx(c,"$767.500",x+16,228,"PJS-XB",17,INK); tx(c,"148 h trabajadas · 19 días",x+16,206,"Inter",6.2,SLATE)
    yy=184
    for lab,val in [("Horas normales","$700.000"),("Extras y recargos","$42.500"),("Presentismo","$25.000")]:
        tx(c,lab,x+12,yy,"Inter",6.4,INK); tx(c,val,x+ww-12,yy,"Inter-B",6.4,INK,"r"); c.setStrokeColor(LINE); c.line(x+10,yy-5,x+ww-10,yy-5); yy-=15
    rr(c,x+8,100,ww-16,50,8,BLUEL); 
    for i,l in enumerate(wrap("Estimación con los datos cargados. Puede diferir de tu recibo. No es un recibo de sueldo.","Inter",5.8,ww-30)): tx(c,l,x+14,138-i*8,"Inter",5.8,BLUE)
    navbar(c,x,12,ww,items,4)
    # teléfono 2: solo horas
    phone(c,170,12,126,306); x=170
    tx(c,"Mi estimación",x+10,282,"PJS-B",10,INK); tx(c,"Marzo · hasta hoy",x+10,271,"Inter",6.2,SLATE)
    rr(c,x+8,196,ww-16,64,10,WHITE,LINE); tx(c,"HORAS DEL MES",x+16,248,"Inter-B",5.4,SLATE); tx(c,"148 h",x+16,228,"PJS-XB",17,INK); tx(c,"Normales 140 h · Extra 8 h",x+16,206,"Inter",6.2,SLATE)
    rr(c,x+8,140,ww-16,44,8,MIST,LINE)
    for i,l in enumerate(wrap("Tu negocio muestra solo tus horas. Consultá los montos con tu empleador.","Inter",6,ww-30)): tx(c,l,x+14,172-i*9,"Inter",6,SLATE)
    navbar(c,x,12,ww,items,4)
    # notas
    nx=322
    tx(c,"NIVELES DE VISIBILIDAD",nx,h-30,"Inter-B",7.5,SLATE)
    y=h-50
    for t,d in [("Apagado","El empleado no ve la sección."),("Solo horas","Ve horas normales y extra."),("Total","Ve horas y monto estimado."),("Desglose","Ve monto y sus componentes.")]:
        tx(c,t,nx,y,"Inter-B",8,INK); y-=11
        for ln in wrap(d,"Inter",7.4,w-nx-4): tx(c,ln,nx,y,"Inter",7.4,SLATE); y-=10
        y-=8
    tx(c,"Solo datos propios, siempre.",nx,y-2,"Inter-B",7.4,BLUE)
    tx(c,"Rótulo «Estimación» permanente.",nx,y-14,"Inter-B",7.4,BLUE)

@vis("39-costos-explicacion",482,300)
def _(c,w,h):
    rr(c,0,0,w,h,12,WHITE,LINE)
    tx(c,"Ana Pérez · semana del 9 al 15 de marzo",14,h-22,"PJS-B",10,INK); badge(c,"Estimación",w-96,h-29,6.4)
    tx(c,"Esquema: por hora · $5.000/h · política de combinación: el mayor",14,h-36,"Inter",7,SLATE)
    cols=[("Concepto",14),("Horas",172),("Tarifa",214),("×",262),("Regla aplicada",286),("Importe",w-14)]
    y=h-58
    rr(c,10,y-4,w-20,18,5,INK)
    for n,x in cols: tx(c,n,x,y+1,"Inter-B",6.6,WHITE,"r" if n=="Importe" else "l")
    rows=[("Lun 9 · base","8","$5.000","1,00","—","$40.000"),("Mar 10 · base","8","$5.000","1,00","—","$40.000"),
          ("Mié 11 · base","8","$5.000","1,00","—","$40.000"),("Mié 11 · hora extra","2","$5.000","1,50","Extra diaria > 8 h (1.er tramo)","$15.000"),
          ("Jue 12 · base","8","$5.000","1,00","—","$40.000"),("Vie 13 · base","8","$5.000","1,00","—","$40.000"),
          ("Dom 15 · domingo","6","$5.000","2,00","Domingo","$60.000")]
    for i,r in enumerate(rows):
        yy=y-22-i*19
        sel=(i==3)
        if sel: rr(c,10,yy-5,w-20,18,5,BLUEL,BLUE,0.9)
        for j,((n,x),v) in enumerate(zip(cols,r)):
            fnt="Inter-B" if (j in (0,5) or sel) else "Inter"; tx(c,v,x,yy,fnt,6.8,BLUE if sel else INK,"r" if n=="Importe" else "l")
        c.setStrokeColor(LINE); c.line(10,yy-7,w-10,yy-7)
    yy=y-22-7*19-6
    tx(c,"Total de la semana",14,yy,"PJS-B",9,INK); tx(c,"48 h",172,yy,"Inter-B",8,INK); tx(c,"$275.000",w-14,yy,"PJS-XB",12,INK,"r")
    tx(c,"Costo efectivo por hora: $5.729,17    ·    Promedio por día trabajado: $45.833,33",14,yy-14,"Inter",7,SLATE)
    # panel de explicación
    rr(c,10,8,w-20,48,8,MIST,LINE)
    tx(c,"¿Por qué cuesta esto? (línea seleccionada)",20,40,"Inter-B",7,INK)
    tx(c,"2 h × $5.000 × 1,50 = $15.000 · Turno del mié 11, 09:00 a 19:00 · Regla: hora extra diaria (> 8 h, 1.er tramo, ×1,50)",20,28,"Inter",6.4,INK)
    tx(c,"Valores de ejemplo. Los define el negocio; NEXO no determina qué corresponde pagar.",20,16,"Inter",6.2,SLATE)
