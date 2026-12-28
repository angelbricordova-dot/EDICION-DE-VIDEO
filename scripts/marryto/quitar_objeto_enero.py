"""Enero 2, 4 y 7 (28-dic): falta un objeto de la lista (el truco del "toca 2 veces").
2 sin huevo, 7 sin pastilla, 4 sin cámara y con los auriculares movidos de la pared al respaldo de la silla.
Lee public/marryto/material/orig/ene-<n>-gemini.jpg y escribe en la carpeta que se le pase:
  python scripts/marryto/quitar_objeto_enero.py <carpeta>   (luego copiar e2/e4/e7.png a ene-<n>.jpg)"""
import cv2, numpy as np, sys
M="public/marryto/material/"; S=sys.argv[1]
def interp_rows(im,x0,x1,y0,y1):
    for y in range(y0,y1):
        a=im[y,x0].astype(float); b=im[y,x1].astype(float)
        for x in range(x0+1,x1):
            t=(x-x0)/(x1-x0); im[y,x]=(a*(1-t)+b*t)
# 7: pastilla fuera
im=cv2.imread(M+"orig/ene-7-gemini.jpg"); m=np.zeros(im.shape[:2],np.uint8)
cv2.ellipse(m,(558,786),(27,17),0,0,360,255,-1)
im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA); cv2.imwrite(S+"/e7.png",im)
im=cv2.imread(M+"orig/ene-2-gemini.jpg")
def suaviza_v(im,x0,x1,y0,y1,k=21):
    r=im[y0-k:y1+k,x0:x1].copy(); r=cv2.GaussianBlur(r,(1,k),0); im[y0:y1,x0:x1]=r[k:-k]
im=cv2.imread(M+"orig/ene-2-gemini.jpg")
interp_rows(im,1008,1062,350,421); suaviza_v(im,1009,1062,352,419,15)
cv2.imwrite(S+"/e2.png",im)
im=cv2.imread(M+"orig/ene-4-gemini.jpg"); o=im.copy()
im[366:412,456:505]=im[363:364,456:505]; im[371:412,448:456]=im[371:412,456:457]; im[384:412,444:448]=im[384:412,456:457]
interp_rows(im,440,506,412,427)
interp_rows(im,416,503,205,299)
# auriculares del icono de la columna → en el respaldo morado de la silla
ic=o[275:410,955:1100].copy()
g=cv2.cvtColor(ic,cv2.COLOR_BGR2GRAY); fondo=(g>235).astype(np.uint8)
ff=fondo.copy(); mask=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8)
for p in [(0,0),(ff.shape[1]-1,0),(0,ff.shape[0]-1),(ff.shape[1]-1,ff.shape[0]-1)]: cv2.floodFill(ff,mask,p,2)
alpha=(ff!=2).astype(np.uint8)*255
ys,xs=np.where(alpha>0); ic=ic[ys.min():ys.max()+1,xs.min():xs.max()+1]; alpha=alpha[ys.min():ys.max()+1,xs.min():xs.max()+1]
# quitar las letras si entraron
w=66; h=int(ic.shape[0]*w/ic.shape[1])
ic=cv2.resize(ic,(w,h),interpolation=cv2.INTER_AREA); a=cv2.resize(alpha,(w,h)).astype(float)[...,None]/255
X,Y=36,316
roi=im[Y:Y+h,X:X+w].astype(float); im[Y:Y+h,X:X+w]=(ic*a+roi*(1-a)).astype(np.uint8)
cv2.imwrite(S+"/e4.png",im); print(ic.shape)
