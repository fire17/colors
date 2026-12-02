from PIL import Image, ImageDraw, ImageFont
import sys, itertools
F = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
he = lambda s: s[::-1]
HX = {1:"#E53935",2:"#FB8C00",3:"#FDD835",4:"#43A047",5:"#1E88E5",6:"#3949AB",7:"#8E24AA"}
KW = {(1,2):"תשוקה",(1,3):"דחף",(1,4):"אהבה מקורקעת",(1,5):"אש ומים",(1,6):"בטן וחזון",(1,7):"מהשורש לכתר",
(2,3):"שמחה",(2,4):"חום רגשי",(2,5):"לבטא רגש",(2,6):"חזון אמנותי",(2,7):"מיניות מקודשת",
(3,4):"צמיחה",(3,5):"בהירות",(3,6):"שכל ואינטואיציה",(3,7):"אגו והתמסרות",
(4,5):"לדבר מהלב",(4,6):"חוכמה חומלת",(4,7):"אהבה אלוהית",
(5,6):"אמת פנימית",(5,7):"תפילה",(6,7):"הארה"}
pairs = list(itertools.combinations(range(1,8),2))
COLS,ROWS,CW,CH,TOP = 7,3,300,330,140
W,H = COLS*CW, TOP+ROWS*CH+60
img = Image.new("RGB",(W,H),"#111"); d = ImageDraw.Draw(img)
f = lambda n,s: ImageFont.truetype(n,s)
d.text((W//2,70),he("זוגות הצבעים")+" 21",font=f(F,64),fill="white",anchor="mm")
for k,(a,b) in enumerate(pairs):
    r,c = divmod(k,COLS); x0,y0 = c*CW+8, TOP+r*CH+8; x1,y1 = x0+CW-16, y0+CH-16
    mid = (x0+x1)//2
    d.rounded_rectangle([x0,y0,x1,y1],radius=24,fill=HX[a])
    d.rectangle([mid,y0,x1-24,y1],fill=HX[b]); d.pieslice([x1-48,y0,x1,y0+48],270,360,fill=HX[b])
    d.pieslice([x1-48,y1-48,x1,y1],0,90,fill=HX[b]); d.rectangle([x1-24,y0+24,x1,y1-24],fill=HX[b])
    d.rounded_rectangle([x0+20,y1-110,x1-20,y1-20],radius=18,fill="#111")
    d.text((mid,(y0+y1-110)//2),f"{a} + {b}",font=f(FB,64),fill="white",anchor="mm",stroke_width=4,stroke_fill="#000")
    kw = KW[(a,b)]; sz = 40 if len(kw)<=9 else 32
    d.text((mid,y1-65),he(kw),font=f(F,sz),fill="white",anchor="mm")
d.text((W//2,H-30),he("משמאל לימין, שורה אחרי שורה"),font=f(F,30),fill="#bbb",anchor="mm")
img.save(sys.argv[1]); print("ok")
