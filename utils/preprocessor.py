import numpy as np
# 💡 수정: scipy.misc 대신 cv2(OpenCV)를 사용하도록 변경
import cv2


def preprocess_input(x, v2=True):
    # x는 이미 NumPy 배열 형태의 이미지 데이터라고 가정
    x = x.astype('float32')
    x = x / 255.0  # 정규화: 0에서 1 사이
    if v2:
        # 중심화 및 스케일링: -1에서 1 사이
        x = x - 0.5
        x = x * 2.0
    return x

def _imread(image_name, size=(48, 48)):
    # 💡 수정: cv2.imread를 사용하여 이미지 로드 (흑백 모드: 0)
    image_array = cv2.imread(image_name, 0) 
    
    # 💡 수정: cv2.resize를 사용하여 리사이징
    if image_array is not None:
        image_array = cv2.resize(image_array, size)
    
    return image_array

def _imresize(image_array, size):
    # 💡 수정: cv2.resize를 사용하여 이미지 배열 크기 조정
    # INTER_LINEAR 보간법은 기본값으로 두고 사용합니다.
    return cv2.resize(image_array, size)

def to_categorical(integer_classes, num_classes=2):
    integer_classes = np.asarray(integer_classes, dtype='int')
    num_samples = integer_classes.shape[0]
    categorical = np.zeros((num_samples, num_classes))
    # 원-핫 인코딩 수행
    categorical[np.arange(num_samples), integer_classes] = 1
    return categorical