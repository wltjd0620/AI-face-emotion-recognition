# 감정 인식 (Emotion Recognition)
이 소프트웨어는 비디오나 웹캠 피드에서 사람의 얼굴과 해당하는 감정을 인식합니다. OpenCV와 딥러닝으로 구동됩니다.

## 환경 요구사항

### Python 버전
- **권장**: Python 3.8 - 3.11
- **테스트 완료**: Python 3.10.15
- **주의**: Python 3.12+는 일부 패키지 호환성 문제가 있을 수 있습니다

### 시스템 요구사항
- Windows 10/11, macOS, Linux
- 최소 4GB RAM (8GB 권장)
- 웹캠 (실시간 감정 인식용)

## 설치 방법

### 1. 저장소 클론
```bash
git clone https://github.com/petercunha/Emotion.git
cd Emotion/
```

### 2. 가상환경 생성 (권장)
```bash
# Windows
python -m venv emotion_env
emotion_env\Scripts\activate

# macOS/Linux
python3 -m venv emotion_env
source emotion_env/bin/activate
```

### 3. 패키지 설치
```bash
pip install -r requirements.txt
```

### 4. 프로젝트 실행
```bash
python emotions.py
```

## 문제 해결

### 일반적인 오류들
1. **ImportError: No module named 'cv2'**
   ```bash
   pip install opencv-python
   ```

2. **TensorFlow 호환성 오류**
   - Python 3.8-3.11 사용 확인
   - TensorFlow 2.10-2.19 버전 사용

3. **카메라 접근 오류**
   - 다른 프로그램이 카메라를 사용 중인지 확인
   - `emotions.py`에서 카메라 인덱스 변경 (0 → 1)


## 감정 분류를 위한 새로운 모델 훈련

- [여기](https://www.kaggle.com/c/challenges-in-representation-learning-facial-expression-recognition-challenge/data)에서 fer2013.tar.gz 파일을 다운로드합니다
- 다운로드한 파일을 이 저장소 내의 datasets 디렉토리로 이동합니다
- 파일의 압축을 해제합니다:
`tar -xzf fer2013.tar`
- orriaga의 저장소에서 train_emotion_classifier.py를 [여기](https://github.com/oarriaga/face_classification/blob/master/src/train_emotion_classifier.py)에서 다운로드합니다
- train_emotion_classification.py 파일을 실행합니다:
`python3 train_emotion_classifier.py`


## 딥러닝 모델

사용된 모델은 Octavio Arriaga, Paul G. Plöger, Matias Valdenegro가 작성한 이 [연구 논문](https://github.com/oarriaga/face_classification/blob/master/report.pdf)에서 가져왔습니다.

![Model](https://i.imgur.com/vr9yDaF.png?1)


## 크레딧

* 컴퓨터 비전은 OpenCV로 구동됩니다.
* 신경망 구조는 Tensorflow와 함께 Keras로 구동됩니다.
* 합성곱 신경망(CNN) 딥러닝 아키텍처는 이 [연구 논문](https://github.com/oarriaga/face_classification/blob/master/report.pdf)에서 가져왔습니다.
* 사전 훈련된 Keras 모델과 대부분의 OpenCV 코드는 GitHub 사용자 [oarriaga](https://github.com/oarriaga)가 제공했습니다.
