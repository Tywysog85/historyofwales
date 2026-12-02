# Golden evening finish for a Redbubble print (colour only; never touches the model). Usage: python3 tools/print_golden.py in.png out.png [sun_x sun_y]
# python3 grade2.py in out [sunx sunY as fractions, default .8 .05]
import sys, numpy as np, cv2
src,dst=sys.argv[1:3]; sx=float(sys.argv[3]) if len(sys.argv)>3 else .8; sy=float(sys.argv[4]) if len(sys.argv)>4 else .05
im=cv2.imread(src).astype(np.float32)/255; h,w=im.shape[:2]; R=w/1600
# 1 clarity: local contrast on luminance
lum=im.mean(2)
blur=cv2.GaussianBlur(lum,(0,0),18*R)
im=np.clip(im+(lum-blur)[...,None]*0.55,0,1)
# 2 sky: bright, bluish/low-sat pixels with nothing above -> warm sunset gradient
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
sky=((hsv[...,2]>0.55)&((hsv[...,0]>180)&(hsv[...,0]<250)|(hsv[...,1]<0.18))).astype(np.float32)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
sky*=np.clip(1.2-yy/(h*0.55),0,1)
sky=cv2.GaussianBlur(sky,(0,0),6*R)
top=np.array([0.62,0.62,0.70]);hor=np.array([0.55,0.78,0.98])  # BGR: dusky blue top -> amber horizon
t=np.clip(yy/(h*0.5),0,1)[...,None]
grad=top*(1-t)+hor*t
skyl=im.mean(2,keepdims=True)
im=im*(1-sky[...,None]*0.65)+(grad*(0.55+0.6*skyl))*sky[...,None]*0.65
# 3 golden grade + gentle S-curve
x=im*im*(3-2*im)*0.5+im*0.5
l=x.mean(2,keepdims=True)
x=x*(1+(np.array([0.78,0.95,1.14])-1)*l)
hsv=cv2.cvtColor(np.clip(x,0,1).astype(np.float32),cv2.COLOR_BGR2HSV)
gm=((hsv[...,0]>60)&(hsv[...,0]<170)).astype(np.float32); hsv[...,0]-=gm*20; hsv[...,1]*=(1-0.25*gm)
x=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
# 4 aerial haze: farther (higher in frame) = lighter, warmer, less contrast
hz=np.clip(1-yy/(h*0.6),0,1)**1.5*0.28
haze=np.array([0.70,0.82,0.95])
x=x*(1-hz[...,None])+haze*hz[...,None]
# 5 sun glow from corner
d=np.sqrt(((xx-w*sx)/w)**2+((yy-h*sy)/w)**2)
glow=np.exp(-(d/0.35)**2)[...,None]*np.array([0.20,0.40,0.62])
x=1-(1-x)*(1-glow)
# 6 bloom on highlights
g=cv2.GaussianBlur(np.clip(x-0.65,0,1),(0,0),10*R); x=1-(1-x)*(1-g*0.5)
# 7 vignette
v=np.sqrt(((xx-w/2)/(w/2))**2+((yy-h*0.5)/(h/2))**2)
x=x*(1-0.38*np.clip(v-0.45,0,1)[...,None])
# 8 fine sharpen
b2=cv2.GaussianBlur(x,(0,0),1.2*R); x=x+(x-b2)*0.6
cv2.imwrite(dst,np.clip(x*255,0,255).astype(np.uint8))
