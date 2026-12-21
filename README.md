# 개인 홈페이지 관리 방법

평소에는 `_includes/content/`의 Markdown 파일을 수정합니다. 페이지 배치와 디자인은 `index.html`과 `style.css`에 있고, GitHub Pages가 Markdown을 읽어 게시합니다. `index.html`은 직접 수정할 필요가 거의 없습니다.

| 파일 | 수정할 내용 |
| --- | --- |
| [`profile.md`](_includes/content/profile.md) | About 제목의 이름과 현재 소속 |
| [`about.md`](_includes/content/about.md) | About 소개 문단 |
| [`news.md`](_includes/content/news.md) | 소식과 날짜 |
| [`publications.md`](_includes/content/publications.md) | 논문 제목, 링크, 저자, 학회, 그림 |
| [`blog.md`](_includes/content/blog.md) | 블로그 카드 제목, 링크, 썸네일 |
| `blog/글-주소/content.md` | 블로그 글 본문과 수식, 이미지 |
| [`cv` 저장소](https://github.com/chamjinJoo/cv) | CV 원본 `main.tex`과 PDF 빌드 작업 |

Markdown에서는 `**굵게**`, `[링크 글자](https://example.com)`, `![이미지 설명](/images/example.png)`, `- 목록 항목`처럼 씁니다. 문단 사이에는 빈 줄을 넣습니다.

## 소식 추가

`news.md`에서 기존 항목을 복사해 글과 날짜를 바꿉니다. 날짜 앞의 빈 줄과 들여쓰기 4칸을 유지하면 날짜가 오른쪽에 표시됩니다.

```md
- 새 소식 내용을 씁니다.

    *(2027.03)*
```

## 논문 추가

그림을 `images/`에 저장한 뒤 `publications.md`의 `>`로 시작하는 묶음을 복사합니다. 이미지 경로, 제목 링크, 저자, 학회 정보를 바꿉니다. `**NeurIPS 2026**{: .venue-neurips}`의 뒤쪽 표시는 학회 색상을 적용하므로 이 학회에만 사용합니다.

## 블로그 글 수정과 추가

각 글의 `blog/글-주소/content.md`가 홈페이지에 표시되는 본문입니다. Notion에서 **••• → Export → Markdown & CSV**로 내려받은 Markdown 내용을 이 파일에 붙여넣습니다. `index.md`는 제목과 원본 Notion 링크, `content.md`를 불러오는 설정만 담으므로 평소 수정하지 않아도 됩니다. Notion을 다시 편집했다면 `content.md`에도 새 내용을 붙여넣고 push해야 홈페이지에 반영됩니다.

이미지는 압축파일에서 꺼내 `images/`에 저장한 뒤 `content.md`에서 `![설명](/images/파일명.png)`으로 연결합니다. 수식은 `$...$`와 `$$` 줄을 사용하면 글 페이지에서 표시됩니다.

새 글은 기존 글 폴더의 `index.md`와 `content.md`를 새 `blog/글-주소/` 폴더로 복사하고 제목, Notion 링크, 본문을 바꿉니다. 홈페이지의 카드는 `_includes/content/blog.md`에 추가합니다.

## CV 수정

Overleaf에서 CV를 수정한 뒤 **Integrations → GitHub → Push Overleaf changes to GitHub**를 눌러 별도 [`cv` 저장소](https://github.com/chamjinJoo/cv)의 `main` 브랜치에 반영합니다. 그러면 `.github/workflows/build.yml`이 `main.pdf`를 생성하고 GitHub Pages에 게시합니다. 홈페이지의 **View CV (PDF)** 링크는 `https://chamjinjoo.github.io/cv/main.pdf`를 새 탭에서 엽니다. 링크를 바꾸려면 `index.html`의 `id="cv"` 섹션에서 `href`를 수정합니다. 기존 `_includes/content/cv.md`는 참고용이며 홈페이지에는 표시되지 않습니다.

## 저장하면서 미리보기

처음 한 번만 터미널에서 `python -m pip install -r requirements.txt`를 실행합니다. 그다음 Windows에서 `preview.bat`를 더블클릭하거나 `python preview.py`를 실행합니다. Markdown, CSS, 사진을 저장하면 약 1초 안에 브라우저가 새로고침됩니다. 미리보기는 자신의 컴퓨터에서만 보입니다.

변경을 공개하려면 저장소의 `master` 브랜치에 commit하고 push합니다. GitHub Pages가 Markdown을 자동으로 HTML로 바꿉니다. Ruby나 npm은 로컬 미리보기에 필요하지 않습니다.

`about/`, `publications/`, `blog/`, `cv/`의 짧은 이전 주소 안내 파일은 평소 수정하지 않아도 됩니다. `images/profile.png`를 같은 이름으로 교체하면 프로필 사진이 바뀝니다.
