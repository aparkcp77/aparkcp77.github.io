# 영종 진아레히 사이버 모델하우스 쪽(jinarehi-modelhouse.html) 내용 (12/26). make_pages.py가 불러 씀.
# 입체 화면은 mh 폴더(app.js·app.css·plans.js). 카드 그림 img/mh-*.webp·mh-og.jpg는 모델하우스_작업\카드그림찍기.py로 다시 찍음.
# 지킬 것: 공식 사진·VR·평면도 그림은 복사하지 않고 새 창 링크만 / 방 크기 숫자는 적지 않음(짐작값) / 84B는 공식 VR 없음
import html
SLUG = "jinarehi-modelhouse"
NAME = "영종 진아레히 사이버 모델하우스"
VR = "http://www.yj-jinarehii.co.kr/vr/tour{}.html"   # 1=84A, 2=84C (https로는 안 열림)
TYPES = [  # 입주자모집공고·공식 배치도에서 확인한 값(진아레히평면안내문\만들기.py와 같음)
 dict(k="A", n=280, ex="84.9623", sup="112.1409", head="세대수가 가장 많은 타입", ut="1곳",
      pt=["방 3개, 알파룸, 거실의 창이 한쪽으로 나란히 있어요.", "거실 창과 주방 창이 마주 보고 있어요.", "침실1은 침실2·3과 떨어져 있어요."]),
 dict(k="B", n=139, ex="84.9962", sup="113.1562", head="다용도실이 두 곳인 타입", ut="2곳",
      pt=["주방 양옆으로 다용도실이 두 곳 있어요.", "침실1 창이 두 방향으로 나 있어요.", "방 3개, 알파룸, 거실의 창이 나란한 모양은 84A와 비슷해요."]),
 dict(k="C", n=128, ex="84.9586", sup="111.5523", head="거실 창이 두 방향인 타입", ut="1곳",
      pt=["거실 창이 두 방향으로 나 있어요.", "침실3도 창이 두 방향이에요.", "거실과 주방이 한 공간이고, 침실1은 침실2·3과 떨어져 있어요."]),
]
DONG = {551: "CAABB", 552: "CAABA", 553: "CAABA", 554: "CABA", 555: "CABA", 556: "CABA", 557: "CABA"}   # 1호부터 차례로

FAQ = [("영종 진아레히 84A·84B·84C는 무엇이 다른가요?", "모두 방 3개에 알파룸, 욕실 2개예요. 84A는 280세대로 가장 많고, 84B는 다용도실이 두 곳, 84C는 거실 창이 두 방향이에요."),
       ("영종 진아레히 84B도 공식 VR이 있나요?", "2026년 12월 26일에 확인했을 때 공식 홈페이지 VR은 84A와 84C 두 가지였어요. 84B는 이 쪽의 입체 집으로 구조를 볼 수 있어요."),
       ("우리 집 호수는 어떤 타입인가요?", "호수의 맨 끝자리를 보면 돼요. 모든 동의 1호 줄은 84C이고, 나머지 줄은 이 쪽의 동·호수 표에서 찾을 수 있어요."),
       ("입체 집은 실제 집과 똑같나요?", "아니에요. 공식 평면도를 보고 만든 이해용 그림이라 실제와 다를 수 있어요. 확장 여부와 옵션은 집마다 달라서 계약서로 확인해야 해요.")]

CSS = """
.vr{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}.vr a{display:block;background:#fff;border:2px solid var(--gold);border-radius:10px;padding:16px;text-decoration:none;text-align:center;font-weight:700;font-size:17px}.vr small{display:block;font-weight:400;font-size:13px;color:var(--sub)}
.ty{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.ty>div{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;display:flex;flex-direction:column}.ty img{width:100%;height:auto;display:block}.ty h3{margin:12px 14px 0;font-size:19px}.ty h3 small{font-weight:400;font-size:13px;color:var(--sub)}
.ty p{margin:2px 14px 0;font-weight:700;font-size:15px}.ty ul{margin:6px 0 12px;padding:0 14px 0 32px;font-size:15px;line-height:1.6}.ty a{margin:auto 14px 14px;text-align:center;border:1px solid var(--navy);border-radius:8px;padding:9px;text-decoration:none;font-weight:700}
.mid th,.mid td{text-align:center;width:auto;padding:9px 4px}.mid thead th{background:var(--navy);color:#fff}.tA{background:#fff3e8}.tB{background:#e8f8f8}.tC{background:#f1eff9}
.wait{min-height:60vh;display:flex;align-items:center;justify-content:center;text-align:center;padding:24px;margin:0}
@media(max-width:560px){.ty,.vr{grid-template-columns:1fr}main.wrap{padding:0 14px}}
"""
HEAD = '<link rel="stylesheet" href="mh/app.css"><link rel="modulepreload" href="mh/three.module.min.js"><link rel="modulepreload" href="mh/three.core.min.js">'

def link_box():   # 진아레히 쪽에 넣는 칸
    return (f'<h2>집 안을 입체로 둘러보기</h2><a class="mhbox" href="{SLUG}.html"><img src="img/mh-top-a.webp" width="900" height="600" loading="lazy" alt="영종 진아레히 84A를 위에서 본 입체 그림">'
            '<b>사이버 모델하우스 열기 ›</b><span>84A·84B·84C를 돌려 보고, 방 안을 걸어 볼 수 있어요. 평면도를 보고 만든 그림이라 실제와 다를 수 있어요.</span></a>')

