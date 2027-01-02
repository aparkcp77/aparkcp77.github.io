# 단지별 페이지·llms.txt·sitemap.xml 만들기 (12/24). 단지 내용은 아래 PAGES만 고치고 다시 실행.
import json, html, datetime, pathlib
ROOT = pathlib.Path(__file__).parent
BASE = "https://aparkcp77.github.io/"
TODAY = datetime.date.today().isoformat()
TEL = "010-9759-1149"
OFFICE = "풍경채도담부동산"
ADDR = "인천광역시 영종구 쪽빛하늘로 72 한빛타워 1층 105호"

PAGES = [
 dict(slug="jinarehi", name="영종 진아레히", title="분양가·평면·입주 안내", kind="신축 아파트(2027년 5월 입주 예정) · 분양권", img="img/p-jinarehi.jpg",
  alt="영종 진아레히 단지 조감도",
  desc="영종 진아레히(영종하늘도시 A23BL) 547세대 입주 예정 단지 안내. 전매제한 3년, 층별 분양가, 84A·84B·84C 타입, 동별 층수, 주차, 학교, 2027년 5월 입주 예정. 풍경채도담부동산 010-9759-1149",
  intro="영종하늘도시 운남동에 짓는 7개 동 547세대 아파트예요. 전부 전용 84㎡라 타입별 구조 차이와 동·호수를 중심으로 안내해 드려요.",
  rows=[("위치","인천 영종구 운남동 1654-1(영종하늘도시 A23BL)"),("규모","7개 동 547세대 · 지하 1층~지상 최고 24층"),
        ("타입","전용 84A(280세대) · 84B(139세대) · 84C(128세대)"),("입주","2027년 5월 예정"),
        ("전매·거주","당첨자 발표일(2024년 4월 30일)부터 전매제한 3년이라 원칙적으로 2027년 4월 말까지는 분양권을 사고팔 수 없어요. 그 전에 소유권이전등기를 마치면 그때까지예요. 거주의무는 없어요(입주자모집공고 기준)."),("건설","진아건설")],
  points=["전 세대 전용 84㎡ 3가지 타입","동별 최고층 14~24층으로 구성","원칙적으로 2027년 4월 말까지 전매제한, 거래 상담은 제한이 풀린 뒤부터","전매제한이 풀린 뒤 명의변경 절차까지 함께 안내"],
  faq=[("영종 진아레히는 몇 세대인가요?","7개 동 547세대예요(입주자모집공고 기준)."),
       ("영종 진아레히 입주는 언제인가요?","2027년 5월 입주 예정이에요."),
       ("영종 진아레히 타입은 어떻게 되나요?","전부 전용 84㎡이고 84A·84B·84C 세 가지예요.")]),
 dict(slug="daerasu", name="운서역 대라수 어썸에듀", title="동 배치·평면·매매·전세 안내", kind="신축 아파트", img="img/p-daerasu.jpg",
  alt="운서역 대라수 어썸에듀 조감도",
  desc="영종도 운서역 대라수 어썸에듀 매매·전세·월세 상담. 121~125동 배치, 84A·84B·84C 평면, 바로 입주 가능, 인천윤슬초 배정 예정. 풍경채도담부동산 010-9759-1149",
  intro="영종도 운서역 가까이 들어선 신축 아파트예요. 지금 바로 입주할 수 있는 매물을 중심으로 매매·전세·월세를 상담해 드려요.",
  rows=[("위치","인천 영종구 · 운서역 생활권"),("타입","전용 84㎡ 84A(106세대) · 84B(151세대) · 84C(54세대)"),
        ("방 구성","84A·84B 방 3개 + 알파룸, 84C 방 3개 · 욕실 2개"),("입주","2026년 3월 입주 시작 · 바로 입주 가능"),
        ("관리비","약 16만 원(달마다 조금씩 달라짐)"),("학교","인천윤슬초 배정 예정(직선 약 440m), 운서중·영종고 가까움")],
  points=["운서역 생활권 신축 아파트","전세는 융자 없는 현금전세 위주로 안내","발코니 확장비·시스템에어컨은 분양가와 별도(옵션)"],
  faq=[("대라수 어썸에듀는 바로 입주할 수 있나요?","네. 2026년 3월부터 입주가 시작됐고, 지금 나와 있는 매물은 바로 입주 가능한 집 위주예요."),
       ("대라수 어썸에듀 초등학교는 어디로 가나요?","인천윤슬초 배정 예정이에요(직선 약 440m). 정확한 배정은 교육청 공지를 함께 확인해 주세요."),
       ("대라수 어썸에듀 타입은 몇 가지인가요?","전용 84㎡ 84A·84B·84C 세 가지예요. 84A·84B는 알파룸이 있고 84C는 방 3개예요.")]),
 dict(slug="moaelga", name="영종오션파크 모아엘가 그랑데", kind="신축 아파트", img="img/p-moaelga.jpg",
  alt="영종오션파크 모아엘가 그랑데 단지 배치도",
  desc="영종오션파크 모아엘가 그랑데 560세대 매매·전세·월세 상담. 84~135㎡ 타입, 동·호수별 안내. 풍경채도담부동산 010-9759-1149",
  intro="영종도 8개 동 560세대 아파트예요. 84㎡부터 테라스 타입·펜트하우스까지 있어서 동·호수별로 꼼꼼히 비교해 안내해 드려요.",
  rows=[("규모","8개 동(611~618동) 560세대 · 지하 2층~지상 25층"),
        ("타입","84A 252 · 84B 172 · 89 46 · 97A 12 · 97B 6 · 111A 12 · 111B 6 · 114A~D 각 12 · 135 6세대"),
        ("테라스 타입","114A~D는 614·615동 3호 라인"),("펜트하우스","135 타입 6세대(611~613·616동 25층)")],
  points=["84㎡부터 135㎡까지 고를 수 있는 타입 구성","동·호수 배치도로 향과 라인을 같이 설명","영종국민체육센터 가까움(616동 기준 직선 약 360m)"],
  faq=[("모아엘가 그랑데는 몇 세대인가요?","8개 동 560세대예요(입주자모집공고 기준)."),
       ("모아엘가 그랑데 테라스 타입은 어디에 있나요?","114A~D 타입이 614·615동 3호 라인에 있어요."),
       ("모아엘가 그랑데 매물 상담은 어떻게 하나요?","전화 010-9759-1149로 원하시는 동·타입을 말씀해 주시면 맞는 호실을 안내해 드려요.")]),
 dict(slug="hanbit", name="한빛타워", kind="상가 · 오피스텔 · 학원 · 병원", img="img/p-hanbit.jpg",
  alt="영종도 운남동 한빛타워 설계 투시도",
  desc="영종도 운남동 한빛타워 상가·병의원·학원 분양·임대 상담. 지하 3층~지상 10층, 주차 84대, 3면 코너. 풍경채도담부동산 010-9759-1149",
  intro="저희 사무실이 있는 건물이에요. 1층부터 10층까지 층별로 들어올 수 있는 업종이 정해져 있어서, 업종에 맞는 호실을 바로 안내해 드려요.",
  rows=[("주소","인천 영종구 쪽빛하늘로 72(운남동)"),("규모","지하 3층~지상 10층 · 주차 84대 · 3면 코너"),
        ("용도","제1·2종 근린생활시설 + 교육연구시설"),("1~3층","음식점·카페·약국·편의점"),
        ("4~6층","병·의원(치과·내과·소아과·정형외과·피부과 등)"),("7~9층","학원·교육시설"),("10층","뷔페 등 큰 업종")],
  points=["분양·임대 모두 가능(가격은 협의)","1층에 이미 음식점·카페가 영업 중","건물 안 사무실이라 호실을 바로 보여 드릴 수 있어요"],
  faq=[("한빛타워는 분양도 하고 임대도 하나요?","네. 분양과 임대 모두 상담해 드리고, 가격은 호실별로 협의해요."),
       ("한빛타워에 병원이 들어갈 수 있나요?","4~6층이 병·의원 자리예요. 호실별 전용 약 26~35평이에요."),
       ("한빛타워 주차는 몇 대인가요?","주차 84대예요.")]),
 dict(slug="detre", name="인천영종국제도시 대방 디에트르 라메르", title="분양·타입·입주 안내", kind="신규 분양 아파트", img="img/p-detre.jpg",
  alt="영종 디에트르 라메르 모델하우스 단지 모형",
  desc="인천영종국제도시 디에트르 라메르(대방건설) 1,009세대 분양 상담. 최고 49층, 84~113㎡, 2029년 10월 입주 예정. 풍경채도담부동산 010-9759-1149",
  intro="영종도 중산동에 짓는 최고 49층, 1,009세대 신규 분양 아파트예요. 타입별 분양 조건과 납부 일정을 쉽게 정리해 안내해 드려요.",
  rows=[("위치","인천 영종구 중산동 1958-8,9(RC4-1,2BL)"),("규모","6개 동 1,009세대 · 지하 3층~지상 40~49층"),
        ("시공","대방건설"),("타입","84A · 84B · 104A · 104B · 113A · 113B(전용)"),
        ("입주","2029년 10월 예정"),("전매·거주","전매제한 3년 · 거주의무 없음(입주자모집공고 기준)")],
  points=["104·113 중대형 타입 위주로 분양 중","견본주택은 84A·84B·104A·104B","계약금·중도금 조건은 상담 때 공고문으로 같이 확인"],
  faq=[("디에트르 라메르는 몇 층, 몇 세대인가요?","최고 49층, 6개 동 1,009세대예요(입주자모집공고 기준)."),
       ("디에트르 라메르 입주는 언제인가요?","2029년 10월 입주 예정이에요."),
       ("디에트르 라메르는 실거주 의무가 있나요?","입주자모집공고에 거주의무는 적용하지 않는다고 나와 있어요. 전매제한은 3년이에요.")]),
]

