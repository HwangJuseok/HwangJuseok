import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
FONT="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Noto Sans CJK KR', sans-serif"
MONO="'SF Mono', Consolas, 'D2Coding', Menlo, 'Noto Sans Mono CJK KR', monospace"
BG='#0d1117'; CARD='#161b22'; LINE='#30363d'; TXT='#e6edf3'; SUB='#8b949e'

def w(s,size):
    t=0
    for ch in s:
        if ord(ch)>0x1100: t+=size*0.98
        elif ch in ' ·': t+=size*0.32
        elif ch.isupper(): t+=size*0.66
        else: t+=size*0.56
    return t

def save(name,svg):
    open(os.path.join(OUT,name),'w').write(svg)

STYLE=f"<style>text{{font-family:{FONT};}} .mono{{font-family:{MONO};}}</style>"

# ---------- header ----------
code=[('<tspan fill="#ff7b72">const</tspan> <tspan fill="#d2a8ff">juseok</tspan> = {',0),
 ('builds: [<tspan fill="#a5d6ff">"iOS"</tspan>, <tspan fill="#a5d6ff">"Web"</tspan>, <tspan fill="#a5d6ff">"AI"</tspan>],',1),
 ('loves: <tspan fill="#a5d6ff">"자동화"</tspan>,',1),
 ('tests: <tspan fill="#79c0ff">true</tspan>,',1),
 ('ships: <tspan fill="#79c0ff">true</tspan>',1),
 ('};',0)]
