# 개인 홈페이지 관리 방법

이 홈페이지는 GitHub Pages의 일반 HTML 사이트입니다. Jekyll, Ruby, npm, 빌드 과정이 필요하지 않습니다.

## 자주 편집할 파일

| 파일 | 수정할 내용 |
| --- | --- |
| `index.html` | 자기소개, 연락처, 논문 |
| `cv/index.html` | 학력, 연구 관심사, 논문, 경력, 병역 |
| `blog/index.html` | 블로그 글 목록 |
| `blog/post-template.html` | 새 블로그 글을 만들 때 복사할 양식 |
| `style.css` | 색상, 글꼴, 간격, 화면 배치 |
| `images/profile.png` | 프로필 사진 (같은 이름의 파일로 교체) |

`about/`과 `publications/` 안의 짧은 HTML 파일은 예전에 공유한 주소를 현재 페이지로 보내는 용도입니다. 평소에는 수정하지 않아도 됩니다.

## 블로그 글 만들기

1. `blog/post-template.html`을 복사해 `blog/글주소/index.html`로 저장합니다. 예: `blog/first-post/index.html` → `/blog/first-post/`.
2. 새 파일의 `POST TITLE`, `YYYY-MM-DD`, `MONTH DAY, YEAR`, 설명과 본문을 바꿉니다. 글은 HTML로 작성합니다.
3. `blog/index.html`에서 `No posts yet.`을 지우고, 파일 안에 주석으로 들어 있는 `<article class="blog-list-item">` 예시를 복사해 제목·날짜·링크를 수정합니다. 두 번째 글부터는 목록 항목을 하나씩 추가합니다.
4. `preview.bat`로 `/blog/`와 새 글 주소를 확인한 뒤 commit하고 push합니다.

학회명과 분야 이모지는 홈 `index.html`과 CV `cv/index.html`에서 같은 논문 항목을 함께 수정합니다. 현재 NeurIPS에는 ML 분야를 나타내는 🤖를 사용했습니다.

## 저장하면서 미리보기

1. Windows에서 `preview.bat`를 더블클릭합니다. 터미널에서 `python preview.py`를 실행해도 됩니다.
2. 브라우저가 자동으로 열립니다. 열리지 않으면 터미널에 표시된 주소(보통 `http://127.0.0.1:8000/`)로 접속합니다.
3. `index.html`, `cv/index.html`, `blog/index.html`, `style.css`를 수정하고 **저장**합니다. 약 1초 안에 브라우저가 자동 새로고침됩니다.
4. 작업을 마치면 터미널에서 `Ctrl+C`를 누릅니다.

이 미리보기는 내 컴퓨터에서만 보입니다. 공개 홈페이지는 GitHub에 push한 뒤에 바뀝니다.

## 공개하기

변경한 파일을 `master` 브랜치에 commit하고 push합니다. GitHub Pages가 저장소 루트의 HTML 파일을 그대로 공개합니다. `.nojekyll`은 이전 Jekyll 처리를 끄는 파일입니다.
