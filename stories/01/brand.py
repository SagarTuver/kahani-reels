from lib import *
s=C.ImageSurface(C.FORMAT_RGB24,1000,1000);c=C.Context(s);col(c,"#27235f");c.paint();c.save();c.rectangle(0,0,1000,1000);c.clip();c.restore()
logo(c,500,500,1.0);s.write_to_png("logo.png")
w,h=1640,624
s=C.ImageSurface(C.FORMAT_RGB24,w,h);c=C.Context(s)
grad(c,0,0,0,h,[(0,"#27235f"),(.5,"#8a3f7f"),(.85,"#f47b52"),(1,"#ffc45c")]);c.paint();glow(c,820,520,620,"#ffe9a0",.7)
c.save();c.translate(0,-690);hill(c,1210,24,210,1,"#6a3d74",x1=w+100);hill(c,1255,12,260,3,"#40295c",x1=w+100);c.restore()
n,f=person(c,330,590,.62,1,arms=(98,128,112,140),head=-14,smile=1,look=(.3,-.8))
string(c,n,(455,118),20);kite(c,455,118,.52,18)
kite(c,1440,150,.42,-12,1,False,("#35a7a0","#ffd166"));kite(c,1140,80,.26,14,2,False,("#e8483f","#ffc93c"))
text(c,"कहानी से हौसला",930,290,128,1100,stroke=10);text(c,"रोज़ एक छोटी कहानी जो हिम्मत दे",930,420,50,1100,fg="#ffe9a8",stroke=6)
s.write_to_png("cover.png")
