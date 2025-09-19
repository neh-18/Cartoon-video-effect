import cv2
import numpy as np
cap=cv2.VideoCapture('sample.mp4')
#cap=cv2.VideoCapture(0)
while(True):
    ret,frame=cap.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gray=cv2.medianBlur(gray,5)
    edges=cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,9)
    color=cv2.bilateralFilter(frame,9,300,300)
    cartoon=cv2.bitwise_and(color,color,mask=edges)
    cv2.imshow('frame',frame)
    cv2.imshow('cartoon',cartoon)
    cv2.imshow('color',color)
    cv2.imshow('edges',edges)
    if cv2.waitKey(1) &  0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()


