from PIL import Image, ImageDraw, ImageFont
import sys
F = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
def he(s): return s[::-1]  # no raqm: visual-order Hebrew (pure-Hebrew strings only)
C = [  # num, hex, he name, chakra he, chakra sanskrit, location he
 (1,"#E53935","אדום","בסיס","Muladhara","בסיס עמוד השדרה"),
 (2,"#FB8C00","כתום","מקודש","Svadhisthana","מתחת לטבור"),
 (3,"#FDD835","צהוב","מקלעת השמש","Manipura","מקלעת השמש"),
 (4,"#43A047","ירוק","לב","Anahata","מרכז החזה"),
 (5,"#1E88E5","כחול","גרון","Vishuddha","גרון"),
 (6,"#3949AB","אינדיגו","עין שלישית","Ajna","בין הגבות"),
 (7,"#8E24AA","סגול","כתר","Sahasrara","קודקוד הראש"),
]
W,H,TOP = 2100,1100,150
img = Image.new("RGB",(W,H),"#111"); d = ImageDraw.Draw(img)
f = lambda n,s: ImageFont.truetype(n,s)
d.text((W//2,70),he("שבעת צבעי הקשת והצ'קרות"),font=f(F,64),fill="white",anchor="mm")
bw = W//7
for i,(n,hx,nm,ch,sk,loc) in enumerate(C):
    x0 = i*bw; d.rectangle([x0,TOP,x0+bw,H-60],fill=hx)
    cx = x0+bw//2; rr,gg,bb=(int(hx[i:i+2],16)/255 for i in (1,3,5)); L=sum(w*((c/12.92) if c<=0.04045 else ((c+0.055)/1.055)**2.4) for w,c in zip((0.2126,0.7152,0.0722),(rr,gg,bb))); tc = "#222" if L>0.4 else "white"
    d.ellipse([cx-70,TOP+60,cx+70,TOP+200],outline=tc,width=6)
    d.text((cx,TOP+130),str(n),font=f(FB,96),fill=tc,anchor="mm")
    d.text((cx,TOP+300),he(nm),font=f(F,72),fill=tc,anchor="mm")
    d.text((cx,TOP+420),he(ch),font=f(F,40),fill=tc,anchor="mm")
    d.text((cx,TOP+480),sk,font=f(F,34),fill=tc,anchor="mm")
    d.text((cx,TOP+560),he(loc),font=f(F,30),fill=tc,anchor="mm")
    d.text((cx,TOP+640),hx,font=f(F,30),fill=tc,anchor="mm")
d.text((W//2,H-30),he("משמאל לימין: מאחד עד שבע"),font=f(F,32),fill="#bbb",anchor="mm")
img.save(sys.argv[1]); print("ok",sys.argv[1])