codesvg=''.join(f'<text class="mono line l{i}" x="{628+ind*22}" y="{108+i*24}" font-size="15" fill="#c9d1d9">{c}</text>' for i,(c,ind) in enumerate(code))
header=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="290" viewBox="0 0 1000 290">
{STYLE}
<style>
@keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:.9}}}}
@keyframes fade{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes grow{{from{{width:0}}to{{width:140px}}}}
.g1{{animation:pulse 6s ease-in-out infinite}} .g2{{animation:pulse 7s ease-in-out 1s infinite}} .g3{{animation:pulse 8s ease-in-out 2s infinite}}
.f1,.f2,.f3,.f4,.line{{opacity:0;animation:fade .8s ease-out forwards}}
.f1{{animation-delay:.1s}} .f2{{animation-delay:.3s}} .f3{{animation-delay:.6s}} .f4{{animation-delay:.8s}}
{''.join(f'.l{i}{{animation-delay:{1.0+i*0.25:.2f}s}}' for i in range(6))}
.cur{{animation:blink 1s step-end infinite}}
.bar{{animation:grow 1s ease-out .5s both}}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f1c"/><stop offset="1" stop-color="#0f1622"/></linearGradient>
<linearGradient id="acc" x1="0" x2="1"><stop offset="0" stop-color="#7C5CFF"/><stop offset=".5" stop-color="#58A6FF"/><stop offset="1" stop-color="#34D399"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="45"/></filter>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#ffffff" opacity=".07"/></pattern>
<clipPath id="clip"><rect width="1000" height="290" rx="22"/></clipPath>
</defs>
<g clip-path="url(#clip)">
<rect width="1000" height="290" fill="url(#bg)"/>
<circle class="g1" cx="140" cy="30" r="150" fill="#7C5CFF" opacity=".6" filter="url(#blur)"/>
<circle class="g2" cx="560" cy="300" r="140" fill="#58A6FF" opacity=".45" filter="url(#blur)"/>
<circle class="g3" cx="960" cy="40" r="150" fill="#34D399" opacity=".4" filter="url(#blur)"/>
<rect width="1000" height="290" fill="url(#dots)"/>
<rect width="1000" height="290" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
</g>
<text class="f1" x="60" y="86" font-size="13" font-weight="700" letter-spacing="3.5" fill="#34D399">iOS · FULL-STACK · AI DEVELOPER</text>
<text class="f2" x="58" y="150" font-size="60" font-weight="800" fill="#ffffff" letter-spacing="-1">Hwang Juseok</text>
<rect class="bar" x="60" y="170" height="5" rx="2.5" width="140" fill="url(#acc)"/>
<text class="f3" x="60" y="216" font-size="22" font-weight="700" fill="{TXT}">반복되는 불편을 코드로 해결합니다</text>
<text class="f4" x="60" y="246" font-size="16" fill="{SUB}">황주석 · 기획부터 배포, 검증까지 끝까지 만드는 개발자</text>
<g>
<rect x="600" y="52" width="350" height="196" rx="14" fill="#0d1117" fill-opacity=".85" stroke="#ffffff" stroke-opacity=".1"/>
<circle cx="622" cy="74" r="5" fill="#ff5f57"/><circle cx="640" cy="74" r="5" fill="#febc2e"/><circle cx="658" cy="74" r="5" fill="#28c840"/>
<text class="mono" x="930" y="78" font-size="11" fill="{SUB}" text-anchor="end">about.ts</text>
{codesvg}
<rect class="cur" x="660" y="219" width="9" height="17" fill="#58A6FF"/>
</g>
</svg>'''
save('header.svg',header)

# ---------- about ----------
tiles=[('iOS','#F05138','#FF9F43','iOS App','SwiftUI · SwiftData · WidgetKit','외부 라이브러리 없이 실사용 앱을 만들고 배포합니다'),
('WEB','#58A6FF','#7C5CFF','Full-stack Web','React · Next.js · FastAPI · Spring','기획부터 서버, Vercel 배포까지 혼자 완성합니다'),
('AI','#D97757','#F4B183','AI Integration','Claude · Gemini · MCP','자연어·사진을 데이터로, 실패해도 멈추지 않게'),
('QA','#34D399','#2DD4BF','Verification','Vitest · Playwright · CI','"돌아간다"가 아니라 "맞다"를 확인합니다')]
parts=[]
defs=[]
for i,(mono,c1,c2,title,stack,desc) in enumerate(tiles):
    x=(i%2)*510; y=(i//2)*130
    defs.append(f'<linearGradient id="t{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
    parts.append(f'''<g transform="translate({x},{y})">
<rect x=".5" y=".5" width="489" height="115" rx="16" fill="{CARD}" stroke="{LINE}"/>
<rect x="24" y="24" width="56" height="56" rx="14" fill="url(#t{i})"/>
<text x="52" y="58" font-size="{17 if len(mono)<3 else 15}" font-weight="800" fill="#ffffff" text-anchor="middle">{mono}</text>
<text x="100" y="44" font-size="19" font-weight="700" fill="{TXT}">{title}</text>
<text x="100" y="67" font-size="13" font-weight="600" fill="{c1}">{stack}</text>
<text x="100" y="93" font-size="14" fill="{SUB}">{desc}</text>
</g>''')
about=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="246" viewBox="0 0 1000 246">{STYLE}<defs>{''.join(defs)}</defs>{''.join(parts)}</svg>'''
save('about.svg',about)

# ---------- stack ----------
rows=[('LANGUAGE',[('Swift','#F05138'),('TypeScript','#3178C6'),('JavaScript','#F7DF1E'),('Python','#3776AB'),('Java','#E76F00'),('C#','#9B4F96')]),
('iOS',[('SwiftUI','#0D96F6'),('SwiftData','#FF7F0E'),('WidgetKit','#1E90FF'),('Vision','#2E8B57'),('Xcode','#1575F9')]),
('FRONTEND',[('React','#61DAFB'),('Next.js','#ffffff'),('Vite','#646CFF'),('Tailwind CSS','#06B6D4')]),
('BACKEND · DB',[('FastAPI','#009688'),('Spring Boot','#6DB33F'),('Supabase','#3ECF8E'),('PostgreSQL','#4169E1'),('MySQL','#4479A1')]),
('AI · AUTOMATION',[('Claude API','#D97757'),('Gemini API','#4285F4'),('MCP','#c9d1d9'),('OpenCV','#5C3EE8'),('Telegram Bot','#26A5E4')]),
('TEST · DEPLOY',[('Vitest','#6E9F18'),('Playwright','#2EAD33'),('GitHub Actions','#2088FF'),('Vercel','#ffffff'),('Git','#F05032')])]
H=40+len(rows)*54
g=[f'<rect x=".5" y=".5" width="999" height="{H-1}" rx="18" fill="{CARD}" stroke="{LINE}"/>']
for r,(cat,items) in enumerate(rows):
    y=28+r*54
    if r>0: g.append(f'<line x1="28" x2="972" y1="{y-8}" y2="{y-8}" stroke="{LINE}" stroke-opacity=".6"/>')
    g.append(f'<text x="32" y="{y+24}" font-size="12" font-weight="800" letter-spacing="2" fill="#34D399">{cat}</text>')
    x=210
    for name,col in items:
        cw=w(name,14)+44
        g.append(f'<rect x="{x}" y="{y+4}" width="{cw:.0f}" height="30" rx="15" fill="{BG}" stroke="{LINE}"/>'
                 f'<circle cx="{x+17}" cy="{y+19}" r="5" fill="{col}"/>'
                 f'<text x="{x+30}" y="{y+24}" font-size="14" font-weight="600" fill="{TXT}">{name}</text>')
        x+=cw+10
stack=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}">{STYLE}{"".join(g)}</svg>'
save('stack.svg',stack)

