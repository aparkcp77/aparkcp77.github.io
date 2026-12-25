# 영종도 아파트 매물 숫자 표 자료 (12/25). 매물검색\결과 의 가장 새 '매매·전세·월세' json 3개를 세어 listings.json으로 줄임.
# 숫자 새로 세기(매물검색 폴더에서 3번): node search.js --type 아파트 --trade 매매 --limit 1   (전세, 월세도)
#   → python make_pages.py → python update_posts.py(와이프 것도 자동) → 올리기는 사용자가 "올려" 할 때
# 중개사 이름·전화·광고 번호는 홈페이지로 옮기지 않음(개수와 호가만).
import json, re, glob, html, datetime, statistics, collections, pathlib
ROOT = pathlib.Path(__file__).parent
SRC = ROOT.parent / "매물검색" / "결과"
OUT = ROOT / "listings.json"
TR = ("매매", "전세", "월세")
MAIN = {"운서역대라수어썸에듀": ("daerasu", "운서역 대라수 어썸에듀"), "영종오션파크모아엘가그랑데": ("moaelga", "영종오션파크 모아엘가 그랑데")}
MIN_N = 5   # 이보다 적으면 가운데 값을 적지 않음(몇 집으로는 대표값이 안 됨)

def band(x):   # 전용면적 묶음: 83~85㎡대는 흔히 부르는 84㎡로
    a = x["exclusiveSpace"]
    return 84 if 83 <= a < 86 else int(a)

def price(rows):
    v = [r["sortPrice"] for r in rows]
    return dict(n=len(v), lo=min(v), hi=max(v), mid=statistics.median(v) if len(v) >= MIN_N else None) if v else None

def main_band(rows):   # 매물이 가장 많은 면적
    if not rows: return None
    b, _ = max(collections.Counter(map(band, rows)).items(), key=lambda t: (t[1], t[0]))
    return dict(area=b, **price([r for r in rows if band(r) == b]))

def build():
    """자료가 있으면 새로 세고, 없는 PC에서는 저장된 listings.json을 씀."""
    days = collections.defaultdict(dict)
    for f in sorted(glob.glob(str(SRC / "*_아파트_*.json"))):
        m = re.search(r"(\d{8})_(\d{4})_아파트_(매매|전세|월세)\.json$", f)
        if not m: continue
        d = json.load(open(f, encoding="utf-8"))
        # 영종 전체를 센 것만(단지·동·가격 조건을 건 검색은 뺌)
        if d["meta"]["conditionText"] != f"종류 아파트 / 거래 {m[3]} / 지역 영종 전체": continue
        if len(d["rows"]) != d["meta"]["serverTotal"]: continue
        days[m[1]][m[3]] = d["rows"]
    full = [k for k, v in days.items() if len(v) == 3]
    if not full: return json.load(open(OUT, encoding="utf-8")) if OUT.exists() else None
    day = max(full); D = days[day]
    names = collections.defaultdict(lambda: {t: [] for t in TR})
    for t in TR:
        for r in D[t]: names[(r["sector"], r["complexName"])][t].append(r)
    cs = [dict(dong=s, name=n, count={t: len(g[t]) for t in TR}, sale=main_band(g["매매"]), jeonse=main_band(g["전세"])) for (s, n), g in names.items()]
    cs.sort(key=lambda c: (-c["count"]["매매"], -sum(c["count"].values()), c["name"]))
    out = dict(date=f"{day[:4]}-{day[4:6]}-{day[6:]}", total={t: len(D[t]) for t in TR}, complexes=cs)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out

def won(v):
    v = round(v / 10000); a, b = divmod(v, 10000)
    return (f"{a}억" + (f" {b:,}만" if b else "")) if a else f"{b:,}만"
def rng(p): return won(p["lo"]) if p["lo"] == p["hi"] else f'{won(p["lo"])}~{won(p["hi"])}'
def kday(L): y, m, d = L["date"].split("-"); return f"{y}년 {int(m)}월 {int(d)}일"
def label(c): return MAIN[c["name"]][1] if c["name"] in MAIN else c["name"]

NOTE = ("네이버부동산에 올라온 아파트 광고를 센 숫자예요. 여러 중개사가 함께 올린 같은 집은 하나로 묶었지만, 묶이지 않은 집은 따로 세었을 수 있어요. "
        "가격은 집주인이 부르는 값(호가)이라 실제 거래된 가격과 달라요.")

def box(L, slug):   # 단지 쪽에 넣는 칸
    c = next((c for c in L["complexes"] if MAIN.get(c["name"], ("",))[0] == slug), None) if L else None
    if not c: return ""
    n = c["count"]; tr = ""
    for t, k in (("매매", "sale"), ("전세", "jeonse")):
        p = c[k]
        if not p: tr += f"<tr><th>{t}</th><td>0집</td></tr>"; continue
        mid = f' · 가운데 값 {won(p["mid"])} 원' if p["mid"] else ""
        tr += f'<tr><th>{t}</th><td><b>{n[t]}집</b><br><span class="note">전용 {p["area"]}㎡ {p["n"]}집 호가 {rng(p)} 원{mid}</span></td></tr>'
    tr += f'<tr><th>월세</th><td><b>{n["월세"]}집</b></td></tr>'
    return (f'<h2>나와 있는 매물 수</h2><p class="note">{kday(L)} 기준</p><table>{tr}</table>'
            f'<p class="note">{NOTE}</p><p><a href="listings.html">영종도 아파트 단지별 매물 숫자 표 보기 ›</a></p>')

