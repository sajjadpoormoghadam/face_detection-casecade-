import cv2

print(cv2.__file__)
print(cv2.__version__)
print(hasattr(cv2, "CascadeClassifier"))




"""
if output : 
C:/Users/user/AppData/Local/Programs/Python/Python312/Lib/site-packages/cv2/__init__.py
5.0.0
False

type in terminal
====> python -m pip uninstall opencv-python opencv-contrib-python opencv-python-headless opencv-contrib-python-headless -y
====>python -m pip install opencv-contrib-python==4.11.0.86

"""