# ---------- project cards ----------
def card(fname,mono,c1,c2,title,tag,desc,boxes,chips,live):
    W,Hh=490,318
    n=len(boxes); bw=(W-56-(n-1)*10)/n
    bx=[]
    for i,(big,lab) in enumerate(boxes):
        x=28+i*(bw+10)
        bs=26 if any(c.isdigit() for c in big) else 20
        bx.append(f'<rect x="{x:.1f}" y="168" width="{bw:.1f}" height="74" rx="12" fill="{BG}" stroke="{LINE}"/>'
                  f'<text x="{x+bw/2:.1f}" y="{204 if bs==26 else 202}" font-size="{bs}" font-weight="800" fill="url(#ga)" text-anchor="middle">{big}</text>'
                  f'<text x="{x+bw/2:.1f}" y="228" font-size="12" fill="{SUB}" text-anchor="middle">{lab}</text>')
    cx=28; ch=[]
    for c in chips:
        cw=w(c,12)+22
        ch.append(f'<rect x="{cx:.1f}" y="262" width="{cw:.1f}" height="26" rx="13" fill="{c1}" fill-opacity=".12" stroke="{c1}" stroke-opacity=".45"/>'
                  f'<text x="{cx+11:.1f}" y="279.5" font-size="12" font-weight="600" fill="{TXT}">{c}</text>')
        cx+=cw+7
    livepill=(f'<rect x="{W-28-64}" y="28" width="64" height="24" rx="12" fill="#34D399" fill-opacity=".15" stroke="#34D399" stroke-opacity=".6"/>'
              f'<circle cx="{W-28-50}" cy="40" r="4" fill="#34D399" class="lv"/><text x="{W-28-40}" y="44.5" font-size="12" font-weight="800" fill="#34D399">LIVE</text>') if live else ''
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">{STYLE}
<style>@keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.25}}}} .lv{{animation:p 1.6s ease-in-out infinite}}</style>
<defs><linearGradient id="ga" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{c1}" stop-opacity=".22"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
<clipPath id="cl"><rect width="{W}" height="{Hh}" rx="18"/></clipPath></defs>
<g clip-path="url(#cl)"><rect width="{W}" height="{Hh}" fill="{CARD}"/><rect width="{W}" height="{Hh}" fill="url(#glow)"/><rect width="{W}" height="4" fill="url(#ga)"/></g>
<rect x=".5" y=".5" width="{W-1}" height="{Hh-1}" rx="18" fill="none" stroke="{LINE}"/>
<rect x="28" y="28" width="52" height="52" rx="14" fill="url(#ga)"/>
<text x="54" y="{60 if len(mono)<3 else 59}" font-size="{18 if len(mono)<3 else 15}" font-weight="800" fill="#fff" text-anchor="middle">{mono}</text>
<text x="96" y="52" font-size="23" font-weight="800" fill="#ffffff">{title}</text>
<text x="96" y="74" font-size="13" fill="{SUB}">{tag}</text>
{livepill}
<text x="28" y="118" font-size="15.5" fill="{TXT}">{desc[0]}</text>
<text x="28" y="143" font-size="15.5" fill="{TXT}">{desc[1]}</text>
{''.join(bx)}{''.join(ch)}
</svg>'''
    save(fname,svg)

card('card-olpark.svg','OP','#7C5CFF','#58A6FF','올팍메이트','2026 공공데이터 활용 경진대회 응모작',
     ['올림픽공원 공연 관객을 위한','4개 언어 AI 안내 서비스 + 공개 MCP 서버'],
     [('37종','공공데이터'),('16개','MCP 도구'),('226만','학습 기록'),('254개','자동 테스트')],
     ['Next.js','TypeScript','Claude','MCP','three.js'],True)
card('card-moneycheck.svg','MC','#34D399','#2DD4BF','MoneyCheck','iOS 앱 + 웹 · 가족 공유 가계부',
     ['영수증 사진 한 장을 AI가 읽어 기록하는','달력형 가계부, 아이폰과 웹 실시간 동기화'],
     [('0개','iOS 외부 의존성'),('270개','웹 테스트'),('26개','서버 SQL 테스트')],
     ['SwiftUI','SwiftData','React','Supabase','Claude'],True)
card('card-planai.svg','AI','#58A6FF','#22D3EE','Plan-AI','AI 여행 일정 생성 서비스',
     ['취향을 입력하면 AI가 일자별 여행 일정을 짜고,','Pydantic 이중 검증으로 잘못된 응답을 걸러 냄'],
     [('10단계','취향 입력 폼'),('2중 검증','Pydantic 입·출력'),('JSON','구조화 일정')],
     ['React','FastAPI','Pydantic','Gemini','Render'],True)
card('card-cgv.svg','CGV','#FF5C7A','#FF9F43','CGV Watcher','특별관 예매 오픈 알림 봇',
     ['IMAX 등 특별관 예매가 열리는 순간을 감지해','텔레그램으로 바로 알려 주는 자동화'],
     [('오픈 감지','실시간 감시'),('즉시 알림','Telegram Bot'),('속도 우선','열리자마자')],
     ['Python','Telegram Bot'],False)

# ---------- footer ----------
footer=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="150" viewBox="0 0 1000 150">{STYLE}
<style>@keyframes s{{from{{transform:translateX(0)}}to{{transform:translateX(-500px)}}}} .w1{{animation:s 14s linear infinite}} .w2{{animation:s 20s linear infinite}}</style>
<defs><linearGradient id="acc" x1="0" x2="1"><stop offset="0" stop-color="#7C5CFF"/><stop offset=".5" stop-color="#58A6FF"/><stop offset="1" stop-color="#34D399"/></linearGradient>
<clipPath id="c"><rect width="1000" height="150" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1000" height="150" fill="#161b22"/>
<path class="w2" opacity=".35" fill="url(#acc)" d="M0 80 Q125 50 250 80 T500 80 T750 80 T1000 80 T1250 80 T1500 80 V150 H0Z"/>
<path class="w1" opacity=".8" fill="url(#acc)" d="M0 100 Q125 75 250 100 T500 100 T750 100 T1000 100 T1250 100 T1500 100 V150 H0Z"/>
</g>
<text x="500" y="38" font-size="20" font-weight="800" fill="{TXT}" text-anchor="middle">읽어 주셔서 감사합니다</text>
<text x="500" y="64" font-size="14" fill="{SUB}" text-anchor="middle">hwangjs02@naver.com</text>
</svg>'''
save('footer.svg',footer)
print('ok')