def faq(L):
    T = L["total"]; top = L["complexes"][0]; j = max(L["complexes"], key=lambda c: c["count"]["전세"]); d = kday(L)
    return [("영종도 아파트 매물은 몇 집인가요?", f'{d} 기준 매매 {T["매매"]:,}집, 전세 {T["전세"]:,}집, 월세 {T["월세"]:,}집이에요(네이버부동산 광고, 같은 집은 하나로 묶음).'),
            ("영종도에서 매매 매물이 가장 많은 단지는 어디인가요?", f'{d} 기준 {label(top)}이고 {top["count"]["매매"]}집이 나와 있어요.'),
            ("영종도에서 전세 매물이 가장 많은 단지는 어디인가요?", f'{d} 기준 {label(j)}이고 {j["count"]["전세"]}집이에요. 영종도 아파트 전세 {T["전세"]}집의 약 {j["count"]["전세"]/T["전세"]*100:.0f}%예요.')]

def body(L, tel):
    e = html.escape; T = L["total"]
    dongs = collections.defaultdict(list)
    for c in L["complexes"]: dongs[c["dong"]].append(c)
    order = sorted(dongs, key=lambda d: -sum(sum(c["count"].values()) for c in dongs[d]))
    s = {d: {t: sum(c["count"][t] for c in dongs[d]) for t in TR} for d in order}
    sumrows = "".join(f'<tr><th>{d}</th>' + "".join(f"<td>{s[d][t]:,}</td>" for t in TR) + "</tr>" for d in order)
    out = (f'<div class="crumb"><a href="./">홈</a> › 매물 숫자 표</div><div class="kind">{kday(L)} 기준</div><h1>영종도 아파트 매물 숫자 표</h1>'
           f'<p class="intro">영종도 아파트 매물은 매매 <b>{T["매매"]:,}집</b>, 전세 <b>{T["전세"]:,}집</b>, 월세 <b>{T["월세"]:,}집</b>이에요. 단지마다 몇 집이 나와 있는지 직접 세어 정리했어요.</p>'
           f'<p class="note">{NOTE} 오피스텔·빌라와 입주 전 분양권(영종 진아레히 등)은 이 표에 없어요.</p>'
           f'<h2>동네별 매물 수</h2><table class="num"><thead><tr><th>동네</th><th>매매</th><th>전세</th><th>월세</th></tr></thead><tbody>{sumrows}'
           f'<tr class="sum"><th>합계</th>' + "".join(f"<td>{T[t]:,}</td>" for t in TR) + "</tr></tbody></table>")
    out += (f'<h2>표 읽는 법</h2><ul><li>매매 호가는 그 단지에서 매물이 가장 많은 면적만 적었어요.</li><li><b>굵은 숫자</b>는 가격 순서로 세웠을 때 한가운데 값이에요. {MIN_N}집이 안 되면 적지 않았어요.</li>'
            '<li>그 아래 작은 숫자는 가장 낮은 값~가장 높은 값이에요. 층·향·옵션에 따라 가격이 달라요.</li><li>전용 83~85㎡대는 모두 84㎡로 묶었어요.</li></ul>')
    for d in order:
        tr = ""
        for c in dongs[d]:
            nm = e(label(c)); p = c["sale"]
            if c["name"] in MAIN: nm = f'<a href="{MAIN[c["name"]][0]}.html">{nm}</a>'
            pr = "-" if not p else (f'<small>전용 {p["area"]}㎡ {p["n"]}집</small>' + (f'<b>{won(p["mid"])}</b>' if p["mid"] else "") + f'<small>{"~<wbr>".join(f"<i>{x}</i>" for x in rng(p).split("~"))}</small>')
            tr += f'<tr{" class=hot" if c["name"] in MAIN else ""}><th>{nm}</th>' + "".join(f'<td>{c["count"][t]}</td>' for t in TR) + f'<td class="pr">{pr}</td></tr>'
        out += (f'<h2>{d} 단지별 매물 수와 매매 호가</h2><table class="num cx"><thead><tr><th>단지</th><th>매매</th><th>전세</th><th>월세</th><th>매매 호가(원)</th></tr></thead><tbody>{tr}</tbody></table>')
    out += ('<h2>자주 묻는 질문</h2>' + "".join(f"<details open><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq(L))
            + f'<a class="cta" href="tel:{tel}">찾는 단지 매물 상담 {tel}</a>')
    return out

CSS = """.num th,.num td{text-align:center;padding:9px 6px;width:auto;vertical-align:middle}.num thead th{background:var(--navy);color:#fff}.num tbody th{text-align:left;overflow-wrap:anywhere;word-break:normal}
.num .sum th,.num .sum td{background:#f1ece1;font-weight:700}.num.cx{table-layout:fixed}.num.cx th:first-child{width:34%}.num.cx th:nth-child(n+2):nth-child(-n+4){width:11%}
.num .hot th,.num .hot td{background:#fbf3dc}.pr b,.pr small{display:block;line-height:1.5}.pr small{font-size:12px;color:var(--sub)}.pr i{font-style:normal;white-space:nowrap}
@media(max-width:560px){.num{font-size:14px}.num th,.num td{padding:8px 3px}.num tbody th{padding-left:6px}.pr small{font-size:11px}}"""