KW = {"jinarehi":("진아레히",),"daerasu":("대라수",),"moaelga":("모아엘가",),"hanbit":("한빛타워",),"detre":("디에트르",)}
def rss_posts():
    import urllib.request, xml.etree.ElementTree as ET, email.utils
    try: raw = urllib.request.urlopen("https://rss.blog.naver.com/parkcp77.xml", timeout=20).read()
    except Exception as ex: print("RSS 못 읽음:", ex); return []
    out = []
    for it in ET.fromstring(raw).iter("item"):
        out.append((it.findtext("title").strip(), it.findtext("link").split("?")[0].replace("//blog.naver.com/","//m.blog.naver.com/"),
                    email.utils.parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y.%m.%d")))
    return out
RSS = rss_posts()
import sns  # (12/24) 영상 채널·유튜브 부동산 영상
VIDS = sns.videos()
import listings  # (12/25) 영종도 아파트 매물 숫자 표(listings.html)
LIST = listings.build()

CSS = """:root{--navy:#0b1a30;--gold:#c2a15f;--gold2:#e3cd9a;--ivory:#f7f4ee;--ink:#1a2233;--sub:#6a7384;--line:#e4dfd3}
*{box-sizing:border-box}body{margin:0;font-family:"Noto Sans KR","Malgun Gothic",sans-serif;background:var(--ivory);color:var(--ink);line-height:1.8;word-break:keep-all}
a{color:inherit}.wrap{max-width:860px;margin:0 auto;padding:0 22px}
header{background:var(--navy);border-bottom:1px solid rgba(194,161,95,.4)}header .wrap{display:flex;justify-content:space-between;align-items:center;height:60px}
.logo{color:#fff;text-decoration:none;font-weight:700}.logo i{color:var(--gold);font-style:normal}header a.t{color:var(--gold2);text-decoration:none;font-size:14px}
.crumb{font-size:13px;color:var(--sub);margin:18px 0 4px}.crumb a{text-decoration:none}
h1{font-size:30px;margin:6px 0 4px}.kind{color:var(--gold);font-weight:700;font-size:14px;letter-spacing:.05em}
.intro{font-size:17px}img.ph{width:100%;height:auto;border-radius:10px;margin:14px 0 4px}.cap{font-size:12px;color:var(--sub)}
h2{font-size:21px;margin:34px 0 10px;border-left:4px solid var(--gold);padding-left:10px}
table{width:100%;border-collapse:collapse;background:#fff}th,td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}th{width:28%;background:#f1ece1;font-weight:500}
ul{padding-left:20px}details{background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin:8px 0}summary{font-weight:700;cursor:pointer}
.cta{display:block;text-align:center;background:var(--navy);color:#fff;text-decoration:none;padding:16px;border-radius:10px;font-size:18px;margin:26px 0}
.others a{display:inline-block;margin:4px 6px 4px 0;padding:6px 12px;border:1px solid var(--gold);border-radius:20px;text-decoration:none;font-size:14px}
.rel a{display:block;padding:10px 0;border-bottom:1px solid var(--line);text-decoration:none}.rel span{color:var(--sub);font-size:13px;margin-left:6px}
.vids{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.vid{display:block;text-decoration:none;background:#fff;border:1px solid var(--line)}.vth{display:block;aspect-ratio:9/16;overflow:hidden;background:#000}.vth img{width:100%;height:100%;object-fit:cover;display:block}.vid b{display:block;font-weight:500;font-size:13px;line-height:1.5;padding:8px 8px 2px}.vid .vd{display:block;font-size:11px;color:var(--sub);padding:0 8px 8px}
.sns{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:0 0 10px}.sns a{color:#e3cd9a;text-decoration:none;padding:2px 8px}
.note{font-size:13px;color:var(--sub)}footer{margin-top:40px;background:var(--navy);color:#cfd6e4;font-size:13px;padding:24px 14px;text-align:center;line-height:1.9}
.mhbox{display:block;background:#fff;border:1px solid var(--gold);border-radius:10px;overflow:hidden;text-decoration:none;padding-bottom:14px}.mhbox img{width:100%;height:auto;display:block}.mhbox b,.mhbox span{display:block;padding:10px 16px 0}.mhbox b{font-size:18px}.mhbox span{padding-top:2px;font-size:14px;color:var(--sub)}
""" + listings.CSS

import jinarehi_info  # (12/26) 진아레히 분양가·납부·동별·시설·학교 내용
CSS += jinarehi_info.CSS
PAGES[0]["faq"] += jinarehi_info.FAQ
import daerasu_info  # (12/27) 대라수 동 배치·타입·평면
PAGES[1]["faq"] += daerasu_info.FAQ
import modelhouse  # (12/26) 진아레히 사이버 모델하우스(jinarehi-modelhouse.html)

import blogs  # (12/26) 블로그 글 모음(posts.html)
BLOGS = blogs.load(RSS)
MHNAV = f'<a href="{modelhouse.SLUG}.html">진아레히 사이버 모델하우스</a>'
LISTNAV = MHNAV + ('<a href="listings.html">영종도 아파트 매물 숫자 표</a>' if LIST else "") + '<a href="posts.html">블로그 글 모음</a>'

def page(p):
    e = html.escape
    url = f"{BASE}{p['slug']}.html"
    title = f"{p['name']} {p.get('title', '매매·전세·분양 상담')} | 영종도 {OFFICE}"
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]}
    crumb_ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":OFFICE,"item":BASE},
        {"@type":"ListItem","position":2,"name":p["name"],"item":url}]}
    img = (f'<img class="ph" src="{p["img"].replace('.jpg','.webp')}" alt="{e(p["alt"])}" loading="lazy"><div class="cap">그림은 실제와 다를 수 있어요.</div>'
           if p["img"] else "")
    rows = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k,v in p["rows"])
    pts = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in p["faq"])
    others = "".join(f'<a href="{o["slug"]}.html">{e(o["name"])}</a>' for o in PAGES if o is not p) + LISTNAV
    og = BASE + (p["img"] or "img/og.jpg")
    rel = [x for x in RSS if any(k in x[0] for k in KW.get(p["slug"], ()))][:6]
    relhtml = (f'<h2>{e(p["name"])} 블로그 글</h2><div class="rel">' + "".join(
        f'<a href="{e(l)}" target="_blank" rel="noopener">{e(t)}<span>{d}</span></a>' for t,l,d in rel) + '</div>') if rel else ""
    vv = [v for v in VIDS if any(k in v["title"] for k in KW.get(p["slug"], ()))][:6]
    vidhtml = (f'<h2>{e(p["name"])} 영상</h2><div class="vids">{sns.video_cards(vv)}</div>') if vv else ""
    agent_ld = {"@context":"https://schema.org","@type":"RealEstateAgent","name":OFFICE,"legalName":"풍경채도담공인중개사사무소","telephone":"+82-10-9759-1149",
        "url":BASE,"address":{"@type":"PostalAddress","streetAddress":"쪽빛하늘로 72 한빛타워 1층 105호","addressLocality":"영종구","addressRegion":"인천광역시","addressCountry":"KR"},
        "sameAs":sns.SAME_AS}
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(p['desc'])}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og}"><meta property="og:locale" content="ko_KR"><meta property="og:site_name" content="영종도 분양권 {OFFICE}">
<meta name="theme-color" content="#0b1a30"><link rel="icon" href="favicon.ico" sizes="any"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(faq_ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumb_ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(agent_ld,ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><div class="wrap"><a class="logo" href="./">풍경채<i>도담</i>부동산</a><a class="t" href="tel:{TEL}">☎ {TEL}</a></div></header>
<main class="wrap">
<div class="crumb"><a href="./">홈</a> › {e(p['name'])}</div>
<div class="kind">{e(p['kind'])}</div>
<h1>{e(p['name'])}</h1>
<p class="intro">{e(p['intro'])}</p>{img}
{modelhouse.link_box() if p["slug"] == "jinarehi" else ""}
<h2>{e(p['name'])} 기본 정보</h2><table>{rows}</table>
<p class="note">입주자모집공고·건물 자료·현장 확인 기준이에요. 계약 전에는 최신 서류로 다시 확인해 드려요.</p>
{jinarehi_info.body() if p["slug"] == "jinarehi" else ""}{daerasu_info.body() if p["slug"] == "daerasu" else ""}<h2>상담 때 같이 봐 드리는 것</h2><ul>{pts}</ul>
{listings.box(LIST, p["slug"])}
{relhtml}
{vidhtml}
<h2>자주 묻는 질문</h2>{faqs}
<a class="cta" href="tel:{TEL}">{e(p['name'])} 상담 전화 {TEL}</a>
<h2>다른 단지도 보기</h2><div class="others">{others}</div>
<p>매물 소식은 <a href="https://blog.naver.com/parkcp77">네이버 블로그(blog.naver.com/parkcp77)</a>와 <a href="{sns.SNS[0][1]}">유튜브</a>·<a href="{sns.SNS[1][1]}">인스타그램</a> 영상으로 꾸준히 올리고 있어요.</p>
</main>
<footer>{sns.sns_links()}{OFFICE} (풍경채도담공인중개사사무소) · 대표 박훈(공인중개사)<br>{ADDR}<br>전화 {TEL} · 팩스 0504-228-1149 · parkcp77@naver.com<br>중개업소등록번호 제28110-2026-00009호</footer>
</body></html>"""

def list_page(L):   # 매물 숫자 표 쪽: 단지 쪽의 머리·꼬리를 그대로 쓰고 가운데만 바꿈
    e = html.escape; url = BASE + "listings.html"; T = L["total"]; day = L["date"].replace("-", ".")
    title = f"영종도 아파트 매물 숫자 표({day}) 단지별 매매·전세·월세 | {OFFICE}"
    desc = f"{listings.kday(L)} 기준 영종도 아파트 매물 매매 {T['매매']:,}집·전세 {T['전세']:,}집·월세 {T['월세']:,}집. 단지별 매물 수와 매매 호가를 표로 정리했어요. {OFFICE} {TEL}"
    q = [{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in listings.faq(L)]
    lds = [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":q},
           {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":OFFICE,"item":BASE},{"@type":"ListItem","position":2,"name":"영종도 아파트 매물 숫자 표","item":url}]}]
    t = page(PAGES[0])
    head = f"""<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg">"""
    import re
    def swap(pat, new, t):
        t, n = re.subn(pat, lambda m: new, t, count=1, flags=re.S); assert n == 1, pat
        return t
    t = swap(r'<title>.*?<meta property="og:image" content="[^"]*">', head, t)
    t = swap(r'<script type="application/ld\+json">.*?</script>\n<script type="application/ld\+json">.*?</script>', "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds), t)
    others = "".join(f'<a href="{o["slug"]}.html">{e(o["name"])}</a>' for o in PAGES) + '<a href="posts.html">블로그 글 모음</a>'
    return swap(r'<main class="wrap">.*?</main>', f'<main class="wrap">\n{listings.body(L, TEL)}\n<h2>단지 안내 보기</h2><div class="others">{others}</div>\n</main>', t)

def posts_page():   # 블로그 글 모음 쪽: 단지 쪽의 머리·꼬리를 그대로 씀
    import re
    e = html.escape; url = BASE + "posts.html"; b, n = blogs.body(BLOGS, TEL)
    title = f"영종도 부동산 블로그 글 모음: 진아레히·대라수·시세 | {OFFICE}"
    desc = f"영종 진아레히, 운서역 대라수 어썸에듀, 영종도 아파트 시세·토지·상가·세금 글 {n}편을 주제별로 모았어요. {OFFICE} {TEL}"
    head = f"""<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg">"""
    crumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":OFFICE,"item":BASE},{"@type":"ListItem","position":2,"name":"블로그 글 모음","item":url}]}
    others = "".join(f'<a href="{o["slug"]}.html">{e(o["name"])}</a>' for o in PAGES)
    t = page(PAGES[0])
    for pat, new in [(r'<title>.*?<meta property="og:image" content="[^"]*">', head),
                     (r'<script type="application/ld\+json">.*?</script>\n<script type="application/ld\+json">.*?</script>', f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>'),
                     (r'<main class="wrap">.*?</main>', f'<main class="wrap">\n{b}\n<h2>단지 안내 보기</h2><div class="others">{others}</div>\n</main>')]:
        t, k = re.subn(pat, lambda m: new, t, count=1, flags=re.S); assert k == 1, pat
    return t

def mh_page():   # 사이버 모델하우스 쪽: 단지 쪽의 머리·꼬리를 그대로 씀
    import re
    e = html.escape; M = modelhouse; url = f"{BASE}{M.SLUG}.html"
    title = f"{M.NAME}: 84A·84B·84C 입체로 보기 | {OFFICE}"
    desc = f"영종 진아레히 84A·84B·84C를 입체로 돌려 보고 방 안을 걸어 보세요. 타입 차이와 동·호수별 타입 표, 공식 VR 연결. {OFFICE} {TEL}"
    head = f"""<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/mh-og.jpg">"""
    lds = [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in M.FAQ]},
           {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":OFFICE,"item":BASE},{"@type":"ListItem","position":2,"name":"영종 진아레히","item":BASE+"jinarehi.html"},
            {"@type":"ListItem","position":3,"name":"사이버 모델하우스","item":url}]}]
    others = "".join(f'<a href="{o["slug"]}.html">{e(o["name"])}</a>' for o in PAGES) + LISTNAV.replace(MHNAV, "")
    t = page(PAGES[0])
    for pat, new in [(r'<title>.*?<meta property="og:image" content="[^"]*">', head),
                     (r'<script type="application/ld\+json">.*?</script>\n<script type="application/ld\+json">.*?</script>', "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)),
                     (r'</style>', M.CSS + "</style>" + M.HEAD),
                     (r'<main class="wrap">.*?</main>', f'<main class="wrap">\n{M.body(TEL)}\n<h2>단지 안내 보기</h2><div class="others">{others}</div>\n</main>')]:
        t, k = re.subn(pat, lambda m: new, t, count=1, flags=re.S); assert k == 1, pat
    return t
(ROOT / f"{modelhouse.SLUG}.html").write_text(mh_page(), encoding="utf-8")
for p in PAGES:
    (ROOT / f"{p['slug']}.html").write_text(page(p), encoding="utf-8")
if BLOGS:
    (ROOT / "posts.html").write_text(posts_page(), encoding="utf-8")
if LIST:
    (ROOT / "listings.html").write_text(list_page(LIST), encoding="utf-8")
    # 첫 화면 '단지별 자세히 보기' 아래 한 줄(숫자는 여기서 자동으로 바뀜)
    import re
    T = LIST["total"]; ix = ROOT / "index.html"; h = ix.read_text(encoding="utf-8")
    line = (f'<p id="liststat" style="margin-top:10px;padding:0 22px;text-align:center;font-size:15px"><a href="listings.html">영종도 아파트 매물 숫자 표</a> '
            f'({LIST["date"].replace("-", ".")} 기준 매매 {T["매매"]:,}집 · 전세 {T["전세"]:,}집 · 월세 {T["월세"]:,}집)</p>')
    h, n = re.subn(r'<p id="liststat".*?</p>', lambda m: line, h, count=1, flags=re.S)
    if not n: h, n = re.subn(r'(단지별 자세히 보기:.*?</p>)', lambda m: m[1] + "\n" + line, h, count=1, flags=re.S)
    assert n == 1, "첫 화면에 넣을 자리를 못 찾음"
    with open(ix, "w", encoding="utf-8", newline="\n") as fo: fo.write(h)

urls = [("", "1.0")] + [(f"{p['slug']}.html", "0.9" if p["slug"] in ("jinarehi","daerasu") else "0.7") for p in PAGES] + [(f"{modelhouse.SLUG}.html", "0.9")] + ([("listings.html", "0.8")] if LIST else []) + ([("posts.html", "0.8")] if BLOGS else [])
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u,pr in urls)
    + "</urlset>\n", encoding="utf-8")

