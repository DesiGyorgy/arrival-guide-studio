from pathlib import Path
import math,subprocess
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
out=root/'media';out.mkdir(exist_ok=True)
W,H,FPS=640,800,24
font_path=Path('C:/Windows/Fonts/arial.ttf')
bold_path=Path('C:/Windows/Fonts/arialbd.ttf')
if not font_path.exists():
 font_path=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');bold_path=font_path.with_name('DejaVuSans-Bold.ttf')
def font(n,b=False):return ImageFont.truetype(str(bold_path if b else font_path),n)
pipe=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(out/'arrival-guide-demo.mp4')],stdin=subprocess.PIPE)
for frame in range(FPS*10):
 t=frame/FPS;im=Image.new('RGB',(W,H),'#091620');d=ImageDraw.Draw(im)
 z=1+.04*min(t/8,1)
 def p(x,y,h=0):return (320+z*(.69*x-.39*y),390+z*(.25*x+.54*y-h))
 def poly(coords,fill):d.polygon([p(*q) for q in coords],fill=fill)
 poly([(-350,-420,0),(350,-420,0),(350,420,0),(-350,420,0)],'#172b38')
 poly([(-80,-500,0),(80,-500,0),(80,500,0),(-80,500,0)],'#344754')
 for x in (-86,86):d.line([p(x,-500),p(x,500)],fill='#6c8592',width=3)
 d.line([p(0,-500),p(0,500)],fill='#d8e3e8',width=2)
 for y in range(-460,500,70):
  for x in (-42,42):d.line([p(x,y),p(x,y+28)],fill='#b4c7d1',width=2)
 # Fictional pickup courtyard and a dimensional building.
 poly([(-330,-100,0),(-100,-100,0),(-100,155,0),(-330,155,0)],'#536573')
 def building(x,y,w,l,h):
  poly([(x,y,0),(x+w,y,0),(x+w,y,h),(x,y,h)],'#325b72')
  poly([(x+w,y,0),(x+w,y+l,0),(x+w,y+l,h),(x+w,y,h)],'#234458')
  poly([(x,y,h),(x+w,y,h),(x+w,y+l,h),(x,y+l,h)],'#6b9db3')
 building(140,-180,160,270,95);building(-320,-210,150,80,50)
 for y in (-70,-15,40,95):
  poly([(-305,y,2),(-245,y,2),(-245,y+28,2),(-305,y+28,2)],'#e0ecf1')
 paths=[([(-42,-410),(-42,-200),(-42,22),(-190,22)],'#27d5ff',.8,4), ([(42,410),(42,210),(42,50),(-190,22)],'#ffbf48',4,7.2)]
 for points,color,start,end in paths:
  amount=max(0,min(1,(t-start)/(end-start)));coords=[p(x,y,5) for x,y in points]
  lengths=[math.dist(a,b) for a,b in zip(coords,coords[1:])];remain=sum(lengths)*amount;drawn=[coords[0]]
  for a,b,ln in zip(coords,coords[1:],lengths):
   if remain<=0:break
   f=min(1,remain/ln);drawn.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));remain-=ln
  if len(drawn)>1:
   d.line(drawn,fill=color,width=11,joint='curve');d.line(drawn,fill='#f4fbff',width=2,joint='curve')
 x,y=p(-190,22,8);r=9+2*math.sin(t*3)
 d.ellipse((x-r-5,y-r-5,x+r+5,y+r+5),outline='#9de9df',width=2)
 d.ellipse((x-6,y-6,x+6,y+6),fill='#ffffff')
 d.rounded_rectangle((x-90,y-49,x+70,y-18),radius=7,fill='#07121d');d.text((x-78,y-43),'PICKUP HERE',font=font(17,True),fill='white')
 d.text((40,34),'ARRIVAL GUIDE',font=font(14,True),fill='#63d7cf')
 d.text((40,62),'Make arrival effortless.',font=font(32,True),fill='#f1f6fa')
 d.text((40,108),'Clear directions. A premium first impression.',font=font(16),fill='#a8bdc9')
 phase='APPROACH FROM THE NORTH' if t<4 else 'APPROACH FROM THE CITY'
 d.text((40,160),phase,font=font(13,True),fill='#27d5ff' if t<4 else '#ffbf48')
 d.rounded_rectangle((40,647,600,697),radius=10,fill='#143b42',outline='#2c807b')
 d.text((66,663),'Google Maps',font=font(18,True),fill='#d5fff7');d.text((370,663),'Waze',font=font(18,True),fill='#d5fff7')
 d.text((40,723),'Arrival Guide Studio',font=font(22,True),fill='white')
 d.text((40,757),'Illustrative fictional location · workflow demonstration',font=font(12),fill='#95aebd')
 if frame==180:im.save(out/'demo-poster.jpg',quality=90)
 pipe.stdin.write(im.tobytes())
pipe.stdin.close()
if pipe.wait():raise SystemExit('FFmpeg failed')
subprocess.run(['ffmpeg','-y','-v','error','-i',str(out/'arrival-guide-demo.mp4'),'-filter_complex','fps=12,scale=384:480:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none','-loop','0',str(out/'arrival-guide-demo.gif')],check=True)
print('Rendered fictional demo')
