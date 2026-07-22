import cv2
import mediapipe as mp
from cvzone.HandTrackingModule import HandDetector
import time
import random

cap =cv2.VideoCapture(0)
detector = HandDetector(maxHands=1)

timer=0
stateresult=False
startgame=False
imgAI_scaled=None

AIScore=0
PlayerScore=0
while True:
    imgBG=cv2.imread("Resources/BG.png")

    success , img = cap.read()

    # Tweak these 4 values to perfectly align the camera feed!
    x_start = 855
    y_start = 230
    box_width = 445
    box_height = 406
    
    imgScaled = cv2.resize(img, (box_width, box_height))
    #find hands
    hands , img = detector.findHands(imgScaled)
    if(startgame):
        if(stateresult is False):
            timer=time.time()-initialtime
            cv2.putText(imgBG,str(int(timer)), (655,460) , cv2.FONT_HERSHEY_PLAIN,6,(255,0,255),4)
        if timer>3:
            stateresult=True
            timer=0
            
            if hands:
                hand=hands[0]
                fingers= detector.fingersUp(hand)
                userplay = None
                if fingers==[1,1,1,1,1]:
                    userplay="paper"
                elif fingers==[0,0,0,0,0]:
                    userplay="rock"
                elif fingers==[0,1,1,0,0]:
                    userplay="scissors"
                
                #   AI move
                computer=random.choice(["rock", "paper", "scissors"])
                if computer=="rock":
                    imgAI = cv2.imread("Resources/Rock.jpg")
                elif computer=="paper":
                    imgAI = cv2.imread("Resources/paper.jpg")
                elif computer=="scissors":
                    imgAI = cv2.imread("Resources/Scissor.jpg")
                
                imgAI_scaled = cv2.resize(imgAI, (box_width, box_height))
                #compare
                if(userplay==computer):
                    result="draw"
                elif(userplay=="rock" and computer=="scissors") or \
                    (userplay=="paper" and computer=="rock") or \
                    (userplay=="scissors" and computer=="paper"):
                    PlayerScore+=1
                else:
                    AIScore+=1

            print(userplay)
            # compute

    if stateresult and imgAI_scaled is not None:
        imgBG[240:240+box_height, 90:90+box_width] = imgAI_scaled
    imgBG[y_start:y_start+box_height, x_start:x_start+box_width] = imgScaled
    
    cv2.putText(imgBG, str(PlayerScore), (1215, 210),cv2.FONT_HERSHEY_SIMPLEX, 1.4, (255, 255, 255), 3)
    cv2.putText(imgBG, str(AIScore), (455, 210),cv2.FONT_HERSHEY_PLAIN, 1.4, (255, 255, 255), 3)

    cv2.imshow("BG",imgBG)
    if PlayerScore==5:
        print("Player Wins")
        break
    elif AIScore==5:
        print("AI Wins")
        break
    key=cv2.waitKey(1)
    if(key==ord("s")):
        startgame=True
        initialtime=time.time()
        stateresult=False
    
