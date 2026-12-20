import json, os, shutil, re
TPL = os.environ.get('MODULABS_TPL', os.path.expanduser('~/.claude/skills/modulabs-slides/templates/modulabs-red'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'slides')
NAME = 'index'
os.makedirs(OUT + '/assets', exist_ok=True)
shutil.copy(TPL + '/assets/modulabs-logo-white.png', OUT + '/assets/')

t = open(TPL + '/template.html').read()

EXTRA_CSS = r'''
/* ===== deck-specific ===== */
:root{--sp:#1E8A60;--sp-soft:#DDF2E8;--dev-soft:#E8EEF8;--po-ink:#D23C41;--stake:#8a8f9a;--stake-soft:#eceef3;}
.slide{word-break:keep-all;overflow-wrap:break-word;}
.fg{margin:0;background:#fff;border:1.5px solid #e6e1e1;border-radius:16px;padding:22px 24px 18px;display:flex;flex-direction:column;gap:12px;min-width:0;}
.fg svg{display:block;width:100%;height:auto;}
.fg figcaption{font-size:24px;line-height:1.45;color:var(--ink2);border-top:1px solid var(--line);padding-top:12px;}
.fg svg text{font-family:var(--sans);fill:var(--ink);}
.fg svg .b{font-weight:700;} .fg svg .m{fill:var(--ink2);} .fg svg .mono{font-family:var(--mono);font-variant-ligatures:none;}
.fg svg .w{fill:#fff;} .fg svg .c-po{fill:var(--po-ink);} .fg svg .c-dev{fill:var(--navy);} .fg svg .c-sp{fill:var(--sp);} .fg svg .c-no{fill:var(--po-ink);}
.fg svg .bx{fill:#fff;stroke:#cfcaca;stroke-width:2;}
.fg svg .bx2{fill:#f3f3f5;stroke:#cfcaca;stroke-width:2;}
.fg svg .ink{fill:var(--ink);stroke:none;}
.fg svg .po{fill:var(--pink);stroke:var(--red);stroke-width:2.4;}
.fg svg .dev{fill:var(--dev-soft);stroke:var(--navy);stroke-width:2.4;}
.fg svg .sp{fill:var(--sp-soft);stroke:var(--sp);stroke-width:2.4;}
.fg svg .stake{fill:var(--stake-soft);stroke:var(--stake);stroke-width:2.2;}
.fg svg .no{fill:#fff;stroke:var(--red);stroke-width:2.6;stroke-dasharray:10 7;}
.fg svg .dash{stroke-dasharray:9 7;}
.fg svg .fade{opacity:.45;}
.fg svg .sp-loop{fill:none;stroke:var(--sp);stroke-width:3;stroke-dasharray:12 9;}
.fg svg .ln{stroke:var(--ink2);stroke-width:2.6;fill:none;}
.fg svg .ln-d{stroke:#a9adb8;stroke-width:2;fill:none;stroke-dasharray:6 7;}
.fg svg .ln-po{stroke:var(--red);stroke-width:3.2;fill:none;}
.fg svg .ln-dev{stroke:var(--navy);stroke-width:3.2;fill:none;}
.fg svg .ln-sp{stroke:var(--sp);stroke-width:3.2;fill:none;}
.fg svg .ln-no{stroke:var(--red);stroke-width:3;fill:none;stroke-dasharray:10 7;}
.fg svg .dot{fill:var(--sp);}
.dash li{text-wrap:balance;}
.dash li small{font-size:23px;color:var(--ink2);}
/* fill-in templates */
.slots2{display:grid;grid-template-columns:1fr 1fr;gap:30px 56px;background:#fff;border:1.5px solid #e6e1e1;border-radius:16px;padding:34px 40px;}
.slots2 .col{display:flex;flex-direction:column;gap:26px;}
.srow{display:flex;align-items:center;flex-wrap:wrap;gap:6px 14px;}
.sl{display:flex;flex-direction:column;align-items:flex-start;gap:6px;}
.sl small{font-size:22px;color:var(--ink2);}
.sl b{font-size:30px;align-self:flex-start;font-weight:700;background:var(--pink);padding:6px 16px;border-radius:8px;}
.srow .pt{font-size:30px;font-weight:700;}
.before{display:flex;align-items:center;gap:22px;font-size:28px;}
.before .plain{background:#fff;border:1.5px solid #ddd6d6;border-radius:10px;padding:10px 22px;}
.before .arr{color:var(--ink2);font-weight:700;font-family:var(--sans);font-size:28px;letter-spacing:0;}
/* roadmap */
.qgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;}
.q{background:#fff;border:1.5px solid #e2dddd;border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:12px;}
.q h3{margin:0;font-family:var(--mono);font-size:34px;text-align:center;background:#f1eeee;border-radius:8px;padding:4px 0;}
.q.now{border:3px dashed var(--ink);}
.q.now h3{background:var(--ink);color:#fff;}
.q div{font-size:25px;line-height:1.42;background:var(--bg);border-radius:10px;padding:12px 16px;}
/* cards */
.cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;}
.cards2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:30px;}
.cd{background:#fff;border:1.5px solid #e2dddd;border-radius:14px;padding:22px 26px;display:flex;flex-direction:column;gap:10px;}
.cd h3{margin:0;font-size:29px;font-weight:700;line-height:1.35;}
.cd p{margin:0;font-size:23px;line-height:1.5;color:var(--ink2);text-wrap:pretty;}
.cd.big{padding:34px 40px;gap:16px;}
.cd.big h3{font-size:40px;}
.cd.big p{font-size:28px;color:var(--ink);}
.cd.po{border:3px solid var(--red);} .cd.dev{border:3px solid var(--navy);}
.tag{align-self:flex-start;font-size:22px;font-weight:700;padding:3px 14px;border-radius:30px;}
.tag.po{background:var(--pink);color:var(--po-ink);} .tag.dev{background:var(--dev-soft);color:var(--navy);}
.tag.sp{background:var(--sp-soft);color:var(--sp);} .tag.stake{background:var(--stake-soft);color:var(--ink2);}
.tag.sm,.tag.n{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink);}
.lg{display:flex;flex-wrap:wrap;gap:8px 28px;font-size:23px;color:var(--ink2);}
.lg span{display:inline-flex;align-items:center;gap:10px;}
.lg i{width:24px;height:24px;border-radius:6px;border:2.4px solid;flex:none;}
.lg i.po{background:var(--pink);border-color:var(--red);} .lg i.dev{background:var(--dev-soft);border-color:var(--navy);}
.lg i.sp{background:var(--sp-soft);border-color:var(--sp);} .lg i.stake{background:var(--stake-soft);border-color:var(--stake);}
.lg i.no{background:#fff;border-color:var(--red);border-style:dashed;} .lg i.ink{background:var(--ink);border-color:var(--ink);}
.c-po{color:var(--po-ink);} .c-dev{color:var(--navy);}
.note.sp{border-left-color:var(--sp);} .note.sp b{color:var(--sp);}
/* summary table */
.sum{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;font-size:23px;}
.sum th,.sum td{text-align:left;padding:9px 18px;border-bottom:1px solid var(--line);line-height:1.3;}
.sum th{background:#f1eeee;font-size:22px;color:var(--ink2);font-weight:500;}
.sum tr:last-child td{border-bottom:none;}
.sum td:first-child{font-weight:700;white-space:nowrap;}
.sum td.n{font-size:22px;color:var(--ink2);white-space:nowrap;}
.sum .tag{font-size:22px;padding:1px 12px;}
.cover .cv-sub{position:absolute;left:100px;color:#fff;font-family:var(--sans);font-weight:500;font-size:34px;line-height:1.5;}
'''
t = t.replace('/* ===== EDIT MODE + PRESENTER NOTES', EXTRA_CSS + '\n/* ===== EDIT MODE + PRESENTER NOTES', 1)

SPRITE = '''  <svg data-sprite width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="18" markerHeight="18" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path fill="#5b5b62" d="M0,0 L10,5 L0,10 z"/></marker>
    <marker id="ah-po" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="20" markerHeight="20" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path fill="#F7585C" d="M0,0 L10,5 L0,10 z"/></marker>
    <marker id="ah-dev" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="20" markerHeight="20" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path fill="#31538F" d="M0,0 L10,5 L0,10 z"/></marker>
    <marker id="ah-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="20" markerHeight="20" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path fill="#1E8A60" d="M0,0 L10,5 L0,10 z"/></marker>
    <marker id="ah-no" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="20" markerHeight="20" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path fill="#F7585C" d="M0,0 L10,5 L0,10 z"/></marker>
  </defs></svg>'''

DECO = '''<div class="deco reveal d2">
      <div class="sq sq1"></div><div class="sq sq2"></div>
      <div class="dia"><svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4Z"/></svg></div>
      <svg class="sqg" width="150" height="90" viewBox="0 0 150 90" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3" stroke-linecap="round"><path d="M8 70 C40 30 60 95 95 55 C115 32 130 50 142 38"/></svg>
    </div>'''

# ---------- svg helpers (coordinates are CSS px at scale ~1) ----------
def R(x, y, w, h, c='bx', rx=10, extra=''):
    return f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"{extra}/>'

def T(x, y, s, size=26, c='', a='start', extra=''):
    an = f' text-anchor="{a}"' if a != 'start' else ''
    cl = f' class="{c}"' if c else ''
    return f'<text x="{x}" y="{y}" font-size="{size}"{cl}{an}{extra}>{s}</text>'

def P(d, c='ln', m=None):
    mk = f' marker-end="url(#{m})"' if m else ''
    return f'<path class="{c}" d="{d}"{mk}/>'

def BT(x, y, w, h, title, sub=None, c='bx', ts=28, ss=24, tc='b', sc='m', rx=12):
    """box with centered title (+ optional sub line)"""
    cx = x + w / 2
    s = R(x, y, w, h, c, rx)
    if sub is None:
        s += T(cx, y + h / 2 + ts * 0.35, title, ts, tc, 'middle')
    else:
        s += T(cx, y + h / 2 - 8, title, ts, tc, 'middle')
        s += T(cx, y + h / 2 + ss * 1.3, sub, ss, sc, 'middle')
    return s

def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>'

def fig(svg_s, cap=None, cls='', style=''):
    st = f' style="{style}"' if style else ''
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="fg {cls}"{st}>{svg_s}{c}</figure>'

def head(ct, title, sub=None):
    s = f'<div class="watermark"></div>\n    <div class="shead"><div class="eyebrow">{ct}</div><div class="stitle">{title}</div>'
    if sub:
        s += f'<div class="ssub">{sub}</div>'
    return s + '</div>'

S = []

def slide(ct, title, body, note, pad_style=''):
    S.append((f'''  <section class="slide" data-ct="{ct}">
    {head(ct, title)}
    <div class="pad"{(' style="' + pad_style + '"') if pad_style else ''}>
{body}
    </div>
  </section>''', title, note))

# ================= 1 cover =================
S.append((f'''  <section class="slide cover active">
    <div class="logo-w"></div>
    <h1 class="cv reveal d1">스크럼<br>한 바퀴</h1>
    <div class="cv-sub reveal d2" style="top:466px;">비전에서 스프린트까지,<br>긴 계획을 쪼개고 짧게 반복하는 방법</div>
    <div class="cv-pills reveal d3"><span>Scrum</span><span>스프린트</span><span>백로그</span></div>
    {DECO}
  </section>''', '표지', '오늘은 스크럼을 한 바퀴 돌아봐요. 예시는 가상의 「포포 제국」 원정대예요. 비전은 우주 정복, 첫 분기 목표는 지구 정복, 첫 스프린트 목표는 한국 정복이에요. 긴 계획을 점점 작게 쪼개는 모습을 이 예시로 따라가 봐요.\n\n개념 설명은 유튜브 채널 「일하는 우리(working us,)」의 스크럼 영상 시리즈를 참고했고, 예시 문구와 숫자는 이 저장소를 위해 새로 만들었어요.'))

# ================= 2 contents =================
S.append((f'''  <section class="slide cover">
    <div class="logo-w"></div>
    <div class="ctitle">Contents</div>
    <div class="clist">
      <div class="ci reveal d1"><b>Chapter 01</b><span>큰 그림</span></div>
      <div class="ci reveal d2"><b>Chapter 02</b><span>계획 세우기 · 1~3단계</span></div>
      <div class="ci reveal d3"><b>Chapter 03</b><span>일정 잡기 · 4~5단계</span></div>
      <div class="ci reveal d4"><b>Chapter 04</b><span>스프린트 · 6~7단계</span></div>
    </div>
    {DECO.replace('<svg class="sqg"', '<svg style="display:none" class="sqg"')}
  </section>''', 'Contents', '순서는 네 가지예요.\n\n먼저 스크럼 전체의 큰 그림을 보고, 비전·로드맵·프로덕트 백로그·유저 스토리로 계획을 세우는 법, 플래닝 포커와 릴리즈 플래닝으로 일정을 잡는 법, 마지막으로 스프린트 하나가 어떻게 돌아가는지 봐요.'))

# ================= 01 큰 그림 =================
C1 = '01 · 큰 그림'

# --- F1 periods ---
b = ''
rows = [(10, '비전', '3~5년'), (160, '로드맵', '1년 · 분기별'), (310, '프로덕트 백로그', '3개월 할 일'), (460, '스프린트', '보통 2주')]
for y, a, s2 in rows:
    b += T(0, y + 30, a, 30, 'b') + T(0, y + 69, s2, 24, 'm')
X0, X1, H = 320, 1660, 70
def cells(y, n, labels, first='ink', rest='bx', size=26, mono=False, fade_from=None, tail=None):
    out = ''
    span = X1 - X0 - (tail or 0)
    cw = span / n
    for i in range(n):
        x = X0 + i * cw
        c = first if i == 0 else rest
        f = fade_from is not None and i >= fade_from
        cls = (c + (' dash fade' if f else ''))
        out += R(round(x + 3, 1), y, round(cw - 6, 1), H, cls, 8)
        tc = 'w b' if c == 'ink' else ('m' if f else '')
        if mono:
            tc += ' mono'
        out += T(round(x + cw / 2, 1), y + H / 2 + size * 0.35, labels[i], size, tc.strip(), 'middle')
    if tail:
        x = X1 - tail
        out += R(x + 3, y, tail - 6, H, 'bx dash fade', 8) + T(x + tail / 2, y + H / 2 + 9, '…', 26, 'm', 'middle')
    return out, cw
c1, w1 = cells(10, 5, ['1년째', '2년째', '3년째', '4년째', '5년째'], fade_from=3)
c2, w2 = cells(160, 4, ['Q1', 'Q2', 'Q3', 'Q4'], size=30, mono=True)
c3, w3 = cells(310, 6, [f'스프린트 {i}' for i in range(1, 7)], rest='sp', tail=140)
c4, w4 = cells(460, 10, [f'{i}일' for i in range(1, 11)], first='sp', rest='sp', size=24, mono=True)
b += c1 + c2 + c3 + c4
for (y, cw) in [(10, w1), (160, w2), (310, w3)]:
    b += P(f'M{X0 + 3},{y + H} L{X0 + 3},{y + 150}', 'ln-d') + P(f'M{X0 + cw - 3:.1f},{y + H} L{X1 - 3},{y + 150}', 'ln-d')
F1 = svg(1660, 540, '비전 3~5년에서 첫 1년이 로드맵, 로드맵의 1분기가 3개월짜리 프로덕트 백로그, 그 3개월이 2주 스프린트 여러 개, 스프린트 하나가 평일 10일로 쪼개지는 그림', b)
slide(C1, '긴 계획을 점점 <span class="k">짧은 단위로</span> 쪼개요',
      '      ' + fig(F1, '검게 칠한 칸이 다음 줄에서 쪼개지고, 흐린 점선 칸은 기간에 따라 없을 수도 있어요. 2주 스프린트는 평일 10일이에요.', 'reveal d1'),
      '스크럼은 긴 목표를 점점 짧은 단위로 쪼갠 다음, 짧은 기간을 계속 반복하며 일하는 방법이에요.\n\n비전은 3~5년 목표예요. 그 가운데 첫 1년을 분기별로 나눈 것이 로드맵이고, 로드맵의 1분기, 즉 앞으로 3개월 동안 할 일을 적은 목록이 프로덕트 백로그예요. 이 3개월을 보통 2주짜리 스프린트로 나누면 6~7개가 생겨요.\n\n스프린트 길이는 1주에서 1달 사이에서 팀이 정해요. 2주 스프린트라면 평일 10일이고, 스프린트가 진행되는 동안 매일 데일리 스크럼을 해요.\n\n흐린 점선 칸은 기간에 따라 없을 수도 있는 칸이에요. 비전이 3년이면 4·5년째는 없어요.')

# --- F2 flow ---
b = ''
top = [('비전', '3~5년 목표'), ('로드맵', '1년 · 분기별'), ('프로덕트 백로그', '3개월 할 일 목록'), ('릴리즈 플래닝', '3개월 일정')]
for i, (a, s2) in enumerate(top):
    x = i * 433
    b += BT(x, 0, 361, 100, a, s2, 'bx', 30, 24)
    if i < 3:
        b += P(f'M{x + 361},50 H{x + 429}', 'ln', 'ah')
b += R(2, 196, 1656, 440, 'sp-loop', 30)
b += T(1626, 240, '스프린트 · 반복', 28, 'b c-sp', 'end')
b += P('M1515,100 V150 H240 V262', 'ln', 'ah')
b += T(880, 138, '스프린트 시작', 24, 'm', 'middle')
row1 = [('스프린트 플래닝', '첫날 · 팀원 모두', 'bx'), ('스프린트 백로그', '이번 스프린트 할 일', 'bx'), ('스프린트 진행', '매일 데일리 스크럼', 'sp')]
xs = [40, 630, 1220]
for x, (a, s2, c) in zip(xs, row1):
    b += BT(x, 266, 400, 110, a, s2, c, 30, 24)
row2 = [('회고', '팀원끼리 일하는 방식', 'bx'), ('스프린트 리뷰', '이해관계자와 결과 보기', 'stake'), ('결과물', '전에 없던 결과', 'bx')]
for x, (a, s2, c) in zip(xs, row2):
    b += BT(x, 496, 400, 110, a, s2, c, 30, 24)
b += P('M440,321 H626', 'ln', 'ah') + P('M1030,321 H1216', 'ln', 'ah')
b += P('M1420,376 V492', 'ln', 'ah') + T(1440, 443, '마지막 날', 24, 'm')
b += P('M1220,551 H1034', 'ln', 'ah') + P('M630,551 H444', 'ln', 'ah')
b += P('M240,496 V380', 'ln-sp', 'ah-sp') + T(262, 443, '다음 스프린트', 24, 'b c-sp')
F2 = svg(1660, 640, '비전, 로드맵, 프로덕트 백로그, 릴리즈 플래닝을 거친 뒤 스프린트 플래닝, 스프린트 백로그, 스프린트 진행, 결과물, 스프린트 리뷰, 회고가 반복되는 흐름', b)
slide(C1, '계획을 세운 다음, <span class="k">스프린트를 반복</span>해요',
      '      ' + fig(F2, '<div class="lg"><span style="font-weight:700;color:var(--ink)">이 덱의 색</span><span><i class="po"></i>프로덕트 오너</span><span><i class="dev"></i>개발팀</span><span><i class="sp"></i>스프린트</span><span><i class="stake"></i>이해관계자</span><span><i class="no"></i>하면 안 되는 것</span><span><i class="ink"></i>지금 보는 부분</span></div>', 'reveal d1'),
      '스크럼의 흐름을 한 장에 그렸어요. 그림 아래에 이 덱에서 쓰는 색을 모아 두었어요. 이 그림에는 초록과 회색만 나오고, 나머지 색은 뒤의 그림에서 나와요.\n\n위쪽 네 칸은 스프린트를 시작하기 전에 세우는 계획이에요. 비전은 상황이 바뀌면 다시 세우고, 프로덕트 백로그는 스프린트 중에도 다듬어요.\n\n그다음부터는 초록 점선 안을 반복해요. 첫날 스프린트 플래닝에서 이번 스프린트의 할 일인 스프린트 백로그를 만들고, 스프린트를 진행하는 동안 매일 데일리 스크럼을 해요. 마지막 날에는 결과물을 놓고 이해관계자와 스프린트 리뷰를 하고, 팀원끼리 회고를 한 뒤 다음 스프린트로 넘어가요.')

# ================= 02 계획 세우기 =================
C2a = '02 · 계획 세우기 · 1단계 비전'
pitch = [
    ('① 업종 · 제품 · 프로젝트 카테고리', '우주 정복 프로젝트', '에 해당하는'),
    ('② 업종 · 제품 · 프로젝트 이름', '포포 원정대', '는'),
    ('③ X라는 필요 혹은 X라는 문제', '행성이 좁아 매일 심심해하곤', '하는'),
    ('④ 주요 고객', '포포 제국 황제', '에게'),
    ('⑤ 대안적인 해결책이나 경쟁사', '옆 은하의 무력 침공 제국', '과 달리'),
    ('⑥ 차별성', '총 한 방 없이 마음부터 사로잡는 정복 작전', '을 갖고'),
    ('⑦ 핵심 가치', '온 우주가 스스로 포포 편이 되는 경험', '을 제공합니다.'),
]
def srow(l, v, p):
    return f'<div class="sl"><small>{l}</small><div class="srow"><b>{v}</b><span class="pt">{p}</span></div></div>'
left = ''.join(srow(*r) for r in pitch[:4])
right = ''.join(srow(*r) for r in pitch[4:])
slide(C2a, '팀의 3~5년 목표를 <span class="k">한 문장</span>으로 적어요',
      f'''      <div class="note reveal d1">비전을 세우는 방법 가운데 하나인 <b>엘리베이터 피치</b>예요. 엘리베이터를 타고 올라가는 짧은 시간에 소개할 수 있는 비전이라는 뜻이에요.</div>
      <div class="slots2 reveal d2"><div class="col">{left}</div><div class="col">{right}</div></div>''',
      '1단계는 비전이에요. 팀의 3~5년 목표를 한 문장으로 적어요.\n\n세우는 방법은 여러 가지이고, 그중 하나가 엘리베이터 피치예요. 엘리베이터를 타고 올라가는 짧은 시간 안에 소개할 수 있는 비전이라는 뜻이에요.\n\n포포 원정대의 비전은 우주 정복이에요. 왼쪽 위에서부터 번호 순서대로 읽으면 이렇게 돼요. 우주 정복 프로젝트에 해당하는 포포 원정대는 행성이 좁아 매일 심심해하곤 하는 포포 제국 황제에게, 옆 은하의 무력 침공 제국과 달리 총 한 방 없이 마음부터 사로잡는 정복 작전을 갖고 온 우주가 스스로 포포 편이 되는 경험을 제공합니다.')

# --- F3 reasons ---
b = ''
# panel 1
b += T(0, 38, '① 엉뚱한 방향으로 가지 않게', 30, 'b')
b += BT(0, 66, 520, 70, '제국 비전 → 팀 비전', None, 'bx2', 28, tc='')
b += P('M150,136 V218', 'ln', 'ah') + P('M420,136 V218', 'ln-no', 'ah-no')
b += BT(0, 222, 300, 70, '정복 작전 세우기', None, 'bx', 28, tc='b')
b += BT(330, 222, 190, 70, '우주 관광', None, 'no', 28, tc='')
b += T(498, 196, '✕', 32, 'b c-no', 'end')
b += T(0, 380, '정복 제국의 원정대라고 해서 마음대로', 24, 'm') + T(0, 414, '우주 관광 여행사를 차릴 수는 없어요', 24, 'm')
# panel 2
X = 570
b += T(X, 38, '② 내 일의 의미를 알게', 30, 'b')
b += R(X, 66, 520, 100, 'ink', 12)
b += T(X + 260, 108, '팀 비전: 온 우주가 스스로', 26, 'w', 'middle') + T(X + 260, 146, '포포 편이 되게 하기', 26, 'w', 'middle')
b += P(f'M{X + 260},220 V172', 'ln', 'ah')
b += BT(X, 222, 520, 70, '팬클럽 굿즈 문구 다듬기', None, 'bx2', 28, tc='')
b += T(X, 380, '“이걸 왜 하지?” 싶은 일도', 24, 'm') + T(X, 414, '비전에 비추면 의미가 보여요', 24, 'm')
# panel 3
X = 1140
b += T(X, 38, '③ 무엇부터 할지 정하게', 30, 'b')
b += BT(X, 66, 520, 70, '팀 비전', None, 'ink', 28, tc='w b')
b += P(f'M{X + 30},136 V{150 + 2 * 58 + 24}', 'ln')
for i, s2 in enumerate(['남극 펭귄 정복', '다음 정복지 추천', 'AI 통역기']):
    y = 150 + i * 58
    b += BT(X + 80, y, 440, 48, s2, None, 'bx2', 25, tc='', rx=8)
    b += P(f'M{X + 30},{y + 24} H{X + 76}', 'ln', 'ah')
b += T(X, 380, '하고 싶은 일이 많을 때', 24, 'm') + T(X, 414, '비전으로 시작점을 골라요', 24, 'm')
F3 = svg(1660, 424, '비전을 먼저 세워야 하는 이유 세 가지: 엉뚱한 방향으로 가지 않게, 내 일의 의미를 알게, 무엇부터 할지 정하게', b)
slide(C2a, '비전을 먼저 세우는 <span class="k">이유</span> 세 가지',
      '      ' + fig(F3, None, 'reveal d1') + '\n      <div class="note reveal d2">비전은 한 번 세우면 못 바꾸는 것이 아니에요. 시장이나 상황이 바뀌면 언제든 <b>유연하게 다시 세워요.</b></div>',
      '비전을 먼저 세워야 하는 이유는 세 가지예요.\n\n첫째, 엉뚱한 방향으로 가지 않게 해 줘요. 팀 비전은 회사 비전에서 나와요. 이 예시에서는 포포 제국의 비전에서 나와요. 정복 제국의 원정대라고 해서 내 마음대로 우주 관광 여행사를 차릴 수는 없어요.\n\n둘째, 내 일의 의미를 알게 해 줘요. 팬클럽 굿즈 문구를 다듬는 일이 왜 필요한지 의문이 들어도, 온 우주가 스스로 포포 편이 되게 한다는 비전에 비추면 의미가 보여요.\n\n셋째, 무엇부터 할지 정하게 해 줘요. 남극 펭귄 정복, 다음 정복지 추천, AI 통역기처럼 하고 싶은 일이 많을 때 비전이 시작점을 골라 줘요.\n\n그리고 비전은 시장이나 상황이 바뀌면 언제든 유연하게 다시 세워요.')

C2b = '02 · 계획 세우기 · 2단계 로드맵'
Q = [
    ('Q1 지구 정복', ['한국 정복하기', '아시아·유럽 정복하기', '나머지 대륙 정복하기']),
    ('Q2 달·화성 정복', ['달에 전진 기지 세우기', '화성 먼지 폭풍 길들이기', '지구-화성 셔틀 운행하기']),
    ('Q3 목성·토성 정복', ['목성 위성 네 개 정복하기', '토성 고리에 휴게소 열기', '소행성대에 보급 기지 세우기']),
    ('Q4 태양계 정복', ['태양계 정복 선포식 열기', '알파 센타우리 정찰하기', '우주 공용어 포포어 보급하기']),
]
qg = ''.join(f'<div class="q{" now" if i == 0 else ""}"><h3>{q}</h3>' + ''.join(f'<div>{it}</div>' for it in items) + '</div>' for i, (q, items) in enumerate(Q))
slide(C2b, '1년 목표를 분기마다 <span class="k">굵직한 일 3개</span>로 적어요',
      f'''      <div class="qgrid reveal d1">{qg}</div>
      <div class="note reveal d2">점선으로 묶은 <b>Q1 지구 정복</b>, 즉 앞으로 3개월 동안 할 일이 다음 장의 프로덕트 백로그가 돼요.</div>''',
      '2단계 앞부분은 로드맵이에요. 비전의 첫 1년을 분기별로 나누고, 분기마다 굵직한 일을 3개 정도 적어요. 포포 원정대는 우주 정복의 첫해를 Q1 지구, Q2 달과 화성, Q3 목성과 토성, Q4 태양계로 나눴어요.\n\n표는 단순하지만, 이렇게 단순하게 만들려면 리서치와 회의를 충분히 거쳐야 해요.\n\n이 가운데 1분기가 다음 장에서 볼 프로덕트 백로그로 이어져요.')

# --- F4 product backlog ---
C2c = '02 · 계획 세우기 · 2단계 프로덕트 백로그'
b = ''
b += P('M14,560 V44', 'ln', 'ah')
b += T(40, 30, '우선순위 높음 · 자세히', 24, 'm')
b += R(40, 44, 600, 196, 'bx', 12)
b += T(64, 90, '한국 정복하기 (Sprint 1)', 28, 'b')
b += T(84, 136, '└ 한국어 통역기 만들기', 25)
b += T(84, 176, '└ 지구인 변장 키트 만들기', 25)
b += T(84, 216, '└ 포포 제국 팬클럽 가입 받기', 25)
b += R(40, 256, 600, 64, 'bx', 12) + T(64, 297, '아시아 정복: 집결 알림, 진행률 보고', 26)
b += R(40, 334, 600, 64, 'bx', 12) + T(64, 375, '유럽 정복: 소개 페이지, 다음 정복지 추천', 26)
b += R(40, 412, 600, 54, 'bx dash fade', 12) + T(64, 448, '나중에 하거나 안 할 수도 있는 일', 24, 'm')
b += R(40, 478, 600, 54, 'bx dash fade', 12) + T(64, 512, '…', 24, 'm')
b += T(40, 572, '우선순위 낮음 · 두루뭉술해도 돼요', 24, 'm')
# PO and stakeholders
b += T(900, 30, '소통하는 사람들', 24, 'm', 'middle')
b += BT(700, 50, 100, 60, '팀원', None, 'dev', 25, tc='', rx=10)
b += BT(815, 50, 100, 60, '고객', None, 'stake', 25, tc='', rx=10)
b += BT(930, 50, 175, 60, '의사결정권자', None, 'stake', 25, tc='', rx=10)
b += P('M750,110 L850,246') + P('M865,110 L893,246') + P('M1017,110 L945,246')
b += R(740, 250, 320, 80, 'po', 40) + T(900, 300, '프로덕트 오너', 30, 'b c-po', 'middle')
b += P('M662,44 V532', 'ln-po') + P('M740,290 H668', 'ln-po', 'ah-po')
b += T(900, 378, '넣고, 순서를 정하고,', 25, 'b c-po', 'middle') + T(900, 414, '다시 자세히 써요', 25, 'b c-po', 'middle')
b += T(900, 478, '혼자 정하지 않고', 24, 'm', 'middle') + T(900, 512, '소통한 결과를 반영해요', 24, 'm', 'middle')
F4 = svg(1110, 584, '포포 원정대의 1분기(지구 정복) 프로덕트 백로그. 위쪽 할 일은 자세하게, 아래쪽 할 일은 두루뭉술하게 적고, 프로덕트 오너가 팀원·고객·의사결정권자와 소통해서 관리하는 그림', b)
slide(C2c, '3개월 할 일을 <span class="k">우선순위대로</span> 한 줄로 세워요',
      f'''      <div class="grid2" style="grid-template-columns:1162px 1fr;gap:40px;align-items:center;">
        {fig(F4, None, 'reveal d1')}
        <ul class="dash reveal d2">
          <li>우선순위대로 한 줄<small>당장 하거나 중요한 일은 위에, 나중에 해도 되는 일은 아래에 둬요</small></li>
          <li>위는 자세히, 아래는 대강<small>위쪽은 바로 시작할 수 있게 자세히 쓰고, 아래쪽은 두루뭉술해도 괜찮아요</small></li>
          <li>주인은 프로덕트 오너<small>업무 시간 대부분을 이 목록 관리에 써요. 결정은 프로덕트 오너가 하지만 혼자 정하지는 않아요</small></li>
        </ul>
      </div>''',
      '2단계 뒷부분은 프로덕트 백로그예요. 로드맵의 1분기, 즉 앞으로 3개월 동안 할 일을 우선순위대로 한 줄로 세운 목록이에요.\n\n지금 당장 하거나 중요한 일은 위에, 나중에 해도 되는 일은 아래에 둬요. 위쪽 할 일은 바로 시작할 수 있게 자세히 써요. 포포 원정대라면 1분기 목표가 지구 정복이므로, 맨 위의 한국 정복하기 아래에 한국어 통역기, 지구인 변장 키트, 팬클럽 가입 받기 같은 하위 할 일을 자세히 적어요. 아래쪽은 두루뭉술해도 괜찮아요.\n\n이 목록의 주인은 프로덕트 오너예요. 업무 시간 대부분을 이 목록을 관리하는 데 쓰고, 할 일을 넣고 순서를 정하고 다시 자세히 써요. 결정은 프로덕트 오너가 하지만, 팀원, 고객, 의사결정권자와 소통한 결과를 반영하고 혼자 정하지는 않아요.')

# --- user story ---
C2d = '02 · 계획 세우기 · 3단계 유저 스토리'
us = [('고객 / 사용자 (누가)', '아시아 곳곳에 흩어진 정찰병', '은'),
      ('목적 / 목표 (왜)', '바쁜 임무 중에도 집결 시각을 놓치지 않기', '위해서'),
      ('필요 / 욕구 (무엇을)', '집결 30분 전에 알림을 받기', '를 원한다.')]
usr = ''.join(srow(*r) for r in us)
slide(C2d, '할 일을 <span class="k">누가, 왜, 무엇을</span> 원하는지로 바꿔 적어요',
      f'''      <div class="before reveal d1"><span class="plain">귀환 신호 만들기</span><span class="arr">→ 유저 스토리로 바꾸면</span></div>
      <div class="slots2 reveal d1" style="grid-template-columns:1fr;padding:28px 40px;"><div class="col" style="gap:20px;">{usr}</div></div>
      <div class="cards3 reveal d2">
        <div class="cd"><h3>① 고객 관점이 따라와요</h3><p>할 일 자체가 고객 입장에서 쓰여 있어서, 일하는 내내 고객의 눈으로 생각해요.</p></div>
        <div class="cd"><h3>② 더 나은 방식을 찾아요</h3><p>귀환 신호 버튼만 만들려다가, 고객이 곳곳에 흩어진 정찰병이라는 점을 떠올리고 집결 전 알림을 더해요.</p></div>
        <div class="cd"><h3>③ 기획안 대신 소통해요</h3><p>애자일은 문서보다 소통을 중시해요. 유저 스토리를 적고 결과물을 보여 주는 편이 더 빨라요.</p></div>
      </div>''',
      '3단계는 유저 스토리예요. 스크럼에서는 프로덕트 백로그의 할 일을 유저 스토리 형식으로 적기를 권해요.\n\n귀환 신호 만들기를 바꾸면, 아시아 곳곳에 흩어진 정찰병은 바쁜 임무 중에도 집결 시각을 놓치지 않기 위해서 집결 30분 전에 알림을 받기를 원한다, 가 돼요.\n\n효과는 세 가지예요. 할 일 자체가 고객 입장에서 쓰여 있어서 일하는 내내 고객의 눈으로 생각하게 돼요. 그러다 보면 더 나은 방식을 찾아요. 처음에는 귀환 신호 버튼만 만들려 했지만, 고객이 곳곳에 흩어진 정찰병이라는 점을 떠올리고 집결 전 알림을 더하는 식이에요. 마지막으로 애자일은 문서보다 소통을 중시해서, 긴 기획안 대신 유저 스토리를 적어 두고 실제 결과물을 보여 주며 일하는 편이 더 빨라요.', pad_style='gap:26px;')

# ================= 03 일정 잡기 =================
C3a = '03 · 일정 잡기 · 4단계 플래닝 포커'
b = ''
cards = ['1/2', '1', '2', '3', '5', '8', '13']
x0 = (1660 - (7 * 110 + 6 * 26)) / 2
for i, c in enumerate(cards):
    x = x0 + i * 136
    b += R(x, 0, 110, 120, 'bx', 12) + T(x + 55, 76, c, 38 if c == '1/2' else 46, 'b mono', 'middle')
b += T(x0 + 7 * 136 + 4, 70, '…', 30, 'm')
b += T(830, 166, '카드 숫자 = 작업 일수 · 1/2 = 반나절 · 3부터는 앞의 두 숫자를 더한 값(피보나치 수열)', 24, 'm', 'middle')
# junior / senior
b += T(0, 268, '카드 내기', 28, 'b')
b += R(200, 206, 100, 110, 'dev', 12) + T(250, 276, '8', 44, 'b mono', 'middle') + T(250, 346, '주니어', 24, 'm', 'middle')
b += R(330, 206, 100, 110, 'dev', 12) + T(380, 276, '2', 44, 'b mono', 'middle') + T(380, 346, '시니어', 24, 'm', 'middle')
b += P('M450,261 H546', 'ln', 'ah')
b += BT(552, 211, 500, 100, '왜 8일? 왜 2일?', '걱정 · 경험 · 지식을 나눠요', 'bx2', 30, 24)
b += P('M1052,261 H1148', 'ln', 'ah')
b += BT(1154, 211, 300, 100, '합의', '다음 할 일로', 'bx', 30, 24)
b += P('M0,376 H1660', 'ln-d')
# relative estimation
b += T(0, 470, '상대 추정', 28, 'b')
b += T(200, 420, '이미 해 본 일', 24, 'm')
b += BT(200, 434, 110, 60, '2일', None, 'bx2', 26, tc='mono', rx=8) + BT(316, 434, 165, 60, '3일', None, 'bx2', 26, tc='mono', rx=8)
b += T(530, 476, '≈', 40, 'b', 'middle')
b += T(580, 420, '새 할 일', 24, 'm')
b += BT(580, 434, 275, 60, '5일', None, 'ink', 28, tc='w b mono', rx=8)
b += T(880, 474, '“그럼 5일쯤?”', 26, 'm')
F5 = svg(1660, 500, '플래닝 포커 카드 1/2, 1, 2, 3, 5, 8, 13. 주니어가 8, 시니어가 2를 내면 이유를 이야기하고 합의해요. 아래는 2일짜리와 3일짜리 일을 합친 만큼 새 일이 5일 걸릴 것이라고 추정하는 그림', b)
slide(C3a, '할 일마다 <span class="k">며칠 걸릴지</span> 카드로 추정해요',
      '      ' + fig(F5, '정확히 며칠인지보다 다른 일과 비교해서 묻는 편이 답하기 쉬워요. 숫자가 건너뛰는 이유도 이렇게 상대적으로 추정하기 위해서예요.', 'reveal d1') + '\n      <div class="note reveal d2">플래닝 포커는 <b>데드라인이 아니에요.</b> 어디까지나 추정이고 절대적인 약속이 아니어서, 상황에 따라 언제든 바뀔 수 있어요.</div>',
      '4단계는 플래닝 포커예요. 프로덕트 백로그의 할 일마다 며칠이 걸릴지 팀 전체가 카드로 추정해요.\n\n카드의 숫자는 작업 일수이고, 1/2은 반나절이에요. 1, 2, 3, 5, 8, 13에서 3부터는 앞의 두 숫자를 더한 값이에요.\n\n각자 카드를 내요. 주니어가 8을, 시니어가 2를 냈다면 왜 그렇게 생각했는지 이야기해요. 이 과정에서 걱정, 경험, 지식이 오가고, 합의가 되면 다음 할 일로 넘어가요.\n\n숫자가 건너뛰는 이유는 상대적으로 추정하기 위해서예요. 정확히 며칠인지 묻는 것보다, 이미 해 본 2일짜리와 3일짜리 일을 합친 만큼이니 5일쯤이라고 비교하는 편이 훨씬 답하기 쉬워요.\n\n그리고 플래닝 포커는 데드라인이 아니에요. 추정일 뿐이고 상황에 따라 언제든 바뀔 수 있어요.')

C3b = '03 · 일정 잡기 · 5단계 릴리즈 플래닝'
b = ''
b += R(2, 2, 1656, 196, 'bx2 dash', 16)
b += T(30, 46, '프로덕트 백로그', 28, 'b')
b += T(1630, 46, '숫자 = 플래닝 포커로 추정한 작업 일수', 24, 'm', 'end')
days = [3, 3, 2, 2, 5, 1, 8]
pcx = []
for i, d in enumerate(days):
    x = 30 + i * 233
    pcx.append(x + 100)
    b += R(x, 70, 200, 56, 'bx', 28) + T(x + 100, 106, '유저 스토리', 24, '', 'middle')
    b += T(x + 100, 172, f'{d}일', 30, 'b mono', 'middle')
targets = [120, 265, 410, 700, 930, 1270, 1460]
for cx, tx in zip(pcx, targets):
    b += P(f'M{cx},198 L{tx},282', 'ln-sp', 'ah-sp')
for i, x in enumerate([30, 580, 1130]):
    b += BT(x, 286, 470, 72, f'스프린트 {i + 1} · {["한국", "아시아", "유럽"][i]} 정복', None, 'sp', 30, tc='b', rx=10)
b += T(1656, 334, '…', 30, 'm', 'end')
for x, s2 in zip([265, 815, 1365], ['3+3+2 = 8일', '2+5 = 7일', '1+8 = 9일']):
    b += T(x, 408, s2, 28, 'mono', 'middle')
F6 = svg(1660, 420, '프로덕트 백로그의 유저 스토리 일곱 개(3, 3, 2, 2, 5, 1, 8일)를 스프린트 1에 3·3·2일, 스프린트 2에 2·5일, 스프린트 3에 1·8일로 나눠 넣는 그림', b)
slide(C3b, '추정한 할 일을 <span class="k">3개월의 스프린트</span>에 나눠 넣어요',
      f'''      <div class="cards3 reveal d1">
        <div class="cd"><span class="tag n">첫째</span><h3>스프린트 기간 정하기</h3><p>보통 2주로 시작해요. 1주는 미팅이 너무 잦고, 3주&nbsp;이상은 피드백 주기가 길어요.</p></div>
        <div class="cd"><span class="tag n">둘째</span><h3>스프린트마다 일할 날 세기</h3><p>공휴일과 미리 정해진 동료의 휴가를 빼고 세요.</p></div>
        <div class="cd"><span class="tag n">셋째</span><h3>할 일을 스프린트에 넣기</h3><p>할 일마다 걸리는 시간을 이미 알아서 어렵지 않아요.</p></div>
      </div>
      {fig(F6, '스프린트마다 일할 수 있는 날 안에 들어가도록 나눠요.', 'reveal d2')}''',
      '5단계는 릴리즈 플래닝이에요. 플래닝 포커로 추정한 할 일을 앞으로 3개월 동안의 스프린트에 나눠 넣어요.\n\n순서는 세 가지예요. 먼저 스프린트 기간을 정해요. 보편적인 기간은 2주이고, 2주로 시작해서 스프린트를 세 번쯤 돌려 본 뒤 1주나 3주로 바꿔도 돼요. 1주는 미팅이 너무 잦아 부담이 되고, 3주 이상은 피드백 주기가 길어져요. 다만 2주는 보편적인 기준일 뿐이에요. 다음으로 스프린트마다 일할 수 있는 날을 세요. 공휴일과 미리 정해진 동료의 휴가는 빼요. 마지막으로 할 일을 스프린트에 넣어요. 할 일마다 걸리는 시간을 이미 알고 있어서 어렵지 않아요.\n\n포포 원정대는 1분기 지구 정복을 스프린트마다 한 지역씩 나눴어요. 한국 정복에 3일, 3일, 2일짜리를 스프린트 1에, 아시아 정복에 2일과 5일짜리를 스프린트 2에, 유럽 정복에 1일과 8일짜리를 스프린트 3에 넣었어요. 스프린트 1은 황제 생일 파티 하루를 빼서 9일, 스프린트 2는 팀원이 고향 행성에 다녀오는 휴가를 빼서 8일, 스프린트 3은 10일이라 모두 일할 수 있는 날 안에 들어가요.', pad_style='gap:20px;')

b = ''
b += T(0, 34, '✕ 두 스프린트에 걸침', 30, 'b c-no')
b += BT(0, 190, 380, 76, '스프린트 1', None, 'sp', 28, tc='')
b += BT(400, 190, 380, 76, '스프린트 2', None, 'sp', 28, tc='')
b += BT(230, 72, 320, 68, '할 일', None, 'no', 28, tc='')
b += P('M230,140 V186', 'ln-no') + P('M550,140 V186', 'ln-no')
X = 880
b += T(X, 34, '○ 한 스프린트 안에서 시작하고 끝남', 30, 'b c-sp')
b += BT(X, 190, 780, 76, '스프린트 1', None, 'sp', 28, tc='')
b += BT(X + 200, 72, 380, 68, '할 일', None, 'bx', 28, tc='')
b += P(f'M{X + 200},140 V186', 'ln-sp') + P(f'M{X + 580},140 V186', 'ln-sp')
F7 = svg(1660, 270, '할 일 하나가 스프린트 1과 2에 걸치면 안 되고, 한 스프린트 안에서 시작하고 끝나야 한다는 그림', b)
slide(C3b, '할 일은 <span class="k">한 스프린트 안에서</span> 시작하고 끝나요',
      '      ' + fig(F7, None, 'reveal d1') + '\n      <div class="note reveal d2">일반적인 회사의 주간 일정과 다른 점이에요. 시작한 일을 끝까지 마쳐야 <b>잘된 점과 안된 점을 확인</b>하고, 다음 스프린트를 더 잘할 수 있어요.</div>',
      '릴리즈 플래닝에서 꼭 지킬 규칙이 하나 있어요. 할 일 하나가 두 스프린트에 걸치면 안 되고, 한 스프린트 안에서 시작하고 끝나야 해요.\n\n이 점이 일반적인 회사의 주간 일정과 달라요. 시작한 일을 끝까지 마쳐야 잘된 점과 안된 점을 확인하고, 다음 스프린트를 더 잘할 수 있기 때문이에요.\n\n이 규칙은 7단계의 스프린트를 지키는 세 가지에서도 다시 나와요.')

# ================= 04 스프린트 =================
C4a = '04 · 스프린트 · 6단계 스프린트 개요'
b = ''
CX0, CW = 320, 134
cxs = [CX0 + CW * i + CW / 2 for i in range(10)]
b += T(CX0 + CW * 2.5, 30, '1주째', 24, 'm', 'middle') + T(CX0 + CW * 7.5, 30, '2주째', 24, 'm', 'middle')
b += P(f'M{CX0 + CW * 5},6 V560', 'ln-d')
for i, cx in enumerate(cxs):
    b += T(cx, 72, f'{i + 1}일', 24, 'm mono', 'middle')
labels = [(100, ['스프린트 플래닝']), (196, ['데일리 스크럼']), (292, ['프로덕트 백로그', '다듬기']), (388, ['스프린트 리뷰']), (484, ['회고'])]
for y, ls in labels:
    if len(ls) == 1:
        b += T(0, y + 43, ls[0], 28, 'b')
    else:
        b += T(0, y + 24, ls[0], 28, 'b') + T(0, y + 66, ls[1], 28, 'b')
def blk(i, y, s, c='sp'):
    x = CX0 + CW * i + 8
    return BT(x, y, CW - 16, 66, s, None, c, 24, tc='', rx=8)
b += blk(0, 100, '첫날')
for i in range(1, 9):
    b += blk(i, 196, '15분')
b += R(CX0 + CW + 8, 292, CW * 8 - 16, 66, 'bx dash', 33) + T(CX0 + CW * 5, 334, '필요할 때만 (매일 필수 아님)', 24, '', 'middle')
b += blk(9, 388, '마지막 날', 'stake')
b += blk(9, 484, '마지막 날')
F8 = svg(1660, 560, '2주 스프린트 일정표. 1일째 스프린트 플래닝, 2일째부터 9일째까지 매일 데일리 스크럼, 필요할 때만 프로덕트 백로그 다듬기, 10일째 스프린트 리뷰와 회고', b)
slide(C4a, '스프린트 하나는 <span class="k">이렇게</span> 구성돼요',
      '      ' + fig(F8, '2주 스프린트의 예예요. 기간이 1주든 4주든 구성은 같아요. 데일리 스크럼은 시작 다음 날부터 마지막 전날까지로 그렸어요.', 'reveal d1'),
      '6단계는 스프린트 개요예요. 스프린트 기간이 1주든 4주든 구성은 같고, 화면은 2주 스프린트의 예예요.\n\n첫날에는 스프린트 플래닝을 해요. 스프린트가 진행되는 동안에는 매일 15분 이내로 데일리 스크럼을 해요. 그림에서는 데일리 스크럼을 스프린트 플래닝 다음 날부터 리뷰·회고 전날까지, 즉 2일째부터 9일째까지로 그렸어요.\n\n프로덕트 백로그 다듬기는 매일 필수가 아니고 필요할 때만 해요. 마지막 날에는 스프린트 리뷰와 회고를 해요.')

slide(C4a, '자리마다 <span class="k">참여하는 사람</span>이 달라요',
      '''      <div class="cards3 reveal d1" style="grid-template-rows:1fr 1fr;">
        <div class="cd"><span class="tag n">팀원 모두</span><h3>스프린트 플래닝</h3><p>프로덕트 오너가 이번 스프린트의 할 일을 알려 주면, 팀원들이 어떻게 진행할지 이야기해요.</p></div>
        <div class="cd"><span class="tag n">팀원 모두</span><h3>데일리 스크럼</h3><p>15분을 넘지 않게 어제 한 일, 오늘 할 일, 지금 가진 고민을 이야기해요.</p></div>
        <div class="cd"><span class="tag po">프로덕트 오너 + 팀원</span><h3>프로덕트 백로그 다듬기</h3><p>새 할 일을 넣고, 이미 들어간 할 일에 피드백하고, 플래닝 포커로 크기를 추정해요.</p></div>
        <div class="cd"><span class="tag stake">팀 + 이해관계자 모두</span><h3>스프린트 리뷰</h3><p>완료한 일 그 자체를 이야기해요. 고객, 사용자, 회사의 의사결정권자도 참석해요.</p></div>
        <div class="cd"><span class="tag n">팀원끼리만</span><h3>회고</h3><p>우리가 일하는 방식을 이야기해요. 서로 존중하고 배려하면서 솔직하게 말해요.</p></div>
        <div class="cd"><span class="tag sm">스크럼 마스터</span><h3>이 모든 활동의 책임자</h3><p>팀이 스크럼 방식으로 일하도록, 이 활동들이 제대로 진행되게 이끌어요.</p></div>
      </div>''',
      '활동마다 참여하는 사람이 달라요. 스프린트 플래닝에는 할 일을 알려 주는 프로덕트 오너도 함께하고, 프로덕트 오너 + 팀원이라고 할 때 팀원은 개발팀이에요.\n\n스프린트 플래닝은 팀원 모두가 참여해요. 프로덕트 오너가 이번 스프린트의 할 일을 알려 주면, 팀원들이 어떻게 진행할지 이야기해요. 데일리 스크럼도 팀원 모두가 15분을 넘지 않게 어제 한 일, 오늘 할 일, 지금 가진 고민을 이야기해요.\n\n프로덕트 백로그 다듬기는 프로덕트 오너와 팀원이 함께 해요. 새 할 일을 넣고, 이미 들어간 할 일에 피드백하고, 플래닝 포커로 크기를 추정해요.\n\n스프린트 리뷰와 회고는 헷갈리기 쉬워요. 리뷰는 완료한 일 그 자체를 이야기하는 자리라서 고객, 사용자, 회사의 의사결정권자까지 이해관계자가 모두 참석해요. 회고는 우리가 일하는 방식을 이야기하는 자리라서 팀원끼리만 해요. 서로 존중하고 배려하면서 솔직하게 말해요.\n\n스크럼 마스터는 이 모든 활동의 책임자예요. 팀이 스크럼 방식으로 일하도록 이끌어요.')

C4b = '04 · 스프린트 · 7단계 스프린트 플래닝'
b = ''
b += T(115, 30, '프로덕트 백로그', 26, 'b', 'middle') + T(445, 30, '스프린트 백로그', 26, 'b', 'middle') + T(860, 30, '세부 할 일 (Tasks)', 26, 'b', 'middle')
ys = [60, 170, 280]
for y in ys:
    b += BT(0, y, 230, 80, '유저 스토리', None, 'po', 26, tc='', rx=10)
    b += BT(330, y, 230, 80, '유저 스토리', None, 'dev', 26, tc='', rx=10)
    b += P(f'M232,{y + 40} H324', 'ln-po', 'ah-po') + P(f'M562,{y + 40} H644', 'ln-dev', 'ah-dev')
b += BT(0, 390, 230, 80, '유저 스토리', None, 'po fade', 26, tc='', rx=10)
b += T(250, 438, '이번에는 안 고른 일', 24, 'm') + T(115, 520, '⋮', 32, 'b', 'middle')
tasks = [['3h', '2h', '5h'], ['1h', '4h', '2h', '6h'], ['2h', '3h', '4h', '1h', '2h']]
for y, row in zip(ys, tasks):
    for i, h in enumerate(row):
        b += BT(650 + i * 84, y, 76, 80, h, None, 'bx', 28, tc='b mono', rx=8)
F9 = svg(1070, 530, '프로덕트 백로그에서 유저 스토리 세 개를 스프린트 백로그로 옮기고, 각 스토리를 시간 단위로 추정한 세부 할 일로 나누는 그림. 첫 번째 스토리는 3h, 2h, 5h, 두 번째는 1h, 4h, 2h, 6h, 세 번째는 2h, 3h, 4h, 1h, 2h', b)
slide(C4b, '스프린트 첫날, 할 일을 <span class="k">고르고 잘게 나눠요</span>',
      f'''      <div class="grid2" style="grid-template-columns:1120px 1fr;gap:40px;align-items:center;">
        {fig(F9, None, 'reveal d1')}
        <ul class="dash reveal d2">
          <li>① <b class="c-po">프로덕트 오너</b>가<br>이번 스프린트에 할 일을 골라 알려 줘요</li>
          <li>② <b class="c-dev">개발팀</b>이 더 작은 세부 할 일로 나눠요</li>
          <li>③ <b class="c-dev">개발팀</b>이 세부 할 일마다 걸리는 시간을 시간 단위로 추정해요</li>
          <li>④ 다 함께 스프린트 목표를 한 문장으로 적어요<small>프로덕트 오너, 스크럼 마스터, 개발팀이 함께 적고, 이것까지 적으면 플래닝이 끝나요</small></li>
        </ul>
      </div>''',
      '7단계는 스프린트 플래닝과 스프린트 백로그예요. 스프린트 첫날에 하는 일이에요.\n\n먼저 프로덕트 오너가 프로덕트 백로그에서 이번 스프린트에 할 일을 골라 알려 줘요. 이렇게 옮긴 목록이 스프린트 백로그예요.\n\n개발팀은 각 할 일을 더 작은 세부 할 일로 나누고, 세부 할 일마다 걸리는 시간을 추정해요. 플래닝 포커에서는 일 단위로 추정했지만, 여기서는 2시간, 4시간처럼 시간 단위로 추정해요.\n\n마지막으로 프로덕트 오너, 스크럼 마스터, 개발팀이 함께 스프린트 목표를 한 문장으로 적어요. 스프린트 백로그와 세부 할 일을 모두 아우르는 문장이고, 이것까지 적으면 스프린트 플래닝이 끝나요.')

slide(C4b, '두 백로그는 <span class="k">주인이 달라요</span>',
      '''      <div class="cards2 reveal d1">
        <div class="cd big po"><span class="tag po">주인: 프로덕트 오너</span><h3>프로덕트 백로그</h3><p>어떤 할 일을 넣을지, 우선순위를 어떻게 둘지 정해요.</p><p>이번 스프린트로 옮길 할 일도 골라요.</p></div>
        <div class="cd big dev"><span class="tag dev">주인: 개발팀</span><h3>스프린트 백로그</h3><p>각 할 일을 어떻게 진행할지는 전적으로 개발팀이 정해요.</p><p>진행 중에 바꿀 수 있는 것도 개발팀뿐이고, 큰 일은 넣지 않고 작은 세부 할 일만 넣고 빼요.</p></div>
      </div>''',
      '두 백로그는 주인이 달라요.\n\n프로덕트 백로그의 주인은 프로덕트 오너예요. 어떤 할 일을 넣을지, 우선순위를 어떻게 둘지 정하고, 이번 스프린트로 옮길 할 일도 골라요.\n\n스프린트 백로그의 주인은 개발팀이에요. 각 할 일을 어떻게 진행할지는 전적으로 개발팀이 정해요. 스프린트가 진행되는 중에 스프린트 백로그를 바꿀 수 있는 것도 개발팀뿐이고, 이때도 큰 일은 넣지 않고 작은 세부 할 일만 넣고 빼요.\n\n스프린트 목표만큼은 세 역할이 함께 적어요.')

C4c = '04 · 스프린트 · 7단계 스프린트를 지키는 세 가지'
b = ''
b += BT(0, 180, 310, 80, '스프린트 1 (진행 중)', None, 'sp', 26, tc='b', rx=10)
b += BT(345, 180, 310, 80, '스프린트 2', None, 'sp', 26, tc='b', rx=10)
b += BT(690, 180, 310, 80, '스프린트 3', None, 'sp', 26, tc='b', rx=10)
b += BT(70, 14, 220, 64, '황제의 새 요청', None, 'bx2', 28, tc='', rx=10)
b += P('M150,78 V174', 'ln-no', 'ah-no') + T(132, 140, '✕', 34, 'b c-no', 'end')
b += P('M290,46 C420,46 440,80 440,174', 'ln-sp', 'ah-sp')
b += T(462, 112, '바로 다음 스프린트에 반영', 25, 'b c-sp')
b += P('M250,262 C280,320 380,320 410,266', 'ln', 'ah') + T(330, 350, '리뷰 · 회고', 24, 'm', 'middle')
b += P('M595,262 C625,320 725,320 755,266', 'ln', 'ah') + T(675, 350, '리뷰 · 회고', 24, 'm', 'middle')
F10 = svg(1000, 362, '스프린트 1 도중에 들어온 황제의 새 요청은 스프린트 1에 넣지 않고 스프린트 2에 반영하며, 각 스프린트의 리뷰와 회고가 다음 스프린트를 낫게 만드는 그림', b)
slide(C4c, '스프린트가 그냥 <span class="k">주간 일정</span>이 되지 않게 지켜요',
      f'''      <div class="grid2" style="grid-template-columns:1fr 1052px;gap:40px;align-items:center;">
        <ul class="dash reveal d1">
          <li>모든 일은 스프린트 안에서 시작하고 끝나요<small>릴리즈 플래닝에서 본 규칙과 같아요</small></li>
          <li>매 스프린트가 이전보다 나아져요<small>리뷰와 회고에서 나온 내용을 다음 스프린트에 반영해요</small></li>
          <li>스프린트 중간에 새 일을 넣지 않아요<small>변화가 생기면 바로 다음 스프린트에 반영해요</small></li>
        </ul>
        {fig(F10, '스프린트는 길어야 1달이라, 진행 중인 스프린트만 지켜도 충분히 빠르게 대응할 수 있어요.', 'reveal d2')}
      </div>''',
      '스프린트가 그냥 주간 일정이 되지 않게 지켜야 할 것이 세 가지 있어요.\n\n첫째, 모든 일은 스프린트 안에서 시작하고 끝나요. 릴리즈 플래닝에서 본 규칙과 같아요. 둘째, 매 스프린트가 이전보다 나아져야 해요. 리뷰와 회고에서 나온 내용을 다음 스프린트에 반영해요. 셋째, 스프린트 중간에 새 일을 넣지 않아요. 변화가 생기면 바로 다음 스프린트에 반영해요. 그림처럼 황제가 스프린트 도중에 새 요청을 해도, 이해관계자의 요청이므로 이번 스프린트에는 넣지 않고 다음 스프린트에 반영해요.\n\n스크럼의 가장 큰 강점은 변화에 빠르고 유연하게 대응하는 것이에요. 스프린트는 짧으면 1주, 길어야 1달이어서 진행 중인 스프린트만 지켜도 충분히 빠르게 대응할 수 있어요.\n\n기간을 보통 2주로 잡는 이유도 여기에 있어요. 1주면 미팅이 너무 잦아 부담이 되고, 3주 이상이면 피드백 주기가 길어져서 팀이 중간에 잘못 가고 있을 때 바로잡기 어려워요. 다만 2주는 보편적인 기준일 뿐이고, 팀에 맞는 기간을 정했다면 그대로 쓰면 돼요.')

# ================= 정리 =================
rows = [
    ('비전', '3~5년', '팀', '방향, 일의 의미, 우선순위의 기준. 바뀌면 다시 세움', '1단계'),
    ('로드맵', '1년 · 분기별', '팀', '분기마다 굵직한 일 3개 정도', '2단계'),
    ('프로덕트 백로그', '3개월', '<span class="tag po">프로덕트 오너</span>', '우선순위대로 한 줄, 위는 자세히', '2단계'),
    ('유저 스토리', '할 일마다', '팀', '누가, 왜, 무엇을 원하는지로 적기', '3단계'),
    ('플래닝 포커', '할 일마다', '팀 전체', '작업 일수를 상대적으로 추정. 약속이 아님', '4단계'),
    ('릴리즈 플래닝', '3개월 일정', '팀', '기간 정하기, 일할 날 세기, 스프린트에 넣기', '5단계'),
    ('스프린트', '1주~1달 · 보통 2주', '팀', '집중해서 일하는 기간. 반복함', '6단계'),
    ('스프린트 플래닝', '첫날', '팀원 모두', '할 일 고르기, 나누기, 시간 추정, 목표 한 문장', '7단계'),
    ('스프린트 백로그', '이번 스프린트', '<span class="tag dev">개발팀</span>', '작은 세부 할 일은 진행 중에도 넣고 뺌', '7단계'),
    ('데일리 스크럼', '매일 15분', '팀원 모두', '어제 한 일, 오늘 할 일, 고민', '6단계'),
    ('스프린트 리뷰', '마지막 날', '<span class="tag stake">팀 + 이해관계자</span>', '완료한 일 자체를 봄', '6단계'),
    ('회고', '마지막 날', '팀원끼리만', '일하는 방식을 돌아봄', '6단계'),
]
tr = ''.join(f'<tr><td>{a}</td><td>{b_}</td><td>{c}</td><td>{d}</td><td class="n">{e}</td></tr>' for a, b_, c, d, e in rows)
slide('정리', '한눈에 보기',
      f'''      <table class="sum reveal d1"><tr><th>무엇</th><th>기간 · 때</th><th>누가</th><th>한 줄</th><th>단계</th></tr>{tr}</table>''',
      '지금까지 본 내용을 한 표로 정리했어요.\n\n위에서부터 계획을 세우는 순서대로 비전, 로드맵, 프로덕트 백로그, 유저 스토리, 플래닝 포커, 릴리즈 플래닝이 오고, 그 아래는 스프린트 안에서 반복하는 활동이에요.\n\n주인이 정해진 것은 두 가지예요. 프로덕트 백로그는 프로덕트 오너가, 스프린트 백로그는 개발팀이 관리해요. 그리고 스프린트 리뷰에는 이해관계자가 함께하지만, 회고는 팀원끼리만 해요.', pad_style='padding-top:214px;')

# ================= closing =================
S.append((f'''  <section class="slide cover" data-closing>
    <div class="logo-w"></div>
    <h1 class="cv reveal d1" style="top:280px;">감사합니다</h1>
    <div class="cv-eng reveal d2" style="top:520px;max-width:1150px;line-height:1.65;font-family:var(--sans);font-size:32px;">팀이 스크럼을 하지 않아도,<br>오늘 할 일에 우선순위부터 매겨 보세요.</div>
    <div class="cv-pills reveal d3"><span>참고 · 유튜브 「일하는 우리(working us,)」 스크럼 영상</span></div>
    {DECO}
  </section>''', '클로징', '마지막으로, 팀이 스크럼을 하지 않아도 혼자 쓸 수 있는 방법이 있어요.\n\n팀 비전을 혼자서라도 적어 두면 갑자기 받은 일의 방향과 의미를 알기 쉬워요. 출근하면 오늘 할 일을 적고 우선순위를 매기고, 급한 일은 자세히 적어요. 할 일 하나를 1분만 들여 유저 스토리로 바꿔 쓰면 고객 관점과 더 나은 방식이 따라와요. 일정을 협상할 때는 비슷한 일이 3일 걸렸고 이번 일은 새로워서 5일 정도 필요하다처럼 근거를 대요. 매주 월요일 업무를 시작하기 전에 30분 동안 이번 주 할 일을 정리해요.\n\n개념 설명은 유튜브 채널 「일하는 우리(working us,)」의 스크럼 영상 시리즈를 참고했어요. 포포 제국과 포포 원정대는 이 저장소를 위해 만든 가상의 예시예요.'))

slides_html = SPRITE + '\n\n' + '\n\n'.join(s[0] for s in S)
start = t.index('  <!-- ============ COVER (coral) ============ -->')
end = t.index('  <!-- chrome lives INSIDE the stage')
t = t[:start] + slides_html + '\n\n' + t[end:]
notes = []
for i, (_, h, bd) in enumerate(S, 1):
    notes.append(' {h:' + json.dumps(f'{i:02d} · {re.sub("<[^>]+>", "", h)}', ensure_ascii=False) + ', b:' + json.dumps(bd, ensure_ascii=False) + '},')
ns = t.index('const NOTES=[') + len('const NOTES=[')
ne = t.index('];', ns)
t = t[:ns] + '\n' + '\n'.join(notes) + '\n' + t[ne:]
t = t.replace('{{DECK_TITLE}}', '스크럼 한 바퀴').replace('{{DECK_FOOTER}}', '스크럼 한 바퀴')
t = t.replace("'modulabsDeck'", "'deck-scrum-template-v1'")
assert '{{' not in t, re.findall(r'\{\{[A-Z_0-9]+\}\}', t)
open(f'{OUT}/{NAME}.html', 'w').write(t)
print('slides', len(S), 'sections', t.count('<section class="slide'), 'notes', len(notes))
