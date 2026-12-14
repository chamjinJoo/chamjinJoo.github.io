# 개인 홈페이지 관리 방법

홈페이지의 About, Publications, Blog Posts, CV는 모두 `index.html` 한 페이지에 있습니다. 상단 메뉴는 해당 섹션으로 스크롤하며, 읽고 있는 섹션을 자동으로 강조합니다. Jekyll, Ruby, npm, 빌드 과정은 필요하지 않습니다.

## 자주 편집할 파일

| 파일 | 수정할 내용 |
| --- | --- |
| `index.html` | 소개, 연락처, 논문, 블로그 글, CV |
| `style.css` | 색상, 글꼴, 간격, 화면 배치 |
| `images/profile.png` | 프로필 사진 (같은 이름의 파일로 교체) |

`about/`, `publications/`, `blog/`, `cv/` 안의 짧은 HTML 파일은 이전 주소로 접속한 사람을 이 페이지의 해당 섹션으로 보내는 용도입니다. 평소에는 수정하지 않아도 됩니다.

호주 국기 그림(`images/flag-australia.svg`)은 [Twemoji](https://github.com/jdecked/twemoji)의 [CC BY 4.0](https://github.com/jdecked/twemoji/blob/main/LICENSE-GRAPHICS) 이모지입니다.

## 블로그 글 추가하기

`index.html`에서 `<section id="blog">`를 찾습니다. `No posts yet.` 문장을 지우고 다음 예시를 `</section>` 앞에 넣으세요. 다음 글을 쓸 때는 `<article>` 블록을 복사해 하나 더 추가합니다.

```html
<article class="blog-post">
  <h3>글 제목</h3>
  <time datetime="2026-12-14">Dec. 14, 2026</time>
  <p>첫 문단을 여기에 작성합니다.</p>
</article>
```

논문은 `index.html`의 Publications 섹션에서 한 번만 수정하면 됩니다.

## 저장하면서 미리보기

1. Windows에서 `preview.bat`를 더블클릭합니다. 터미널에서 `python preview.py`를 실행해도 됩니다.
2. 브라우저가 자동으로 열립니다. 열리지 않으면 터미널에 표시된 주소(보통 `http://127.0.0.1:8000/`)로 접속합니다.
3. `index.html`, `style.css` 또는 프로필 사진을 수정하고 **저장**하면 약 1초 안에 브라우저가 자동 새로고침됩니다.
4. 작업을 마치면 터미널에서 `Ctrl+C`를 누릅니다.

미리보기는 내 컴퓨터에서만 보입니다. 공개 홈페이지는 변경 사항을 `master` 브랜치에 commit하고 push한 뒤에 바뀝니다.
