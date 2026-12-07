"""README를 공통 형식으로 맞추는 스크립트. 내용은 지우지 않고 제목·번호·목차·앵커·맺음말만 정리한다."""
import re, sys, unicodedata

CORE = [
    ('overview', '🔍', '프로젝트 심층 소개 (Overview)', ['overview', '프로젝트 개요']),
    ('tech', '🧰', '사용 기술 및 라이브러리 (Tech Stack & Dependencies)', ['tech stack', '개발 환경']),
    ('features', '⚙️', '핵심 기능 및 상세 로직 (Key Features & Logic)', ['key features', '주요 기능']),
    ('structure', '📁', '프로젝트 구조 및 파일 설명 (Directory Structure)', ['directory structure', '프로젝트 구조']),
    ('start', '🚀', 'Getting Started (설치 및 실행 가이드)', ['getting started']),
    ('trouble', '🛠️', 'Troubleshooting & Dev Log (트러블슈팅 및 개발 일지)', ['troubleshooting']),
]
EXTRA = [
    ('📝', '업데이트 기록 (Changelog)', ['업데이트 기록', 'changelog']),
    ('🗺️', '로드맵 (Roadmap)', ['로드맵', 'roadmap']),
    ('⚠️', '주의 사항 (Disclaimer)', ['주의 사항', 'disclaimer']),
    ('👥', '팀 구성 (Team)', ['팀 구성', '팀 멤버']),
]
SHOTS = ('📸', '실행 화면 (Screenshots)', ['실제 동작 화면', '실행 화면', 'screenshots'])
FOOTER_SUB = '<sub>Made by <a href="https://github.com/HwangJuseok">황주석 (HwangJuseok)</a> · <a href="https://github.com/HwangJuseok?tab=repositories">다른 프로젝트 보기</a></sub>'

def slug(h):
    out = []
    for ch in h.strip().lower():
        cat = unicodedata.category(ch)
        if ch in ' -' or cat[0] in 'LMN' or cat == 'Pc':
            out.append(ch)
    return ''.join(out).replace(' ', '-')

EMOJI_RE = re.compile(r'^((?:[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌀-⏿][️‍\U0001F3FB-\U0001F3FF\U0001F000-\U0001FAFF♀♂⚕]*)+)\s*')

def split_emoji(t):
    m = EMOJI_RE.match(t)
    return (m.group(1), t[m.end():]) if m else ('', t)

def strip_num(t):
    t = re.sub(r'^\d+-\d+\.\s*', '', t)
    t = re.sub(r'^\d️?⃣\s*', '', t)
    t = re.sub(r'^이슈\s*\d+\.\s*', '', t)
    t = re.sub(r'^\d+\.\s+', '', t)
    return t

def classify(title):
    low = title.lower()
    if '목차' in title: return ('toc',)
    for key, e, name, kws in CORE:
        if any(k in low for k in kws): return ('core', key, e, name)
    for e, name, kws in EXTRA:
        if any(k in low for k in kws): return ('extra', e, name)
    if any(k in low for k in SHOTS[2]): return ('shots',)
    return ('other',)

