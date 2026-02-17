import cv2

url = "http://10.10.1.177:8080/video" #change your ip address

cap = cv2.VideoCapture(url)

ret, prev = cap.read()
prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(prev_gray, gray)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

    if thresh.sum() > 500000:
        cv2.putText(frame,"Motion",(10,40),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

    prev_gray = gray

    cv2.imshow("Motion Demo", frame)

    if cv2.waitKey(1)==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()