def body(tel):
    e = html.escape
    cards = "".join(f'<div><img src="img/mh-top-{t["k"].lower()}.webp" width="900" height="600" loading="lazy" alt="영종 진아레히 84{t["k"]}를 위에서 본 입체 그림">'
                    f'<h3>84{t["k"]} <small>{t["n"]}세대</small></h3><p>{t["head"]}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in t["pt"])}</ul><a href="#84{t["k"]}">84{t["k"]} 입체로 보기</a></div>' for t in TYPES)
    cmp = "".join(f"<tr><th>{n}</th>" + "".join(f"<td>{f(t)}</td>" for t in TYPES) + "</tr>" for n, f in [
        ("전용면적", lambda t: t["ex"] + "㎡"), ("공급면적", lambda t: t["sup"] + "㎡"), ("방·욕실", lambda t: "방 3 + 알파룸<br>욕실 2"), ("다용도실", lambda t: t["ut"])])
    dong = "".join(f"<tr><th>{d}동</th>" + "".join(f'<td class="t{c}">84{c}</td>' for c in v) + ("<td>없음</td>" if len(v) < 5 else "") + "</tr>" for d, v in DONG.items())
    return f"""<div class="crumb"><a href="./">홈</a> › <a href="jinarehi.html">영종 진아레히</a> › 사이버 모델하우스</div>
<div class="kind">84A · 84B · 84C 입체로 보기</div><h1>{NAME}</h1>
<p class="intro">집을 위에서 돌려 보고, 방 안으로 들어가 걸어 볼 수 있어요. 휴대폰에서도 돼요.</p>
<p class="note">분양사의 공식 모델하우스가 아니에요. 풍경채도담부동산이 공식 평면도를 보고 직접 만든 이해용 그림이라 크기·모양이 실제와 다를 수 있어요.</p>
<div id="mh"><p class="wait">입체 집을 불러오는 중이에요.<br>오래 기다려도 안 보이면 크롬이나 사파리로 열어 주세요.</p></div>
<noscript><p>입체 집을 보려면 브라우저의 자바스크립트를 켜 주세요.</p></noscript>
<a class="cta" href="tel:{tel}">보다가 궁금하면 전화 {tel}</a>
<h2>보는 방법</h2><ul><li><b>위에서 보기</b>: 그림을 끌면 집이 돌아가요. 방 이름을 누르면 그 방으로 들어가요.</li><li><b>안에서 보기</b>: 끌면 둘러보고, 바닥을 누르면 그쪽으로 걸어가요.</li><li><b>좌우 바꿔 보기</b>: 같은 타입도 호수에 따라 좌우가 반대일 수 있어요.</li><li><b>예시 가구 빼기</b>: 빈집으로 볼 수 있어요.</li></ul>
<h2>공식 VR로 실제 견본 보기</h2><div class="vr"><a href="{VR.format(1)}" target="_blank" rel="noopener">84A 공식 VR 열기<small>새 창으로 열려요</small></a><a href="{VR.format(2)}" target="_blank" rel="noopener">84C 공식 VR 열기<small>새 창으로 열려요</small></a></div>
<p class="note">출처: 영종 진아레히 공식 홈페이지(yj-jinarehii.co.kr). 공식 VR에는 84B가 없어요(2026년 12월 26일 확인).</p>
<h2>84A·84B·84C 차이</h2><div class="ty">{cards}</div>
<table class="mid" style="margin-top:14px"><thead><tr><th></th><th>84A</th><th>84B</th><th>84C</th></tr></thead><tbody>{cmp}</tbody></table>
<h2>우리 집은 어떤 타입일까요?</h2><p>호수의 맨 끝자리를 보세요. 예를 들어 552동 1204호는 4호 줄이라 84B예요.</p>
<table class="mid"><thead><tr><th>동</th>{"".join(f"<th>{i}호</th>" for i in range(1, 6))}</tr></thead><tbody>{dong}</tbody></table>
<p class="note">면적·세대수·동호수 자료: 입주자모집공고(2024.4.12.), 공식 홈페이지 배치도</p>
<h2>꼭 확인하세요</h2><ul><li>입체 집은 <b>발코니를 확장한 모습</b>이에요. 확장 여부는 집마다 달라요.</li><li><b>벽이 없는 집도 있을 수 있어요.</b> 공식 평면도에 알파룸 벽과 일부 침실 사이 벽은 선택에 따라 바뀌는 벽(가변형 벽체)으로 표시돼 있어요. 입체 집은 벽이 모두 있는 모습이에요.</li><li>중문·장식장·냉장고장·붙박이장·선반 등은 <b>돈을 더 내는 옵션</b>일 수 있어요. 계약서로 확인하세요.</li><li>가구·마감 색·조명·햇빛 방향은 예시예요.</li><li>가구를 살 때는 입주 때 집에서 직접 재 보세요.</li></ul>
<h2>자주 묻는 질문</h2>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)}
<a class="cta" href="tel:{tel}">영종 진아레히 상담 전화 {tel}</a>
<script type="module" src="mh/app.js"></script>"""
