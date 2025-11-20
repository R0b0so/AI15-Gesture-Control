import cv2 
import numpy as np

capture = cv2.VideoCapture(0)

if not capture.isOpened():
    print("Could not open camera.")
    exit()
while True:
    ret,frame = capture.read()

    if not ret:
        print("failed to capture image")
        break
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lowerskin = np.array([0,20,70],dtype=np.uint8)
    upperskin = np.array([20,255,255],dtype=np.uint8)
    
    mask=cv2.inRange(hsv,lowerskin,upperskin)

    result = cv2.bitwise_and(frame,frame,mask=mask)

    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        max_contours=max(contours,key=cv2.contourArea)
        
        if cv2.contourArea(max_contours)>400:
            x,y,w,h=cv2.boundingRect(max_contours)

            cv2.rectangle(frame, (x,y) ,(x+w,y+h),(0,255,0),2)

            center_x = int(w+x/2)
            center_y = int(h+y/2)
            cv2.circle(frame,(center_x,center_y),5,(0,0,255),-1)
    cv2.imshow("original",frame)
    cv2.imshow("filtered",result)

    if cv2.waitKey(1) & 0xFF==ord("Q"):
        break
capture.release()
cv2.destroyAllWindows()