def run(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    fence = False
    h2 = []  # (idx, title)
    for i, l in enumerate(lines):
        if l.lstrip().startswith('```'): fence = not fence; continue
        if not fence and l.startswith('## '): h2.append(i)
    # 섹션 분류 & 순서 결정
    secs = []
    for n, i in enumerate(h2):
        end = h2[n+1] if n+1 < len(h2) else len(lines)
        secs.append([i, end, classify(lines[i][3:].strip())])
    order = {k: n for n, (k, *_ ) in enumerate(CORE)}
    numbered = [s for s in secs if s[2][0] in ('core', 'extra')]
    # 추가 섹션은 기본 섹션 뒤로
    core_s = sorted([s for s in numbered if s[2][0] == 'core'], key=lambda s: order[s[2][1]])
    extra_s = [s for s in numbered if s[2][0] == 'extra']
    renames = {}  # old heading text -> new heading text
    num = {}
    for k, s in enumerate(core_s + extra_s, 1):
        e, name = (s[2][2], s[2][3]) if s[2][0] == 'core' else (s[2][1], s[2][2])
        num[s[0]] = k
        new = f'{e} {k}. {name}'
        renames[s[0]] = new
    for s in secs:
        if s[2][0] == 'toc': renames[s[0]] = '📖 목차'
        if s[2][0] == 'shots': renames[s[0]] = f'{SHOTS[0]} {SHOTS[1]}'
    anchor_map = {}
    # H2 rename
    for i, new in renames.items():
        old = lines[i][3:].strip()
        anchor_map[slug(old)] = slug(new)
        lines[i] = '## ' + new
    # H3 renumber inside numbered sections
    for s in secs:
        if s[0] not in num: continue
        k = num[s[0]]; m = 0; fence = False
        for i in range(s[0]+1, s[1]):
            l = lines[i]
            if l.lstrip().startswith('```'): fence = not fence; continue
            if fence or not l.startswith('### '): continue
            old = l[4:].strip()
            e, rest = split_emoji(old)
            rest = strip_num(rest)
            e2, rest2 = split_emoji(rest)
            if not e and e2: e, rest = e2, rest2
            m += 1
            new = f'{k}-{m}. ' + (f'{e} ' if e else '') + rest
            anchor_map[slug(old)] = slug(new)
            lines[i] = '### ' + new
    # 섹션 재배치 (추가 섹션이 기본 섹션보다 앞에 있으면 뒤로)
    first_num = min(num) if num else None
    if first_num is not None:
        blocks = [(s[0], s[1]) for s in core_s + extra_s]
        orig = sorted(blocks)
        if blocks != orig:
            start, stop = orig[0][0], orig[-1][1]
            body = []
            for a, b in blocks:
                chunk = lines[a:b]
                while chunk and chunk[-1].strip() in ('', '---'): chunk.pop()
                body += chunk + ['', '---', '']
            lines = lines[:start] + body + lines[stop:]
    text = '\n'.join(lines)
    # 앵커 링크 갱신
    def fix(m):
        a = m.group(1)
        return f'](#{anchor_map.get(a, a)})'
    text = re.sub(r'\]\(#([^)]+)\)', fix, text)
    # 목차 재생성
    lines = text.split('\n'); fence = False; heads = []
    for i, l in enumerate(lines):
        if l.lstrip().startswith('```'): fence = not fence; continue
        if not fence and l.startswith('## '): heads.append((i, l[3:].strip()))
    toc_i = next((i for i, t in heads if '목차' in t), None)
    items = []
    for i, t in heads:
        if '목차' in t: continue
        e, rest = split_emoji(t)
        items.append(f'- [{rest}](#{slug(t)})')
    if toc_i is not None:
        j = toc_i + 1
        while j < len(lines) and not lines[j].startswith('## ') and lines[j].strip() != '---': j += 1
        lines = lines[:toc_i+1] + [''] + items + [''] + lines[j:]
    text = '\n'.join(lines).rstrip('\n')
    # 맺음말
    if FOOTER_SUB not in text:
        m = re.search(r'\n<div align="center">\n(.*?)\n</div>\s*$', text, re.S)
        if m and '## ' not in m.group(1):
            inner = m.group(1).rstrip('\n')
            text = text[:m.start()] + '\n<div align="center">\n' + inner + '\n\n' + FOOTER_SUB + '\n\n</div>'
            before = text[:text.rfind('\n<div align="center">')].rstrip()
            if not before.endswith('---'):
                text = before + '\n\n---\n' + text[text.rfind('\n<div align="center">'):]
        else:
            text = text.rstrip().rstrip('-').rstrip() + '\n\n---\n\n<div align="center">\n\n' + FOOTER_SUB + '\n\n</div>'
    text = re.sub(r'\n{3,}', '\n\n', text) + '\n'
    open(path, 'w', encoding='utf-8').write(text)
    # 깨진 내부 링크 보고
    heads_slugs = set()
    fence = False
    for l in text.split('\n'):
        if l.lstrip().startswith('```'): fence = not fence; continue
        if not fence and re.match(r'^#{1,6} ', l): heads_slugs.add(slug(re.sub(r'^#+ ', '', l)))
    broken = sorted({a for a in re.findall(r'\]\(#([^)]+)\)', text) if a not in heads_slugs})
    return broken

if __name__ == '__main__':
    for p in sys.argv[1:]:
        b = run(p)
        print(p, 'broken anchors:', b)
