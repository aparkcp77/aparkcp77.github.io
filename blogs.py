# (12/26) 블로그 글 모음 쪽(posts.html) — 구글이 새 글을 찾아올 길.
# 네이버 블로그 보통 주소(blog.naver.com/…)는 검색 제외(noindex) 표시가 있고 휴대폰 주소(m.blog…)는 허용이라 m.blog 주소로 건다.
# 목록은 blogposts.json에 쌓이고, make_pages.py를 돌릴 때마다 블로그 RSS의 새 글이 자동으로 들어간다.
import html, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); PATH = os.path.join(D, "blogposts.json")
SKIP = {"224456575287"}  # 계약된 집(601호)
G = [("영종 진아레히", ("진아레히",)), ("운서역 대라수 어썸에듀", ("대라수",)),
     ("다른 단지·신규 분양(영종·김포·인천)", ("모아엘가", "디오션", "디에트르", "비아프", "리버프론트", "포레나", "우미린")),
     ("영종도 상가·사무실·한빛타워", ("상가", "사무실", "한빛타워")),
     ("영종도 토지·단독주택", ("토지", "땅", "단독주택", "부지", "신도")),
     ("영종도 맛집", ("맛집", "식당", "해장국", "횟집", "불백", "소바", "두부", "비빔밥", "냉삼", "정식", "전골")),
     ("세금·대출·제도", ("세금", "종부세", "양도세", "대출", "세액공제", "공시지가", "전세사기", "임대차", "토허제", "안심전세", "주택 공급", "전세가격", "전세매물", "계약 전", "주담대")),
     ("영종도 시세·매물 숫자·동네 소식", ("영종", "운서", "GTX"))]
LOCAL = ("영종", "운서", "운남")
HEALTH = ("예방접종", "주사", "증상", "치매", "독감")

def group(t):
    if any(k in t for k in HEALTH): return None
    for g, ks in G:
        if any(k in t for k in ks):
            if g == "영종도 맛집" and not any(k in t for k in LOCAL): return None
            return g
    return None

def load(rss=()):
    try: old = json.load(open(PATH, encoding="utf-8"))
    except FileNotFoundError: old = []
    by = {x["no"]: x for x in old}
    for t, l, d in rss: by[l.rstrip("/").split("/")[-1]] = {"no": l.rstrip("/").split("/")[-1], "title": t, "date": d}
    out = sorted((x for x in by.values() if x["no"] not in SKIP), key=lambda x: x["no"], reverse=True)
    if out: json.dump(out, open(PATH, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
    return out

def body(posts, tel):
    e = html.escape; by = {}
    for x in posts:
        g = group(x["title"])
        if g: by.setdefault(g, []).append(x)
    n = sum(map(len, by.values()))
    s = (f'<div class="crumb"><a href="./">홈</a> › 블로그 글 모음</div>\n<div class="kind">BLOG</div>\n<h1>영종도 부동산 블로그 글 모음</h1>\n'
         f'<p class="intro">직접 확인하고 쓴 글 {n}편을 주제별로 모았어요. 글마다 쓴 날짜를 적어 두었어요.</p>\n'
         '<p class="note">가격과 매물은 글을 쓴 날 기준이에요. 이미 계약된 집이 있을 수 있으니 전화로 먼저 확인해 주세요.</p>\n')
    for g, _ in [G[0], G[1], G[7], G[2], G[3], G[4], G[6], G[5]]:
        if g in by:
            s += f'<h2>{e(g)}</h2><div class="rel">' + "".join(
                f'<a href="https://m.blog.naver.com/parkcp77/{x["no"]}" target="_blank" rel="noopener">{e(x["title"])}<span>{e(x["date"])}</span></a>' for x in by[g]) + "</div>\n"
    return s + f'<a class="cta" href="tel:{tel}">매물 상담 전화 {tel}</a>', n
