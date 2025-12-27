# 플래시카드 학습 프로그램

Python으로 제작한 GUI 기반 플래시카드 학습 프로그램입니다.  
문제를 보고 답을 입력한 뒤 다음 문제로 이동하며, 정답 여부를 음성과 메시지로 확인할 수 있습니다.  
모든 문제를 완료하면 학습 결과가 통계 그래프로 자동 표시됩니다.

## 주요 기능
- 카드 형태로 문제 표시
- 다음 문제 이동 시 정답 / 오답 안내 (음성 지원)
- JSON 파일 기반 문제 데이터 관리
- 학습 완료 시 정답·오답 통계 그래프 자동 출력

## 사용 기술
- Python 3.8+
- tkinter, Pillow
- pyttsx3
- matplotlib

## 실행 방법
```bash
pip install pillow pyttsx3 matplotlib
python main.py
