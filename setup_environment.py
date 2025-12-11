#!/usr/bin/env python3
"""
감정 인식 프로젝트 환경 설정 및 검증 스크립트
"""

import sys
import subprocess
import importlib.util


def check_python_version():
    """Python 버전 확인"""
    version = sys.version_info
    print(f"현재 Python 버전: {version.major}.{version.minor}.{version.micro}")

    if version.major != 3:
        print("❌ Python 3이 필요합니다.")
        return False

    if version.minor < 8:
        print("❌ Python 3.8 이상이 필요합니다.")
        return False

    if version.minor > 11:
        print("⚠️  Python 3.12+는 일부 패키지 호환성 문제가 있을 수 있습니다.")

    print("✅ Python 버전이 적합합니다.")
    return True


def check_package(package_name, import_name=None):
    """패키지 설치 여부 확인"""
    if import_name is None:
        import_name = package_name

    try:
        importlib.import_module(import_name)
        print(f"✅ {package_name} 설치됨")
        return True
    except ImportError:
        print(f"❌ {package_name} 설치되지 않음")
        return False


def install_requirements():
    """requirements.txt 패키지 설치"""
    try:
        print("📦 패키지 설치 중...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )
        print("✅ 모든 패키지가 설치되었습니다.")
        return True
    except subprocess.CalledProcessError:
        print("❌ 패키지 설치 중 오류가 발생했습니다.")
        return False


def check_camera():
    """카메라 접근 가능 여부 확인"""
    try:
        import cv2

        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ 카메라 접근 가능")
            cap.release()
            return True
        else:
            print("❌ 카메라에 접근할 수 없습니다.")
            return False
    except Exception as e:
        print(f"❌ 카메라 확인 중 오류: {e}")
        return False


def main():
    """메인 환경 검증 함수"""
    print("🔍 감정 인식 프로젝트 환경 검증을 시작합니다...\n")

    # Python 버전 확인
    if not check_python_version():
        return False

    print("\n📦 필수 패키지 확인 중...")

    # 필수 패키지 목록
    required_packages = [
        ("tensorflow", "tensorflow"),
        ("numpy", "numpy"),
        ("opencv-python", "cv2"),
        ("pandas", "pandas"),
        ("scipy", "scipy"),
        ("matplotlib", "matplotlib"),
        ("pillow", "PIL"),
        ("h5py", "h5py"),
    ]

    missing_packages = []
    for package_name, import_name in required_packages:
        if not check_package(package_name, import_name):
            missing_packages.append(package_name)

    # 누락된 패키지가 있으면 설치 시도
    if missing_packages:
        print(f"\n⚠️  누락된 패키지: {', '.join(missing_packages)}")
        response = input("패키지를 자동으로 설치하시겠습니까? (y/n): ")
        if response.lower() == "y":
            if not install_requirements():
                return False
        else:
            print("수동으로 다음 명령어를 실행하세요:")
            print("pip install -r requirements.txt")
            return False

    print("\n📹 카메라 확인 중...")
    check_camera()

    print("\n🎉 환경 설정이 완료되었습니다!")
    print("다음 명령어로 프로젝트를 실행하세요:")
    print("python emotions.py")

    return True


if __name__ == "__main__":
    main()
