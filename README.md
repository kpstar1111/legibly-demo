# Legibly Demo

Legibly를 사용해 손글씨 사진에서 텍스트를 추출하는 예제입니다.

## 설치 및 실행

이 저장소를 내려받은 뒤, `demo.py`가 있는 폴더에서 PowerShell로 실행합니다. Windows와 Python 3.13에서 확인했습니다.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "legibly[ocr] @ git+https://github.com/hyunjuuseo/oss-teamproject.git@main"
.\.venv\Scripts\python.exe demo.py
```

첫 실행에는 OCR 모델을 내려받기 위해 인터넷 연결이 필요합니다. 인식한 글씨는 터미널에 표시되고, `output` 폴더에 `processed.png`, `result.txt`, `result.json`이 생성됩니다. `[?단어?]`는 신뢰도가 낮은 단어입니다.
