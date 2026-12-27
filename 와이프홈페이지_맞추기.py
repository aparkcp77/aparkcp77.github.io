# -*- coding: utf-8 -*-
"""오빠 홈페이지(aparkcp77.github.io)를 와이프 홈페이지(byunjiyoung.github.io)에 똑같이 복사.
바뀌는 것: 상호·이름·전화(2개)·팩스·메일·등록번호·사이트 주소·네이버 확인표·사진(프로필 없음, 명함은 와이프 것).
쓰는 법: 오빠 사이트를 고친 뒤(make_pages.py → update_posts.py) 이 파일 실행 → 와이프 폴더에서 올리기.
"""
import os, re, shutil, sys
from PIL import Image

ME = os.path.dirname(os.path.abspath(__file__))
WIFE = os.path.join(os.path.dirname(ME), "홈페이지_변지영소장")

# 복사할 것(오빠 전용: guide/·privacy.html·프로그램·명함·프로필 사진은 뺌)
FILES = ["index.html", "jinarehi.html", "jinarehi-modelhouse.html", "daerasu.html", "moaelga.html", "hanbit.html", "detre.html", "listings.html", "posts.html",
         "llms.txt", "sitemap.xml", "robots.txt", "posts.json", "videos.json",
         ".nojekyll", "favicon.ico", "apple-touch-icon.png", "googleff8386e30892cbe9.html"]
SKIP_IMG = {"park.jpg", "park.webp", "card.jpg", "card.webp"}

# 바꿀 글자(위에서부터 차례로)
REPL = [
    ("aparkcp77.github.io", "byunjiyoung.github.io"),
    ("+82-10-9759-1149", "+82-10-2527-8224"),
    ("010-9759-1149", "010-2527-8224"),
    ("+82-504-228-1149", "+82-504-151-0483"),
    ("0504-228-1149", "0504-151-0483"),
    ("parkcp77@naver.com", "jenniferb@naver.com"),
    ("제28110-2026-00009호", "제28110-2025-00024호"),
    ("28110-2026-00009", "28110-2025-00024"),
    ("풍경채<i>도담</i>부동산", "모아<i>도담</i>공인중개사사무소"),
    ("풍경채도담부동산 (풍경채도담공인중개사사무소)", "모아도담공인중개사사무소"),
    ("풍경채도담공인중개사사무소", "모아도담공인중개사사무소"),
    ("영종도 분양권 풍경채도담부동산", "영종도 분양권 모아도담공인중개사사무소"),
    ("풍경채도담부동산이 ", "모아도담공인중개사사무소가 "),   # 조사(받침 없음)
    ("풍경채도담부동산은 ", "모아도담공인중개사사무소는 "),
    ("풍경채도담부동산을 ", "모아도담공인중개사사무소를 "),
    ("풍경채도담부동산과 ", "모아도담공인중개사사무소와 "),
    ("풍경채도담부동산으로", "모아도담공인중개사사무소로"),
    ("풍경채도담부동산", "모아도담공인중개사사무소"),
    ("대표: 박훈(공인중개사)", "소장: 변지영(공인중개사)"),
    ("대표 박훈(공인중개사)", "소장 변지영(공인중개사)"),
    ("박 훈 소장", "변 지 영 소장"),
    ("박훈", "변지영"),
]
NAVER_ME = "d5be2c1ab8e6dd25c2ad812d7f90a3874dfec4ae"
NAVER_WIFE = "b30451b543433206e2007b711bb549c182d86d0e"
TEL2 = "010-6804-0483"


def wife_text(t):
    t = re.sub(r'<!--mine-->.*?<!--/mine-->', '', t, flags=re.S)   # 오빠 쪽에만 넣는 자세한 설명
    for a, b in REPL:
        t = t.replace(a, b)
    t = t.replace(NAVER_ME, NAVER_WIFE)
    t = t.replace("전화 010-2527-8224 · 팩스", f"전화 010-2527-8224 · {TEL2} · 팩스")  # 모든 쪽 꼬리말에 두 번째 전화
    # 검색엔진에 알리는 다른 채널(sameAs)은 블로그만(영상 채널은 오빠 이름의 계정이라 와이프 사무소로 묶지 않음)
    t = re.sub(r'"sameAs":\s*\[[^\]]*\]', '"sameAs": ["https://blog.naver.com/parkcp77"]', t)
    return t


