# 개인 홈페이지 관리 방법

홈페이지의 About, Publications, Blog Posts, CV 목록은 모두 `index.html` 한 페이지에 있습니다. 블로그 카드를 누르면 이 사이트의 개별 글 주소로 이동해 공개된 Notion 글을 보여줍니다. 상단 메뉴는 읽고 있는 섹션을 자동으로 강조합니다. Jekyll, Ruby, npm, 빌드 과정은 필요하지 않습니다.

## 자주 편집할 파일

| 파일 | 수정할 내용 |
| --- | --- |
| `index.html` | 소개, 연락처, 논문, 블로그 카드, CV |
| `style.css` | 색상, 글꼴, 간격, 화면 배치 |
| `images/profile.png` | 프로필 사진 (같은 이름의 파일로 교체) |
| `images/blog-rkhs.png` | 첫 Notion 글에서 가져온 블로그 카드 썸네일 |
| `images/rethinking-credit-assignment-figure-1.png` | Publications의 첫 논문 썸네일 (Figure 1) |

`about/`, `publications/`, `blog/`, `cv/` 안의 짧은 HTML 파일은 이전 주소로 접속한 사람을 이 페이지의 해당 섹션으로 보내는 용도입니다. 평소에는 수정하지 않아도 됩니다.

호주 국기 그림(`images/flag-australia.svg`)은 [Twemoji](https://github.com/jdecked/twemoji)의 [CC BY 4.0](https://github.com/jdecked/twemoji/blob/main/LICENSE-GRAPHICS) 이모지입니다.

프로필의 이메일·GitHub·LinkedIn 아이콘은 [Font Awesome Free](https://github.com/FortAwesome/Font-Awesome)의 [CC BY 4.0](https://github.com/FortAwesome/Font-Awesome/blob/6.x/LICENSE.txt) SVG입니다. Google Scholar 아이콘은 [Academicons](https://github.com/jpswalsh/academicons)의 [SIL OFL 1.1](https://github.com/jpswalsh/academicons#license) SVG입니다.

논문 썸네일은 `images/rethinking-credit-assignment-figure-1.png`를 교체하면 바꿀 수 있습니다.
논문을 추가할 때는 `index.html`의 `<article class="publication">` 전체를 복사하고, 새 대표 그림을 `images/`에 저장한 뒤 `<img src>`와 제목 링크를 바꾸면 됩니다.

## Notion 블로그 글 추가하기

1. Notion 글의 `Share → Publish`에서 웹에 게시한 뒤 `Embed this page → Copy this code`를 누릅니다. 공개된 Notion 글의 본문 수정은 사이트에 자동 반영됩니다.
2. `blog/reproducing-kernel-hilbert-space/index.html`을 새 글 주소 폴더에 복사합니다. 제목과 `<iframe>`의 `src`를 새 글의 임베드 코드에 맞게 수정합니다.
3. `index.html`의 `<section id="blog">`에서 기존 `<article class="blog-card">`를 복사해 제목, 링크, 썸네일 경로를 바꿉니다. 썸네일은 `images/` 폴더에 저장합니다.

카드의 제목과 썸네일은 `index.html`에서 직접 수정합니다. Notion의 제목이나 커버를 바꿨다면 카드도 함께 고쳐 주세요. Notion에서 웹에 게시할 때 하위 페이지도 공개될 수 있으므로 게시 설정을 확인하세요.

논문은 `index.html`의 Publications 섹션에서 한 번만 수정하면 됩니다.

## 저장하면서 미리보기

1. Windows에서 `preview.bat`를 더블클릭합니다. 터미널에서 `python preview.py`를 실행해도 됩니다.
2. 브라우저가 자동으로 열립니다. 열리지 않으면 터미널에 표시된 주소(보통 `http://127.0.0.1:8000/`)로 접속합니다.
3. `index.html`, `style.css` 또는 프로필 사진을 수정하고 **저장**하면 약 1초 안에 브라우저가 자동 새로고침됩니다.
4. 작업을 마치면 터미널에서 `Ctrl+C`를 누릅니다.

미리보기는 내 컴퓨터에서만 보입니다. 공개 홈페이지는 변경 사항을 `master` 브랜치에 commit하고 push한 뒤에 바뀝니다.
