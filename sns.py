# 영상 채널 주소 + 유튜브 부동산 영상 목록 (update_posts.py·make_pages.py가 같이 씀, 12/24)
import json, os, html, urllib.request, xml.etree.ElementTree as ET

D = os.path.dirname(os.path.abspath(__file__))
YT_ID = "UCxTF1lJ99E2dUijtXf0dGDw"
SNS = [  # (이름, 주소) — 구글이 "같은 사무소"로 묶어 보도록 sameAs에도 넣음
    ("유튜브", "https://www.youtube.com/channel/" + YT_ID),
    ("인스타그램", "https://www.instagram.com/nohugangja/"),
    ("틱톡", "https://www.tiktok.com/@nohugangja"),
    ("네이버 클립", "https://clip.naver.com/@parkcp77"),
    ("스레드", "https://www.threads.com/@nohugangja"),
    ("페이스북", "https://www.facebook.com/profile.php?id=61594757487465"),
]
BLOG = "https://blog.naver.com/parkcp77"
SAME_AS = [BLOG] + [u for _, u in SNS]
# 채널엔 맛집·건강 영상도 있어서 부동산 영상만 고름
RE_KW = ("아파트", "전세", "월세", "매매", "분양", "대라수", "진아레히", "모아엘가", "한빛타워",
         "디에트르", "토지", "상가", "오피스텔", "부동산", "시세", "입주", "세금",
         "종부세", "대출", "GTX", "땅값", "전매", "임대차")


def videos():
    """유튜브 RSS(최근 15편)에서 부동산 영상만 골라 videos.json에 쌓아 두고 최신순 목록을 돌려줌."""
    path = os.path.join(D, "videos.json")
    try: old = json.load(open(path, encoding="utf-8"))
    except Exception: old = []
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    try:
        raw = urllib.request.urlopen("https://www.youtube.com/feeds/videos.xml?channel_id=" + YT_ID, timeout=20).read()
        new = []
        for e in ET.fromstring(raw).findall("a:entry", ns):
            t = e.find("a:title", ns).text.strip(); link = e.find("a:link", ns).get("href")
            if not any(k in t for k in RE_KW): continue
            new.append({"id": e.find("yt:videoId", ns).text, "title": t, "link": link,
                        "date": e.find("a:published", ns).text[:10].replace("-", "."), "shorts": "/shorts/" in link})
    except Exception as ex:
        print("유튜브 목록 못 읽음(전에 받은 목록 그대로 씀):", ex); new = []
    by = {}
    for v in new + old:  # 같은 제목은 세로(쇼츠) 하나만
        k = v["title"]
        if k not in by or (v["shorts"] and not by[k]["shorts"]): by[k] = v
    out = sorted(by.values(), key=lambda v: v["date"], reverse=True)[:30]
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return out


def thumb(vid):
    """세로 미리보기(oar2, 1080x1920)를 270x480 webp로 줄여 img/v/에 저장. 실패하면 유튜브 기본 그림 주소."""
    rel = f"img/v/{vid}.webp"; out = os.path.join(D, rel)
    if os.path.exists(out): return rel
    try:
        import io
        from PIL import Image
        raw = urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/oar2.jpg", timeout=20).read()
        im = Image.open(io.BytesIO(raw)).convert("RGB").resize((270, 480), Image.LANCZOS)
        os.makedirs(os.path.dirname(out), exist_ok=True); im.save(out, "WEBP", quality=72, method=6)
        return rel
    except Exception as ex:
        print("세로 미리보기 못 받음:", vid, ex); return f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"


def video_cards(vs):
    e = html.escape
    return "".join(
        f'<a class="vid" href="{e(v["link"])}" target="_blank" rel="noopener"><span class="vth">'
        f'<img src="{e(thumb(v["id"]))}" width="270" height="480" loading="lazy" alt="{e(v["title"])} 영상"></span>'
        f'<b>{e(v["title"])}</b><span class="vd">{e(v["date"])}</span></a>' for v in vs)


def sns_links(cls="sns"):
    return f'<div class="{cls}">' + "".join(
        f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{n}</a>' for n, u in SNS) + "</div>"
