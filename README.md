# 개인 홈페이지 관리 방법

이 홈페이지는 GitHub Pages의 일반 HTML 사이트입니다. Jekyll, Ruby, npm, 빌드 과정이 필요하지 않습니다.

## 자주 편집할 파일

| 파일 | 수정할 내용 |
| --- | --- |
| `index.html` | 자기소개, 연락처, 논문 |
| `cv/index.html` | 학력, 연구 관심사, 논문, 경력, 병역 |
| `blog/index.html` | 블로그 글 목록 |
| `style.css` | 색상, 글꼴, 간격, 화면 배치 |
| `images/profile.png` | 프로필 사진 (같은 이름의 파일로 교체) |

`about/`과 `publications/` 안의 짧은 HTML 파일은 예전에 공유한 주소를 현재 페이지로 보내는 용도입니다. 평소에는 수정하지 않아도 됩니다.

블로그 글을 추가할 때는 `blog/index.html`의 `No posts yet.` 문장을 지우고 글 제목, 날짜, 링크를 넣으면 됩니다. 긴 글의 본문은 `blog/글주소/index.html` 파일로 만들고 목록에서 그 주소로 연결하세요.

## 저장하면서 미리보기

1. Windows에서 `preview.bat`를 더블클릭합니다. 터미널에서 `python preview.py`를 실행해도 됩니다.
2. 브라우저가 자동으로 열립니다. 열리지 않으면 터미널에 표시된 주소(보통 `http://127.0.0.1:8000/`)로 접속합니다.
3. `index.html`, `cv/index.html`, `blog/index.html`, `style.css`를 수정하고 **저장**합니다. 약 1초 안에 브라우저가 자동 새로고침됩니다.
4. 작업을 마치면 터미널에서 `Ctrl+C`를 누릅니다.

이 미리보기는 내 컴퓨터에서만 보입니다. 공개 홈페이지는 GitHub에 push한 뒤에 바뀝니다.

## 공개하기

변경한 파일을 `master` 브랜치에 commit하고 push합니다. GitHub Pages가 저장소 루트의 HTML 파일을 그대로 공개합니다. `.nojekyll`은 이전 Jekyll 처리를 끄는 파일입니다.