llms = [f"# {OFFICE} (풍경채도담공인중개사사무소)", "",
 "> 인천 영종도 운서역·운남동의 공인중개사사무소. 영종 진아레히(입주 예정)와 운서역 대라수 어썸에듀를 중심으로 아파트·분양권 매매·전세·월세, 상가·토지 상담.", "",
 f"- 대표: 박훈(공인중개사) / 중개업소등록번호 제28110-2026-00009호",
 f"- 주소: {ADDR}", f"- 전화: {TEL} / 메일: parkcp77@naver.com",
 "- 상담 시간: 오전 10시~오후 6시, 일요일 휴무(전화로 먼저 연락 주세요)",
 "- 블로그: https://blog.naver.com/parkcp77"] + [f"- {n}: {u}" for n,u in sns.SNS] + ["", "## 단지별 안내"]
llms += [f"- [{p['name']}]({BASE}{p['slug']}.html): {p['desc'].split(' 풍경채도담')[0]}" for p in PAGES]
llms += [f"- [{modelhouse.NAME}]({BASE}{modelhouse.SLUG}.html): 84A·84B·84C를 입체로 돌려 보고 방 안을 걸어 보는 쪽(공식 평면도를 보고 직접 만든 이해용 그림). 타입 차이, 동·호수별 타입 표, 공식 VR 연결"]
if LIST:
    T = LIST["total"]
    llms += ["", "## 매물 숫자", f"- [영종도 아파트 매물 숫자 표]({BASE}listings.html): {listings.kday(LIST)} 기준 매매 {T['매매']:,}집, 전세 {T['전세']:,}집, 월세 {T['월세']:,}집. 단지별 매물 수와 매매 호가(네이버부동산 광고, 같은 집은 하나로 묶음)"]
if BLOGS: llms += ["", "## 블로그 글", f"- [블로그 글 모음]({BASE}posts.html): 영종도 단지·시세·토지·상가·세금 글을 주제별로 모은 목록"]
(ROOT/"llms.txt").write_text("\n".join(llms)+"\n", encoding="utf-8")
# 구글이 sitemap.xml을 못 읽어서 같은 주소의 글자 목록도 같이 만든다(1/2)
(ROOT/"sitemap.txt").write_text("\n".join(__import__("re").findall(r"<loc>([^<]+)</loc>",(ROOT/"sitemap.xml").read_text(encoding="utf-8")))+"\n",encoding="utf-8",newline="\n")
print("만든 페이지", len(PAGES), "개 + sitemap.xml + llms.txt")
