# 블로그 RSS에서 부동산 글만 골라 posts.json 만들기 (홈페이지 '최신 블로그 글' 칸용)
import json,os,urllib.request,xml.etree.ElementTree as ET,email.utils,datetime
KEEP=("아파트","오피스텔","토지","주택","상가","분양","세금")   # 부동산 분류만 보여줌(건강정보·나가서먹기는 뺌)
d=os.path.dirname(os.path.abspath(__file__))
raw=urllib.request.urlopen("https://rss.blog.naver.com/parkcp77.xml",timeout=20).read()
items=[];cats={}
for it in ET.fromstring(raw).iter("item"):
    c=(it.findtext("category") or "").strip(); cats[c]=cats.get(c,0)+1
    if not any(s in c for s in KEEP): continue
    p=email.utils.parsedate_to_datetime(it.findtext("pubDate"))
    items.append({"title":it.findtext("title").strip(),"link":it.findtext("link").split("?")[0].replace("//blog.naver.com/","//m.blog.naver.com/"),"cat":c,"date":p.strftime("%Y.%m.%d")})
json.dump({"updated":datetime.date.today().isoformat(),"posts":items[:6]},open(os.path.join(d,"posts.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("분류:",cats); print("글",len(items[:6]),"개")

# 검색 로봇도 읽도록 index.html 안에 글 목록을 글자로 넣고 사이트맵 날짜를 고침
import html,re
p=os.path.join(d,"index.html"); s=open(p,encoding="utf-8").read()
a="".join('<a class="post" href="%s" target="_blank" rel="noopener"><small>%s</small><b>%s</b><span>%s</span></a>'%tuple(html.escape(x[k]) for k in ("link","cat","title","date")) for x in items[:6])
if a:
    s=re.sub(r'<div class="posts" id="posts">.*?</div>',lambda m:'<div class="posts" id="posts">'+a+'</div>',s,count=1,flags=re.S)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    m=os.path.join(d,"sitemap.xml"); t=open(m,encoding="utf-8").read()
    open(m,"w",encoding="utf-8",newline="\n").write(re.sub(r"<lastmod>.*?</lastmod>","<lastmod>%s</lastmod>"%datetime.date.today().isoformat(),t))

# (12/24) 유튜브 부동산 영상 + 영상 채널 6곳 링크 + sameAs(구글이 같은 사무소로 묶어 봄)
import sns
vs = sns.videos()
s = open(p, encoding="utf-8").read()
if vs: s = re.sub(r'<div class="vids" id="vids">.*?</div>(?=\s*<div class="sns")', lambda m: '<div class="vids" id="vids">'+sns.video_cards(vs[:8])+'</div>', s, count=1, flags=re.S)
s = re.sub(r'<div class="sns" id="sns">.*?</div>', lambda m: sns.sns_links().replace('class="sns"', 'class="sns" id="sns"', 1), s, count=1, flags=re.S)
s = re.sub(r'<div class="sns" id="fsns">.*?</div>', lambda m: sns.sns_links().replace('class="sns"', 'class="sns" id="fsns"', 1), s, count=1, flags=re.S)
s = re.sub(r'"sameAs": \[[^\]]*\]', lambda m: '"sameAs": ' + json.dumps(sns.SAME_AS, ensure_ascii=False), s, count=1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("영상", len(vs[:8]), "개 · 채널", len(sns.SNS), "곳")

# (12/24) 와이프 홈페이지(byunjiyoung.github.io)도 똑같이 맞춤 — 올리기는 두 폴더 각각
import subprocess, sys
subprocess.run([sys.executable, "-X", "utf8", os.path.join(d, "와이프홈페이지_맞추기.py")])
