# H Image Viewer

[English](README.md) | **한국어**

터치스크린 노트북에서 **휴대폰처럼 손가락으로 사진을 넘겨 보는** Windows용 이미지 뷰어입니다. 좌우로 밀어 사진을 넘기고 두 손가락으로 확대합니다.

![H Image Viewer: 위에는 도구 모음, 아래에는 썸네일이 있는 사진 화면](docs/images/main.png)

## 다운로드

[최신 버전 받기 (Releases)](https://github.com/habyeol2027/h-image-viewer/releases/latest)

- **설치 파일(권장):** `H-Image-Viewer-<버전>-Setup.exe`를 받아 실행하세요. 시작 메뉴와 바탕 화면에 바로 가기를 만들고, Windows **설정 > 앱**에서 제거할 수 있습니다. 관리자 권한 없이 "나만 사용"으로 설치할 수도 있습니다. 이전 버전인 요롱 뷰어(Yolong Viewer)가 설치되어 있으면 새 프로그램으로 바뀌고 설정은 유지됩니다.
- **Zip(설치 없이 사용):** `H-Image-Viewer-<버전>-win64.zip`을 받아 압축을 풀고 `H Image Viewer.exe`를 실행하세요. exe 옆의 `_internal` 폴더가 필요하므로 옮길 때는 항상 폴더 전체를 옮기세요.

한국어, 영어, 독일어, 스페인어, 프랑스어, 몽골어, 러시아어, 일본어, 중국어(간체, 번체)를 지원합니다. 설치할 때 고른 언어로 시작하며(zip 버전은 Windows 언어를 따르고, 지원하지 않는 언어면 영어), 오른쪽 클릭 > **설정 > 언어**에서 언제든지 바꿀 수 있습니다.

> **"Windows의 PC 보호" 화면이 나오면**
> 아직 코드 서명이 없어서 처음 실행할 때 SmartScreen이 경고할 수 있습니다.
> **추가 정보 > 실행**을 누르거나, 받은 파일을 오른쪽 클릭 > **속성** > **차단 해제**를 선택하세요.

## 조작 방법

![메뉴: 오른쪽 클릭 또는 길게 누르기](docs/images/menu.ko.png)

도구 모음에는 기호만 있습니다: <img src="docs/images/icons/open.svg" width="22" align="absmiddle" alt="열기"> 열기, <img src="docs/images/icons/print.svg" width="22" align="absmiddle" alt="인쇄"> 인쇄, <img src="docs/images/icons/delete.svg" width="22" align="absmiddle" alt="삭제"> 삭제, <img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="왼쪽으로 회전"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="오른쪽으로 회전"> 회전, <img src="docs/images/icons/fit.svg" width="22" align="absmiddle" alt="화면에 맞추기"> 화면에 맞추기, <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="폭 맞추기"> 폭 맞추기, <img src="docs/images/icons/thumbnails.svg" width="22" align="absmiddle" alt="썸네일"> 썸네일, <img src="docs/images/icons/two-pages.svg" width="22" align="absmiddle" alt="2장씩 보기"> 2장씩 보기, <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="글자 인식"> 글자 인식, <img src="docs/images/icons/about.svg" width="22" align="absmiddle" alt="정보"> 정보, 그리고 오른쪽 끝의 <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="전체 화면"> 전체 화면. 버튼 위에 마우스를 올려 두면 설명이 나옵니다. 가장 작은 창(500 × 400)에서도 모든 버튼이 보이며, 창이 좁으면 <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="전체 화면"> 옆의 사진 번호와 확대 비율을 숨깁니다.

| 기능 | 터치 | 마우스 / 키보드 |
|---|---|---|
| 다음 / 이전 사진 (밀거나 끌 때만 미끄러지듯 넘어가고, 키, 화살표 버튼, 휠은 바로 바뀝니다) | 좌우로 밀기 (폭의 20% 이상 또는 빠르게 튕기기) | 좌우로 끌기, ← →, PgUp/PgDn, Space/Backspace, 화살표 버튼, 마우스 옆면의 뒤로 / 앞으로 버튼 |
| 탭해서 다음 / 이전 사진 (확대한 상태 제외. **설정 > 탭해서 넘기기**에서 끄기, 화면 왼쪽/오른쪽(기본), 사진 누르기 중 선택) | 왼쪽/오른쪽: 화면 오른쪽 1/3을 누르면 다음, 왼쪽 1/3을 누르면 이전. 사진 누르기: 사진의 아무 곳이나 누르면 다음 사진(이때 두 번 눌러 확대는 안 됨) | 같은 곳을 클릭 |
| 확대 / 축소 | 두 손가락으로 벌리기 / 오므리기 | 마우스 휠(또는 Ctrl+휠, 아래 참고), 터치패드 핀치, + / - |
| 마우스 휠로 확대 대신 사진 넘기기 | | 오른쪽 클릭 > 설정 > 마우스 휠 > 이전 / 다음 사진 |
| 확대한 사진 안에서 이동 | 한 손가락으로 끌기 | 끌기 |
| 확대 ↔ 화면에 맞추기 | 두 번 누르기 (탭해서 넘기기를 켰으면 가운데 1/3이나 사진 바깥) | 두 번 클릭(위와 같음), 0 (맞추기) |
| 폭 맞추기 (사진을 창의 폭에 맞춰 위쪽부터 표시. 긴 스캔 문서나 웹툰에 좋습니다). 다음 사진과 창 크기를 바꿀 때도 유지됩니다. 위아래로 끌거나 휠로 스크롤하고(Ctrl+휠은 확대), 옆으로 밀면 다음 사진입니다. <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="폭 맞추기">를 다시 누르거나 <img src="docs/images/icons/fit.svg" width="22" align="absmiddle" alt="화면에 맞추기"> 또는 확대/축소를 하면 꺼집니다 | <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="폭 맞추기">, 위아래로 끌기, 옆으로 밀기 | W, 마우스 휠 |
| 작은 사진: 원래 크기로 보기 또는 화면에 맞게 확대 | 메뉴 > 설정 > 작은 사진 | 오른쪽 클릭 > 설정 > 작은 사진 |
| 오른쪽 / 왼쪽으로 90° 회전 (화면에서만. **설정 > 회전하면 바로 파일에 저장**을 켜면 파일에도 저장) | 도구 모음의 <img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="왼쪽으로 회전"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="오른쪽으로 회전">, 메뉴 > 왼쪽으로 / 오른쪽으로 90° 회전 | R (오른쪽), L 또는 Shift+R (왼쪽) |
| 회전한 상태로 파일에 저장 (JPEG: 무손실, EXIF 방향만 변경. PNG / BMP: 다시 저장) | 메뉴 > 회전한 상태로 저장 | 오른쪽 클릭 > 회전한 상태로 저장 |
| 전체 화면 | 도구 모음 오른쪽 끝의 <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="전체 화면">. 전체 화면에서 한 번 누르면(탭해서 넘기기를 켰으면 가운데 1/3이나 사진 바깥) 도구 모음이 보이거나 숨습니다. 끝내기: 오른쪽 위의 ✕(화면을 건드리면 몇 초 동안 보임) 또는 길게 누르기 > 전체 화면 끝내기 | F11 / F, 끝내기는 Esc |
| 썸네일 줄 | <img src="docs/images/icons/thumbnails.svg" width="22" align="absmiddle" alt="썸네일">, 손가락으로 줄을 밀어 스크롤 | T |
| 배경: 어두운 회색, 검정, 회색, 흰색, 투명한 이미지 아래의 체크무늬 | 메뉴 > 설정 > 배경색 | 오른쪽 클릭 > 설정 > 배경색 |
| 첫 / 마지막 사진 | | Home / End |
| 이름, 수정한 날짜, 촬영 날짜(EXIF), 파일 크기로 정렬 (오름차순 / 내림차순) | 메뉴 > 설정 > 정렬 | 오른쪽 클릭 > 설정 > 정렬 |
| 마지막 사진에서 첫 사진으로 (반대도) | 메뉴에서 **설정 > 맨 처음/마지막으로 이어서 넘기기**를 켜고 평소처럼 밀기 | 평소처럼 ← → |
| 펼친 책처럼 2장씩 보기 (스캔한 책. 기본은 꺼짐. 첫 장을 표지로 따로 둘 수 있음. 2장씩 보는 동안에는 회전, 이름 바꾸기, 삭제를 할 수 없음) | <img src="docs/images/icons/two-pages.svg" width="22" align="absmiddle" alt="2장씩 보기"> (메뉴 > 설정 > 2장씩 보기에서 마지막에 고른 방식을 켬) | D, 또는 오른쪽 클릭 > 설정 > 2장씩 보기 |
| 사진 위에 파일 이름과 촬영 정보 표시 (날짜, 카메라, 노출, 조리개, ISO, 초점 거리. 기본은 꺼짐) | 메뉴 > 설정 > 사진 위에 파일 이름과 촬영 정보 표시 | 오른쪽 클릭 > 설정 > 같은 메뉴 |
| 하위 폴더의 사진도 함께 보기 (기본은 꺼짐. 숨김 폴더와 시스템 폴더는 건너뛰고, 오래 걸리면 취소할 수 있음) | 메뉴 > 설정 > 하위 폴더의 사진도 함께 보기 | 오른쪽 클릭 > 설정 > 같은 메뉴 |
| 새 창 대신 열려 있는 창에서 사진 열기 (기본은 꺼짐) | 메뉴 > 설정 > 열려 있는 창에서 사진 열기 | 오른쪽 클릭 > 설정 > 같은 메뉴 |
| 파일 이름 바꾸기 | 메뉴 > 이름 바꾸기 | F2 |
| 클립보드로 복사 (회전을 포함해 보이는 대로) | 메뉴 > 클립보드로 복사 | Ctrl+C |
| 탐색기에서 파일 위치 열기 | 메뉴 > 탐색기에서 파일 위치 열기 | Ctrl+E |
| 바탕 화면 배경으로 설정 (보이는 대로, 모든 형식) | 메뉴 > 바탕 화면 배경으로 설정 | 오른쪽 클릭 > 바탕 화면 배경으로 설정 |
| 인쇄 (회전을 포함해 보이는 대로, 용지에 맞춤) | <img src="docs/images/icons/print.svg" width="22" align="absmiddle" alt="인쇄"> | Ctrl+P |
| 삭제 (휴지통으로 보냄. 메뉴에서 **설정 > 삭제 시 확인 묻기**를 끄면 묻지 않음) | <img src="docs/images/icons/delete.svg" width="22" align="absmiddle" alt="삭제"> | Delete, 그다음 Enter |
| 프로그램 정보 | <img src="docs/images/icons/about.svg" width="22" align="absmiddle" alt="정보"> | F1 |
| 슬라이드 쇼 (전체 화면, 화면이 꺼지지 않음. 간격, 순서대로 / 랜덤하게, 반복, 밀기 / 페이드 전환은 메뉴에서 선택) | 메뉴 > 슬라이드 쇼 | F5, 중지는 Esc |
| 파일 정보 / EXIF (카메라, 노출, GPS 등. 보고 있는 사진을 따라감) | 메뉴 > 파일 정보 / EXIF | I |
| 사진 속 글자 복사 (OCR, [글자 인식](#글자-인식-ocr) 참고) | <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="글자 인식"> > 글자 인식 (OCR), 또는 메뉴 > 글자 인식 (OCR) | O |
| 사진 일부의 글자 복사: 상자를 그려 고르기 | <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="글자 인식"> > 영역을 골라 글자 인식, 또는 메뉴의 같은 항목을 고른 뒤 손가락으로 끌기 | Shift+O를 누른 뒤 마우스로 끌기 (취소: Esc 또는 오른쪽 클릭) |
| 인식할 글자의 언어 | 메뉴 > 설정 > 글자 인식 언어 | 오른쪽 클릭 > 설정 > 글자 인식 언어 |
| 메뉴 (열기, 슬라이드 쇼, 파일 정보, 복사, 글자 인식, 회전, 인쇄, 이름 바꾸기, 삭제, 설정, 정보) | 동그라미가 보일 때까지 누르고 있다가 손가락 떼기 | 오른쪽 클릭 |

사진을 확대한 동안에는 밀어도 사진이 바뀌지 않고 사진 안에서 움직입니다. 두 번 눌러 화면에 맞춘 다음 밀어 넘기세요.

## 글자 인식 (OCR)

![사진에서 인식한 글자를 복사할 수 있는 창](docs/images/ocr.ko.png)

사진, 화면 캡처, 스캔한 문서에 있는 글자를 읽어 복사할 수 있습니다. 인쇄된 글자와 화면 글자(문서, 슬라이드, 캡처)용이며 손글씨는 인식하지 못합니다.

- **사진 전체:** <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="글자 인식"> > **글자 인식 (OCR)** 또는 **O**. 2장씩 보기에서는 두 쪽을 모두 읽습니다.
- **사진 일부:** <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="글자 인식"> > **영역을 골라 글자 인식** 또는 **Shift+O**를 누른 뒤 손가락이나 마우스로 글자 위에 상자를 그리세요. 한 번 누르기, Esc, 오른쪽 클릭으로 취소합니다. 작은 글자는 먼저 확대하면 정확하게 고를 수 있습니다.
- 글자는 별도의 창에 나타납니다. 읽는 동안에도 뷰어를 계속 쓸 수 있고, 창을 닫으면 읽기를 멈춥니다. 틀린 곳을 고친 뒤 **복사**를 누르면 고른 글자를, 고른 글자가 없으면 전체를 복사합니다.
- **PDF 페이지:** 글자가 들어 있는 페이지(컴퓨터로 만든 PDF)는 그 글자를 그대로 써서 정확하고 바로 나옵니다. 글자가 없는 스캔 페이지만 인식합니다. 영역을 고르면 상자 안에 들어 있는 글자를 가져옵니다.
- **언어:** 한국어, 영어, 독일어, 스페인어, 프랑스어, 몽골어, 러시아어, 일본어, 중국어 간체와 번체. **설정 > 글자 인식 언어**에서 고르며 영어는 항상 함께 읽습니다. 기본값인 **자동**은 프로그램 언어를 씁니다.
- **인식 엔진:** Windows에 있는 언어(Windows 언어와 **Windows 설정 > 시간 및 언어 > 언어 및 지역**에서 추가한 언어)는 Windows 10/11에 내장된 글자 인식으로 읽습니다. 빠르고 화면, 작은 글자, 사진으로 찍은 문서에 강합니다. 다른 언어와 Windows에 없는 몽골어는 함께 들어 있는 [Tesseract](https://github.com/tesseract-ocr/tesseract)로 읽습니다. Tesseract가 영어 외의 언어를 처음 쓸 때는 데이터(1~4 MB, 공식 [tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast) 저장소, 사용 전 검사)를 `%LOCALAPPDATA%\H Image Viewer\tessdata`에 내려받을지 묻습니다. 그 뒤로는 인터넷 없이 동작합니다.
- **행과 단:** 나란히 있는 줄(영수증, 표, 휴대폰 화면)은 한 줄로 합치고 멀리 떨어진 부분 사이에는 탭을 넣습니다. 여러 단으로 된 문서는 Windows에서는 한 단씩 차례로 읽습니다. Tesseract에서는 나란한 줄이 합쳐지므로 **영역을 골라 글자 인식**으로 한 단씩 고르세요.
- 돌린 사진(<img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="왼쪽으로 회전"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="오른쪽으로 회전">)은 보이는 대로 읽습니다. 화면 캡처처럼 작은 그림은 확대해서 읽으므로 작은 글자도 더 잘 인식합니다.

인식은 PC 안에서 이루어지며 사진과 글자를 어디에도 보내지 않습니다(위의 언어 데이터를 내려받을 때만 인터넷을 씁니다).

## 지원 형식

| 종류 | 형식 |
|---|---|
| 일반 이미지 | jpg, jpeg, png, bmp, tif/tiff, ico |
| 휴대폰 사진 | **HEIC / HEIF** (아이폰, 갤럭시), **AVIF** |
| 움직이는 이미지 | **GIF, WebP** (움직임 재생) |
| 카메라 RAW | CR2, CR3, NEF, NRW, ARW, DNG, ORF, RW2, RAF, PEF, SRW 등 |
| 포토샵 | PSD (8비트 RGB / CMYK / 회색조) |
| PDF | **PDF** (각 쪽을 사진처럼 표시: 밀어 넘기기, 확대, 썸네일, 2장씩 보기) |

- 사진의 EXIF 방향을 따릅니다.
- RAW 파일은 카메라가 파일에 넣어 둔 JPEG 미리 보기를 표시합니다. 빠르고 보기에 충분하지만, 일부 오래된 카메라는 작은 미리 보기만 넣습니다.
- PSD 파일은 모든 레이어를 합친 이미지를 표시합니다. 포토샵에서 **호환성 최대화**를 끄고 저장한 파일은 빈 이미지로 보일 수 있고, 16/32비트 PSD와 PSB 파일은 열 수 없습니다.
- 아주 큰 움직이는 이미지(모든 프레임을 합쳐 400 MB 초과)는 첫 프레임만 표시합니다.
- PDF를 열면 폴더의 사진 대신 PDF의 쪽이 목록에 나옵니다. 쪽은 그림으로 표시하므로 글자를 선택하거나 검색할 수 없고(이때는 Edge 같은 PDF 프로그램을 쓰세요), 암호가 걸린 PDF는 열 수 없습니다. 화면에서 돌리고 보이는 대로 복사하거나 인쇄할 수 있지만, 삭제하거나 이름을 바꿀 수는 없습니다.

## 두 번 클릭해서 이 뷰어로 열기

설치 파일로 설치했다면 사진을 오른쪽 클릭 > **연결 프로그램**에 H Image Viewer가 나옵니다.
기본 앱으로 하려면 **다른 앱 선택** > **H Image Viewer** > **항상**을 고르거나,
Windows **설정 > 앱 > 기본 앱 > H Image Viewer**에서 파일 형식마다 고르세요.

zip 버전은 **다른 앱 선택** > **PC에서 앱 선택** > `H Image Viewer.exe`를 고르세요.
파일 형식(jpg, png 등)마다 한 번씩 해야 합니다.

## 소스에서 실행

```powershell
pip install -r requirements.txt
python h_image_viewer.py "C:\Photos\IMG_0001.jpg"
```

`pip install -r requirements.txt`는 Windows 글자 인식에 필요한 `winrt` 패키지도 설치합니다. `python tools\get_tesseract.py`는 Tesseract를 `h_image_viewer.py` 옆의 `tesseract` 폴더에 넣습니다([7-Zip](https://www.7-zip.org/) 필요). UB Mannheim의 Windows 빌드를 받아 `tesseract.exe`와 여기에 필요한 DLL만 남기고, 영어 [tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast) 데이터를 받습니다(모두 25 MB). 이미 설치된 Tesseract(예: `winget install UB-Mannheim.TesseractOCR`)를 쓰거나 환경 변수 `HIMAGEVIEWER_TESSERACT`에 `tesseract.exe`의 위치를 넣어도 됩니다. 이 폴더는 Git에 없습니다. `HIMAGEVIEWER_NO_WINOCR=1`로 하면 모든 언어에 Tesseract를 씁니다(시험용).

`run.bat`은 콘솔 창 없이 실행합니다. 환경 변수 `HIMAGEVIEWER_LANG`을 `ko`, `en`, `de`, `es`, `fr`, `mn`, `ru`, `ja`, `zh-hans`, `zh-hant` 중 하나로 정하면 그 언어로 시작합니다(메뉴 설정보다 우선). 한국어와 영어 문구는 `h_image_viewer.py`, 다른 언어는 `i18n.py`에 있습니다.

## 빌드

```powershell
pip install pyinstaller
build_exe.bat
```

결과: `dist\H Image Viewer\H Image Viewer.exe` (폴더 전체를 배포)

`build_exe.bat`은 먼저 `tools\get_tesseract.py`를 실행하므로([7-Zip](https://www.7-zip.org/) 필요. MinGW binutils의 `strip`이 있으면 디버그 정보를 지워 DLL이 약 95 MB 작아집니다) exe에 글자 인식이 `_internal\tesseract`로 들어갑니다.

설치 파일은 [Inno Setup 6](https://jrsoftware.org/isinfo.php)으로 만듭니다(`winget install JRSoftware.InnoSetup`).

```powershell
build_installer.bat
```

결과: `dist\H-Image-Viewer-<버전>-Setup.exe` (버전은 `h_image_viewer.py`의 `__version__`)

`v1.0.0` 같은 태그를 GitHub에 올리면 GitHub Actions가 모두 빌드해 설치 파일과 zip을 새 릴리스에 첨부합니다.

아이콘은 `python tools\make_icon.py`로 만듭니다. 테스트: `python -m unittest discover tests`

## 라이선스

- H Image Viewer: [MIT License](LICENSE) © 2026 Habyeol
- Qt / PySide6: GNU LGPL v3 (프로그램 폴더의 Qt 라이브러리를 교체할 수 있습니다)
- Tesseract OCR과 언어 데이터: Apache License 2.0 (사용하는 라이브러리: [licenses/Tesseract-LICENSES_bundled.txt](licenses/Tesseract-LICENSES_bundled.txt))
- PyWinRT (Windows 글자 인식용): MIT
- 그 밖의 구성 요소: [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt)