def fix_index(t):
    # 프로필 사진(오빠 얼굴) 빼기
    t = re.sub(r'<img src="img/park\.webp"[^>]*>\n?', "", t)
    # 두 번째 전화 추가(상담 칸·첫 화면 CALL·꼬리말)
    t = t.replace('<i class="li" data-src="icons/call-g.json"></i>010-2527-8224</a>\n',
                  '<i class="li" data-src="icons/call-g.json"></i>010-2527-8224</a>\n'
                  f'<a class="tel" href="tel:{TEL2}"><i class="li" data-src="icons/call-g.json"></i>{TEL2}</a>\n', 1)
    t = t.replace('<span>CALL</span>010-2527-8224</div>', f'<span>CALL</span>010-2527-8224<br>{TEL2}</div>', 1)
    t = t.replace("전화 010-2527-8224 · 팩스", f"전화 010-2527-8224 · {TEL2} · 팩스")
    # 명함: 와이프 명함
    t = re.sub(r'<img src="img/card\.webp" width="\d+" height="\d+"([^>]*)alt="[^"]*"',
               r'<img src="img/card1.webp" width="1258" height="717"\1alt="모아도담공인중개사사무소 변지영 소장 명함"', t)
    return t


def make_og(src, dst):
    from PIL import ImageDraw, ImageFont
    im = Image.open(src).convert("RGB")
    navy = im.getpixel((20, 20))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 595, im.height], fill=navy)
    F = "C:/Windows/Fonts/malgunbd.ttf"
    d.text((60, 160), "모아도담", font=ImageFont.truetype(F, 64), fill="white")
    d.text((60, 238), "공인중개사사무소", font=ImageFont.truetype(F, 46), fill="white")
    d.rectangle([60, 318, 140, 321], fill=(201, 169, 106))
    sub = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 30)
    d.text((60, 345), "영종도 아파트·분양권", font=sub, fill=(227, 205, 154))
    d.text((60, 390), "상가·토지 매매·임대 전문", font=sub, fill=(227, 205, 154))
    d.text((60, 470), "010-2527-8224", font=ImageFont.truetype(F, 62), fill="white")
    im.save(dst, "JPEG", quality=88)


def main():
    if not os.path.isdir(os.path.join(WIFE, ".git")):
        sys.exit("와이프 폴더를 못 찾았어요: " + WIFE)
    for f in FILES:
        src = os.path.join(ME, f)
        if not os.path.exists(src):
            continue
        dst = os.path.join(WIFE, f)
        if f.endswith((".html", ".txt", ".xml", ".json")):
            t = wife_text(open(src, encoding="utf-8").read())
            if f == "index.html":
                t = fix_index(t)
            open(dst, "w", encoding="utf-8", newline="\n").write(t)
        else:
            shutil.copy2(src, dst)
    for d in ("icons", "img", "mh"):
        for root, _, names in os.walk(os.path.join(ME, d)):
            rel = os.path.relpath(root, ME)
            os.makedirs(os.path.join(WIFE, rel), exist_ok=True)
            for n in names:
                if d == "img" and rel == "img" and n in SKIP_IMG:
                    continue
                shutil.copy2(os.path.join(root, n), os.path.join(WIFE, rel, n))
    # 카톡·검색 공유 사진(og.jpg): 오빠 것과 같은 모양, 글자만 와이프 것
    make_og(os.path.join(ME, "img", "og.jpg"), os.path.join(WIFE, "img", "og.jpg"))
    # 와이프 명함 webp(가벼운 사진)
    c1 = os.path.join(WIFE, "img", "card1.jpg")
    if os.path.exists(c1):
        Image.open(c1).convert("RGB").save(os.path.join(WIFE, "img", "card1.webp"), "WEBP", quality=82)
    # 남은 오빠 정보 검사
    bad = re.compile(r"9759|1149|(?<!제일)풍경채|박훈|박 훈|aparkcp77|00009|parkcp77@|" + NAVER_ME)
    left = []
    for root, _, names in os.walk(WIFE):
        if ".git" in root:
            continue
        for n in names:
            if n.endswith((".html", ".txt", ".xml", ".json")) and not root.endswith("icons"):
                p = os.path.join(root, n)
                for i, line in enumerate(open(p, encoding="utf-8", errors="ignore"), 1):
                    for m in bad.finditer(line):
                        left.append(f"{os.path.relpath(p, WIFE)}:{i}: {line[max(0, m.start()-40):m.end()+40].strip()}")
    print("복사 끝:", WIFE)
    print("오빠 정보 남은 곳:", len(left))
    for x in left[:30]:
        print("  ", x)


if __name__ == "__main__":
    main()
