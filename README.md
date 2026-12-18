# 개인 홈페이지 관리 방법

평소에는 `_includes/content/`의 Markdown 파일을 수정합니다. 페이지 배치와 디자인은 `index.html`과 `style.css`에 있고, GitHub Pages가 Markdown을 읽어 게시합니다. `index.html`은 직접 수정할 필요가 거의 없습니다.

| 파일 | 수정할 내용 |
| --- | --- |
| [`profile.md`](_includes/content/profile.md) | 사진 옆 이름과 현재 소속 |
| [`about.md`](_includes/content/about.md) | About 소개 문단 |
| [`education.md`](_includes/content/education.md) | About 아래 학력 |
| [`news.md`](_includes/content/news.md) | 소식과 날짜 |
| [`publications.md`](_includes/content/publications.md) | 논문 제목, 링크, 저자, 학회, 그림 |
| [`blog.md`](_includes/content/blog.md) | 블로그 카드 제목, 링크, 썸네일 |
| [`cv` 저장소](https://github.com/chamjinJoo/cv) | CV 원본 `main.tex`과 PDF 빌드 작업 |

Markdown에서는 `**굵게**`, `[링크 글자](https://example.com)`, `![이미지 설명](/images/example.png)`, `- 목록 항목`처럼 씁니다. 문단 사이에는 빈 줄을 넣습니다. 학력처럼 한 항목 안에서 줄을 바꾸려면 줄 끝에 공백 두 칸을 넣습니다.

## 소식 추가

`news.md`에서 기존 항목을 복사해 글과 날짜를 바꿉니다. 날짜 앞의 빈 줄과 들여쓰기 4칸을 유지하면 날짜가 오른쪽에 표시됩니다.

```md
- 새 소식 내용을 씁니다.

    *(2027.03)*
```

## 논문 추가

그림을 `images/`에 저장한 뒤 `publications.md`의 `>`로 시작하는 묶음을 복사합니다. 이미지 경로, 제목 링크, 저자, 학회 정보를 바꿉니다. `**NeurIPS 2026**{: .venue-neurips}`의 뒤쪽 표시는 학회 색상을 적용하므로 이 학회에만 사용합니다.

## Notion 블로그 글 추가

1. Notion 글을 웹에 게시하고 임베드 URL을 복사합니다.
2. `blog/reproducing-kernel-hilbert-space/index.md`를 새 글 주소의 `blog/새-글-주소/index.md`로 복사합니다. `title`과 `notion_url`만 바꿉니다. 본문은 공개된 Notion에서 수정하면 됩니다.
3. 카드 그림을 `images/`에 저장하고 `blog.md`의 `>` 묶음을 복사해 두 링크, 그림 경로, 제목을 바꿉니다.

## CV 수정

Overleaf에서 CV를 수정한 뒤 **Integrations → GitHub → Push Overleaf changes to GitHub**를 눌러 별도 [`cv` 저장소](https://github.com/chamjinJoo/cv)의 `main` 브랜치에 반영합니다. 그러면 `.github/workflows/build.yml`이 `main.pdf`를 생성하고 GitHub Pages에 게시합니다. 홈페이지의 **View CV (PDF)** 링크는 `https://chamjinjoo.github.io/cv/main.pdf`를 새 탭에서 엽니다. 링크를 바꾸려면 `index.html`의 `id="cv"` 섹션에서 `href`를 수정합니다. 기존 `_includes/content/cv.md`는 참고용이며 홈페이지에는 표시되지 않습니다.

## 저장하면서 미리보기

처음 한 번만 터미널에서 `python -m pip install -r requirements.txt`를 실행합니다. 그다음 Windows에서 `preview.bat`를 더블클릭하거나 `python preview.py`를 실행합니다. Markdown, CSS, 사진을 저장하면 약 1초 안에 브라우저가 새로고침됩니다. 미리보기는 자신의 컴퓨터에서만 보입니다.

변경을 공개하려면 저장소의 `master` 브랜치에 commit하고 push합니다. GitHub Pages가 Markdown을 자동으로 HTML로 바꿉니다. Ruby나 npm은 로컬 미리보기에 필요하지 않습니다.

`about/`, `publications/`, `blog/`, `cv/`의 짧은 이전 주소 안내 파일은 평소 수정하지 않아도 됩니다. `images/profile.png`를 같은 이름으로 교체하면 프로필 사진이 바뀝니다.
