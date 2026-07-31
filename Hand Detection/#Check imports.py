#Check imports
import mediapipe as mp
import cv2

print("File:", mp.__file__)
print("Version:", mp.__version__)
print("Has solutions?", hasattr(mp, "solutions"))

print()

print("File:", cv2.__file__)
print("Version:", cv2.__version__)
print("Has cvtOColor?", hasattr(mp, "cvtColor"))
"""
print("-------------------")
import mediapipe as mp

for i in dir(mp):
    print(i)

print("-------------------")
#print(dir(mp))

"""