# ---------- mini cards ----------
def mini(fname,mono,c1,c2,title,tag,desc,chips):
    W,Hh=490,120
    cx=96; ch=[]
    for c in chips:
        cw=w(c,11.5)+20
        ch.append(f'<rect x="{cx:.1f}" y="80" width="{cw:.1f}" height="22" rx="11" fill="{c1}" fill-opacity=".12" stroke="{c1}" stroke-opacity=".45"/>'
                  f'<text x="{cx+10:.1f}" y="95" font-size="11.5" font-weight="600" fill="{TXT}">{c}</text>')
        cx+=cw+6
    tagsvg=''
    if tag:
        tx=96+w(title,18)+12
        tagsvg=(f'<rect x="{tx:.1f}" y="25" width="{w(tag,11)+18:.1f}" height="20" rx="10" fill="{c1}" fill-opacity=".18"/>'
                f'<text x="{tx+9:.1f}" y="39" font-size="11" font-weight="700" fill="{c1}">{tag}</text>')
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">{STYLE}
<defs><linearGradient id="ga" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<clipPath id="cl"><rect width="{W}" height="{Hh}" rx="16"/></clipPath></defs>
<g clip-path="url(#cl)"><rect width="{W}" height="{Hh}" fill="{CARD}"/><rect width="4" height="{Hh}" fill="url(#ga)"/></g>
<rect x=".5" y=".5" width="{W-1}" height="{Hh-1}" rx="16" fill="none" stroke="{LINE}"/>
<rect x="26" y="24" width="52" height="52" rx="14" fill="url(#ga)"/>
<text x="52" y="56" font-size="17" font-weight="800" fill="#fff" text-anchor="middle">{mono}</text>
<text x="96" y="41" font-size="18" font-weight="800" fill="#ffffff">{title}</text>{tagsvg}
<text x="96" y="66" font-size="14" fill="{SUB}">{desc}</text>
{''.join(ch)}
<text x="{W-24}" y="41" font-size="16" fill="{SUB}" text-anchor="end">↗</text>
</svg>'''
    save(fname,svg)
mini('mini-dmusound.svg','DS','#A78BFA','#F472B6','dmu_sound','팀 · 프론트엔드 담당','흥얼거림을 인식해 영상·트랙을 추천하는 서비스',['React','Spring Boot','ACRCloud','Spotify API'])
mini('mini-housekeeper.svg','HK','#FBBF24','#F59E0B','Housekeeper','','구매일만 넣으면 D-Day·알림·위젯으로 교체 관리',['SwiftUI','SwiftData','WidgetKit','Notifications'])
mini('mini-shop.svg','SH','#6DB33F','#34D399','Shop','','장바구니·주문·취소와 재고 차감까지 구현한 쇼핑몰',['Spring Boot','JPA · QueryDSL','Spring Security'])
mini('mini-pixelwatch.svg','PW','#5C3EE8','#58A6FF','Pixel Watch','','OpenCV 템플릿 매칭으로 수강신청 빈자리 감지',['Python','OpenCV','Tkinter'])
mini('mini-polybash.svg','PB','#94A3B8','#64748B','Poly Bash','','Rigidbody 물리 기반 3인칭 이동·카메라 추적',['Unity','C#','Rigidbody'])
