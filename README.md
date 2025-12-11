# 감정 인식 (Emotion Recognition)
이 소프트웨어는 비디오나 웹캠 피드에서 사람의 얼굴과 해당하는 감정을 인식합니다. OpenCV와 딥러닝으로 구동됩니다.

## 프로젝트 소개
이 프로젝트는 [petercunha/Emotion](https://github.com/petercunha/Emotion) 원본 저장소를 기반으로 하여 **환경 설정 및 호환성 문제를 해결**한 버전입니다. 

### 주요 개선사항
- **TensorFlow 2.x 호환성**: `from keras` → `from tensorflow.keras` 변경
- **pandas 최신 버전 지원**: deprecated `as_matrix()` → `values` 변경  
- **정확한 패키지 버전 명시**: 호환성 문제 방지를 위한 버전 범위 설정
- **상세한 환경 설정 가이드**: 실제 환경 구축 경험을 바탕으로 작성
- **자동 환경 검증 스크립트**: `setup_environment.py` 제공

원본 프로젝트에서 발생할 수 있는 환경 설정 문제들을 미리 해결하여, 더 쉽게 프로젝트를 실행할 수 있도록 개선했습니다.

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

### 환경 설정 경험 기반 해결책
원본 프로젝트([petercunha/Emotion](https://github.com/petercunha/Emotion))를 실제로 환경 설정해본 결과, 다음과 같은 문제들이 발생할 수 있습니다:

### 일반적인 오류들
1. **ImportError: No module named 'keras'**
   - **원인**: TensorFlow 2.x에서 Keras가 통합됨
   - **해결**: 코드에서 `from keras` → `from tensorflow.keras`로 수정 (이미 적용됨)

2. **AttributeError: 'DataFrame' object has no attribute 'as_matrix'**
   - **원인**: pandas 최신 버전에서 `as_matrix()` 메서드 제거
   - **해결**: `as_matrix()` → `values` 변경 (이미 적용됨)

3. **ImportError: No module named 'cv2'**
   ```bash
   pip install opencv-python
   ```

4. **TensorFlow 호환성 오류**
   - Python 3.8-3.11 사용 확인
   - TensorFlow 2.10-2.19 버전 사용

5. **카메라 접근 오류**
   - 다른 프로그램이 카메라를 사용 중인지 확인
   - `emotions.py`에서 카메라 인덱스 변경 (0 → 1)

### 자동 환경 검증
환경 설정이 올바른지 확인하려면:
```bash
python setup_environment.py
```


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

### 원본 프로젝트
* **원본 저장소**: [petercunha/Emotion](https://github.com/petercunha/Emotion)
* **원본 작성자**: Peter Cunha

### 기술 스택
* 컴퓨터 비전은 OpenCV로 구동됩니다.
* 신경망 구조는 Tensorflow와 함께 Keras로 구동됩니다.
* 합성곱 신경망(CNN) 딥러닝 아키텍처는 이 [연구 논문](https://github.com/oarriaga/face_classification/blob/master/report.pdf)에서 가져왔습니다.
* 사전 훈련된 Keras 모델과 대부분의 OpenCV 코드는 GitHub 사용자 [oarriaga](https://github.com/oarriaga)가 제공했습니다.

### 환경 설정 개선
* 실제 환경 구축 경험을 바탕으로 호환성 문제 해결
* TensorFlow 2.x 및 최신 패키지 버전 지원
* 상세한 설치 가이드 및 문제 해결 방법 제공
