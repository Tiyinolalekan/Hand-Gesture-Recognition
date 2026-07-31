#HAND DETECTION USING OPENCV AND MEDIAPIPE
from time import time
import cv2  #Reads data from camera and displays it on the screen
import mediapipe as mp  #For hand tracking developed by Google

mp_hands = mp.solutions.hands  #Hand detection model
mp_draw = mp.solutions.drawing_utils  #Drawing utilities for drawing landmarks on the image
cap = cv2.VideoCapture(0)  #Captures video from the default camera (0)
cap.set(3, 1280)  #Set the width of the video frame resolution i.e, 3 for width and 4 for height
cap.set(4, 720)  #Set the height of the video frame

def fingers_up(hand_landmarks, handedness_label):
     """
     Returns a list of 5 values [thumb, index, middle, ring, pinky],
    each 1 if that finger is extended ("up") and 0 if curled ("down").
     """

     lm = hand_landmarks.landmark
     fingers = []

     #THUMB- Compares x-coordinates cause it moves sideways not up/down
     #direction depends on whether thumb is right or left

     if handedness_label == "Right":
          fingers.append( 1 if lm[4].x < lm[3].x else 0)

     else: #LEFT HAND
          fingers.append(1 if lm[4].x > lm[3].x else 0)

    #Other four fingers where smaller y-value than PIP values indicates up
    #and the opposite indicates down. a small margin is introduced to avod flcikering
     tip_ids = [8,12,16,20]
     pip_ids = [6,10,14,18]
     margin = 0.02

     for tip,pip in zip(tip_ids, pip_ids):
          fingers.append(1 if lm[tip].y < lm[pip].y- margin else 0)

     return fingers


def classify_gestures(fingers):
     """
     Maps finger pattern to a gedsture name
     """

     if fingers == [0,0,0,0,0]:
          return "Fist"

     elif fingers == [1,1,1,1,1] :
          return "Open Palm"

     elif fingers == [0, 1,1,0,0]:
          return "Peace"

     elif fingers == [1,0,0,0,0]:
          return "Thumbs Up"

     elif fingers == [0,1,0,0,0]:
          return "Pointing"

     elif fingers == [0,0,1,0,0]:
          return "Fliiped Off"

     else:
          return "Idk girl"



def main():
    with mp_hands.Hands(
        max_num_hands=2,  #Maximum number of hands to detect
        min_detection_confidence=0.7,  #Minimum confidence value ([0.0, 1.0]) for hand detection to be considered successful
        min_tracking_confidence=0.7  #Minimum confidence value ([0.0, 1.0]) for the hand landmarks to be considered tracked successfully
    ) as hands:

            #Show camera feed and detect hands
            while True:
                attempt = 0
                success, img = cap.read()  #Read the video frame from the camera
                while not success and attempt < 5 :  #Retry reading the frame up to 5 times if unsuccessful
                    time.sleep(0.1)  #Wait for 100 milliseconds before retrying
                    success, img = cap.read()
                    attempt += 1

                if not success:
                    print("Failed to read frame from camera after 5 attempts.")
                    break

                img = cv2.flip(img, 1)  #Flip the image horizontally for a mirror effect
                height, width, _ = img.shape  #Get the height and width of the image
                rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  #Convert the image from BGR to RGB color space
                results = hands.process(rgb)  #Process the image to detect hands and gives all data we need

                if results.multi_hand_landmarks:  #If hands are detected
                     for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                          mp_draw.draw_landmarks(img, 
                                                 hand_landmarks, 
                                                 mp_hands.HAND_CONNECTIONS
                                                 )#  #Draw the landmarks and connections on the image
                          
                          finger_tips = {
                               "Thumb" : hand_landmarks.landmark[4],
                                "Index" : hand_landmarks.landmark[8],
                                "Middle" : hand_landmarks.landmark[12],
                                "Ring" : hand_landmarks.landmark[16],
                                "Pinky" : hand_landmarks.landmark[20]
                          }

                          for name, landmark in finger_tips.items():
                              x, y = int(landmark.x * width), int(landmark.y * height)  #Convert normalized coordinates to pixel coordinates
                              cv2.putText(img,
                                          name,
                                          (x, y - 10),  #Position the text above the fingertip
                                          cv2.FONT_HERSHEY_SIMPLEX,
                                          0.5,  #Font scale
                                          (0, 255, 0),  #Color (Green)
                                            1)  #Thickness of the text
                              cv2.circle(img, (x, y), 5, (0, 0, 255), cv2.FILLED)  #Draw a filled circle at the fingertip position

                          handedness_label = results.multi_handedness[idx].classification[0].label  #Get the label of the hand (Left/Right)
                          fingers = fingers_up(hand_landmarks, handedness_label)
                          gesture = classify_gestures(fingers)

                          wrist = hand_landmarks.landmark[0]
                          wx,wy = int(wrist.x * width), int(wrist.y * height)
                          cv2.putText(img,
                                        f"{handedness_label} : {gesture}",
                                        (width - 250,30),  #Position the text at the top-right corner of the image
                                        cv2.FONT_HERSHEY_SIMPLEX,
                                        0.9,
                                        (255,0,0),  
                                        2)

                          print(fingers)
                          print(gesture) 
                              
                        

                cv2.imshow("Hand Detection", img)  #Display the image in a window named "Hand Detection"

                if cv2.waitKey(1) & 0xFF == ord('q'):  #Wait for the 'q' key to be pressed to exit
                    break

    cap.release()  #Release the camera resource
    cv2.destroyAllWindows()  #Close all OpenCV windows


if __name__ == "__main__":
    main()