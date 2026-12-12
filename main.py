import os, sys, glob, json, random, pygame, chess
pygame.mixer.pre_init(44100, -16, 2, 2048); pygame.init()
W, H, BSZ, SQ = 1280, 720, 560, 70
BX, BY = 70, 80
BG, PANEL, CARD, BTN, HOV = (26,28,33), (36,39,46), (46,50,58), (56,61,70), (74,80,92)
YEL, GOLD, GRN, RED, WHT, MUT, BLK = (252,232,131), (235,198,75), (85,205,120), (235,65,65), (242,242,242), (165,170,180), (22,22,26)
LSQ, DSQ = (238,238,210), (118,150,86)
DIR = r'C:\Users\VIP\Downloads\chess-items'
PROF_FILE = r'C:\Users\VIP\Downloads\chess_profile.json'
win = pygame.display.set_mode((W, H), pygame.FULLSCREEN); screen = pygame.Surface((W, H)); pygame.display.set_caption('Chess Yeah :D - Pro Edition'); clock = pygame.time.Clock()
fb, fm, fs = pygame.font.SysFont('arial', 21, True), pygame.font.SysFont('arial', 16, True), pygame.font.SysFont('arial', 13)
is_fs, lang = True, 'ENG'
TXT = {'SRB':{'play':'IGRAJ / BOTOVI','online':'ONLINE MEC','friends':'PRIJATELJI','prof':'MOJ PROFIL','set':'Figure','pick':'IZABERI PROTIVNIKA (SKROLUJ 100 - 2400)','vsb':'IGRAJ VS BOT','pvp':'2 IGRACA (PvP)','find':'PRONADJI ONLINE PROTIVNIKA','addf':'+ Dodaj Prijatelja po Imenu','inv':'Pozovi u Mec','cname':'Klikni da promenis ime','pickav':'Izaberi profilnu sliku:','prev':'PREGLED FIGURA','mus':'Muzika','fs':'Fullscreen','new':'Nova Igra','menu':'Glavni Meni','moves':'ISTORIJA POTEZA','win':'POBEDA! (SAH-MAT)','lose':'PORAZ! (SAH-MAT)','draw':'NERESENO!','turnw':'Na potezu: Beli','turnb':'Na potezu: Crni','chk':' - SAH!'},'ENG':{'play':'PLAY / BOTS','online':'ONLINE MATCH','friends':'FRIENDS','prof':'MY PROFILE','set':'Pieces','pick':'CHOOSE OPPONENT (SCROLL 100 - 2400)','vsb':'PLAY VS BOT','pvp':'2 PLAYERS (PvP)','find':'FIND ONLINE OPPONENT','addf':'+ Add Friend by Name','inv':'Challenge','cname':'Click to change name','pickav':'Choose profile picture:','prev':'PIECE PREVIEW','mus':'Music','fs':'Fullscreen','new':'New Game','menu':'Main Menu','moves':'MOVE HISTORY','win':'VICTORY! (CHECKMATE)','lose':'DEFEAT! (CHECKMATE)','draw':'DRAW!','turnw':'Turn: White','turnb':'Turn: Black','chk':' - CHECK!'}}
def T(k): return TXT[lang][k]
def toggle_fs():
 global win, is_fs
 is_fs = not is_fs
 win = pygame.display.set_mode((0,0), pygame.FULLSCREEN) if is_fs else pygame.display.set_mode((W,H), pygame.FULLSCREEN)
def get_mp():
 rx, ry = pygame.mouse.get_pos(); ww, wh = win.get_size()
 return (int(rx * W / ww), int(ry * H / wh))
def fit(pat, mw, mh):
 m = sorted(glob.glob(os.path.join(DIR, pat)))
 if not m: return None
 im = pygame.image.load(m[0]).convert_alpha(); w, h = im.get_size(); sc = min(mw/w, mh/h)
 return pygame.transform.smoothscale(im, (int(w*sc), int(h*sc)))
def snd(n):
 for e in ('.wav', '.ogg', '.mp3'):
  p = os.path.join(DIR, n + e)
  if os.path.exists(p):
   try: return pygame.mixer.Sound(p)
   except: pass
 return None
bg = pygame.transform.smoothscale(pygame.image.load(os.path.join(DIR, 'bg.png')).convert(), (W, H)) if os.path.exists(os.path.join(DIR, 'bg.png')) else None
logo, badge, bi, bs = fit('logo-menu.png', 400, 78), fit('badge20.png', 68, 68), fit('bot-nps.png', 75, 75), fit('bot-nps.png', 40, 40)
SET1 = {'wP':'white_pawn_*.png','wR':'white_rook_*.png','wN':'white_knight_*.png','wB':'white_bishop_*.png','wQ':'white_queen_*.png','wK':'white_king_*.png','bP':'black_pawn_*.png','bR':'black_rook_*.png','bN':'black_knight_*.png','bB':'black_bishop_*.png','bQ':'black_queen_*.png','bK':'black_king_*.png'}
SET2 = {'wP':'white-pawn.png','wR':'white-rook.png','wN':'white-knight.png','wB':'white-bishop.png','wQ':'white-queen.png','wK':'white-king.png','bP':'black-pawn.png','bR':'black-rook.png','bN':'black-knight.png','bB':'black-bishop.png','bQ':'black-queen.png','bK':'black-king.png'}
SETS = [('Modern', {k: fit(v, SQ-6, SQ-6) for k, v in SET1.items()}), ('Classic', {k: fit(v, SQ-6, SQ-6) for k, v in SET2.items()})]
set_idx = 0
ics = {k: fit(v, 26, 26) for k, v in [('p','white_pawn_*.png'),('n','white_knight_*.png'),('b','white_bishop_*.png'),('r','white_rook_*.png'),('q','white_queen_*.png'),('k','white_king_*.png')]}
s_win, s_lose = snd('victory'), snd('lose')
aud = [f for f in glob.glob(os.path.join(DIR, '*.ogg')) + glob.glob(os.path.join(DIR, '*.mp3')) if not os.path.basename(f).startswith(('victory','lose'))]
mus = False
if aud:
 try: pygame.mixer.music.load(aud[0]); pygame.mixer.music.set_volume(0.45); pygame.mixer.music.play(-1); mus = True
 except: pass
def load_prof():
 if os.path.exists(PROF_FILE):
  try: return json.load(open(PROF_FILE, encoding='utf-8'))
  except: pass
 return {'name': f'Player_{random.randint(100,999)}', 'avatar': 'bot-nps.png', 'elo': 800, 'friends': ['Bot_Grandmaster']}
prof = load_prof()
def save_prof(): json.dump(prof, open(PROF_FILE, 'w', encoding='utf-8'), indent=2)
AVATARS = ['bot-nps.png', 'badge20.png', 'white_king_1.png', 'black_queen_1.png', 'white-knight.png', 'black-king.png']
def get_av(sz): return fit(prof.get('avatar', 'bot-nps.png'), sz, sz) or bi
BOTS = [(e, f'Bot ELO {e}', 'p' if e<=400 else ('n' if e<=800 else ('b' if e<=1200 else ('r' if e<=1600 else ('q' if e<=2000 else 'k')))), 0 if e<=200 else (1 if e<=800 else (2 if e<=1600 else 3)), max(0.0, round(0.92-(e/2500.0), 2))) for e in range(100, 2500, 100)]
VALS = {chess.PAWN:100, chess.KNIGHT:320, chess.BISHOP:330, chess.ROOK:500, chess.QUEEN:900, chess.KING:20000}
def ev(b):
 if b.is_checkmate(): return -99999 if b.turn==chess.WHITE else 99999
 if b.is_stalemate() or b.is_insufficient_material(): return 0
 return sum((VALS[p.piece_type]+(12 if 2<=chess.square_file(s)<=5 and 2<=chess.square_rank(s)<=5 else 0))*(1 if p.color==chess.WHITE else -1) for s,p in b.piece_map().items())
def mm(b, d, a, bt, mx):
 if d==0 or b.is_game_over(): return ev(b)
 v = -100000 if mx else 100000
 for m in sorted(b.legal_moves, key=lambda x: b.is_capture(x), reverse=True):
  b.push(m); e = mm(b, d-1, a, bt, not mx); b.pop()
  if mx: v = max(v, e); a = max(a, v)
  else: v = min(v, e); bt = min(bt, v)
  if bt <= a: break
 return v
def bmv(b, bot):
 mvs = list(b.legal_moves)
 if not mvs: return None
 if bot[3]==0 or random.random()<bot[4]: return random.choice(mvs)
 best, bv = random.choice(mvs), 100000
 for m in sorted(mvs, key=lambda x: b.is_capture(x), reverse=True):
  b.push(m); v = mm(b, bot[3]-1, -100000, 100000, True); b.pop()
  if v < bv: bv, best = v, m
 return best
def btn(r, txt, ic=None, act=False, mp=(0,0), col_act=YEL):
 h = r.collidepoint(mp); pygame.draw.rect(screen, col_act if act else (HOV if h else BTN), r, border_radius=8); pygame.draw.rect(screen, col_act if (h or act) else (75,80,92), r, 2, border_radius=8)
 x = r.x + 12
 if ic: screen.blit(ic, (x, r.y+(r.h-ic.get_height())//2)); x += ic.get_width()+8
 l = fm.render(txt, True, BLK if act else WHT); screen.blit(l, (x, r.y+(r.h-l.get_height())//2))
anim, end_p, mv_hist, cap_w, cap_b = None, False, [], [], []
def go(b, mv):
 global anim, end_p
 p = b.piece_at(mv.from_square); pcs = SETS[set_idx][1]
 if b.is_capture(mv):
  cp = b.piece_at(mv.to_square)
  if cp: (cap_w if p.color==chess.WHITE else cap_b).append(('w' if cp.color==chess.WHITE else 'b')+cp.symbol().upper())
 mv_hist.append(b.san(mv))
 anim = {'im': pcs.get(('w' if p.color==chess.WHITE else 'b')+p.symbol().upper()), 'x1': BX+chess.square_file(mv.from_square)*SQ, 'y1': BY+(7-chess.square_rank(mv.from_square))*SQ, 'x2': BX+chess.square_file(mv.to_square)*SQ, 'y2': BY+(7-chess.square_rank(mv.to_square))*SQ, 't0': pygame.time.get_ticks(), 'to': mv.to_square}
 b.push(mv)
 if b.is_game_over() and not end_p:
  end_p = True
  if b.is_checkmate() and b.turn==chess.BLACK and s_win: s_win.play()
  elif s_lose: s_lose.play()
st, tab, bi_x, scr, mode, opp_name, opp_elo = 'MENU', 'PLAY', 0, 0, 'BOT', 'Bot ELO 100', 100
bd, sel, tgs, btm, inp_txt, inp_mode = chess.Board(), None, [], 0, '', ''
def start_match(m, oname, oelo=800):
 global mode, opp_name, opp_elo, bd, sel, tgs, anim, end_p, mv_hist, cap_w, cap_b, st
 mode, opp_name, opp_elo = m, oname, oelo; bd.reset(); sel, tgs, anim, end_p, mv_hist, cap_w, cap_b, st = None, [], None, False, [], [], [], 'GAME'
demo_bd, demo_tm, demo_an = chess.Board(), 0, None
while True:
 mp = get_mp()
 for e in pygame.event.get():
  if e.type == pygame.QUIT: pygame.quit(); sys.exit()
  if e.type == pygame.KEYDOWN:
   if e.key == pygame.K_F11 or (e.key == pygame.K_ESCAPE and is_fs): toggle_fs()
   elif inp_mode:
    if e.key == pygame.K_RETURN and inp_txt.strip():
     if inp_mode == 'NAME': prof['name'] = inp_txt.strip()[:16]; save_prof()
     elif inp_mode == 'FRIEND' and inp_txt.strip() not in prof['friends']: prof['friends'].append(inp_txt.strip()[:16]); save_prof()
     inp_txt, inp_mode = '', ''
    elif e.key == pygame.K_BACKSPACE: inp_txt = inp_txt[:-1]
    elif e.key == pygame.K_ESCAPE: inp_txt, inp_mode = '', ''
    elif len(inp_txt) < 16 and e.unicode.isprintable(): inp_txt += e.unicode
  if st == 'MENU':
   if e.type == pygame.MOUSEWHEEL and tab == 'PLAY': scr = max(0, min(len(BOTS)-7, scr-e.y))
   if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
    for idx_t, tname in enumerate(['PLAY', 'ONLINE', 'FRIENDS', 'PROFILE']):
     if pygame.Rect(40+idx_t*165, 115, 155, 42).collidepoint(mp): tab, inp_mode = tname, ''
    if pygame.Rect(720, 115, 190, 42).collidepoint(mp): set_idx = (set_idx + 1) % len(SETS)
    if pygame.Rect(920, 115, 110, 42).collidepoint(mp): lang = 'ENG' if lang == 'SRB' else 'SRB'
    if pygame.Rect(980, 560, 240, 42).collidepoint(mp) and aud: pygame.mixer.music.pause() if mus else pygame.mixer.music.unpause(); mus = not mus
    if pygame.Rect(980, 612, 240, 42).collidepoint(mp): toggle_fs()
    if tab == 'PLAY':
     for i in range(7):
      if scr+i<len(BOTS) and pygame.Rect(40, 215+i*48, 460, 40).collidepoint(mp): bi_x = scr+i
     if pygame.Rect(520, 215, 200, 46).collidepoint(mp): start_match('BOT', BOTS[bi_x][1], BOTS[bi_x][0])
     if pygame.Rect(520, 275, 200, 46).collidepoint(mp): start_match('PVP', 'Player 2', 800)
    elif tab == 'ONLINE':
     if pygame.Rect(40, 240, 340, 54).collidepoint(mp): start_match('BOT', f'Online_{random.randint(100,999)}', random.randint(600,1500))
    elif tab == 'FRIENDS':
     if pygame.Rect(40, 215, 280, 42).collidepoint(mp): inp_mode, inp_txt = 'FRIEND', ''
     for fi, fname in enumerate(prof['friends'][:6]):
      if pygame.Rect(370, 275+fi*52, 160, 40).collidepoint(mp): start_match('BOT', fname, 1200)
      if pygame.Rect(540, 275+fi*52, 42, 40).collidepoint(mp): prof['friends'].pop(fi); save_prof(); break
    elif tab == 'PROFILE':
     if pygame.Rect(40, 225, 280, 42).collidepoint(mp): inp_mode, inp_txt = 'NAME', prof['name']
     for ai, avf in enumerate(AVATARS):
      if pygame.Rect(40+ai*95, 330, 82, 82).collidepoint(mp): prof['avatar'] = avf; save_prof()
  else:
   if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
    if pygame.Rect(680, 600, 130, 40).collidepoint(mp): start_match(mode, opp_name, opp_elo)
    elif pygame.Rect(820, 600, 130, 40).collidepoint(mp): st = 'MENU'
    elif pygame.Rect(960, 600, 110, 40).collidepoint(mp) and aud: pygame.mixer.music.pause() if mus else pygame.mixer.music.unpause(); mus = not mus
    elif pygame.Rect(1080, 600, 80, 40).collidepoint(mp): lang = 'ENG' if lang == 'SRB' else 'SRB'
    elif pygame.Rect(1170, 600, 75, 40).collidepoint(mp): toggle_fs()
    elif not anim and BX<=mp[0]<BX+BSZ and BY<=mp[1]<BY+BSZ and (mode=='PVP' or bd.turn==chess.WHITE):
     c, r = (mp[0]-BX)//SQ, 7-((mp[1]-BY)//SQ)
     sq = chess.square(c, r)
     if sel is not None and sq in tgs:
      p = bd.piece_at(sel); go(bd, chess.Move(sel, sq, promotion=chess.QUEEN if p.piece_type==chess.PAWN and r in (0,7) else None)); sel, tgs, btm = None, [], pygame.time.get_ticks()
     else:
      p = bd.piece_at(sq); sel, tgs = (sq, [m.to_square for m in bd.legal_moves if m.from_square==sq]) if (p and p.color==bd.turn) else (None, [])
 if st=='GAME' and not anim and mode=='BOT' and bd.turn==chess.BLACK and not bd.is_game_over() and pygame.time.get_ticks()-btm > 260:
  mv = bmv(bd, BOTS[bi_x])
  if mv: go(bd, mv)
 screen.blit(bg, (0,0)) if bg else screen.fill(BG)
 if st == 'MENU':
  pygame.draw.rect(screen, (20,22,26), (20, 10, W-40, H-20), border_radius=16)
  if logo: screen.blit(logo, (40, 18))
  if badge: screen.blit(badge, (460, 22))
  av_top = get_av(54)
  if av_top: screen.blit(av_top, (W-280, 26))
  screen.blit(fm.render(prof['name'], True, YEL), (W-215, 30)); screen.blit(fs.render(f'ELO: {prof["elo"]}', True, MUT), (W-215, 54))
  for idx_t, (tid, tlbl) in enumerate([('PLAY',T('play')),('ONLINE',T('online')),('FRIENDS',T('friends')),('PROFILE',T('prof'))]):
   btn(pygame.Rect(40+idx_t*165, 115, 155, 42), tlbl, act=(tab==tid), mp=mp)
  btn(pygame.Rect(720, 115, 190, 42), f'{T("set")}: {SETS[set_idx][0]}', ics.get('n'), True, mp, GOLD)
  btn(pygame.Rect(920, 115, 110, 42), f'Lang: {lang}', act=True, mp=mp, col_act=GRN)
  if tab == 'PLAY':
   screen.blit(fb.render(T('pick'), True, YEL), (40, 175))
   for i in range(7):
    if scr+i < len(BOTS): btn(pygame.Rect(40, 215+i*48, 460, 40), f'ELO {BOTS[scr+i][0]}  -  {BOTS[scr+i][1]}', ics.get(BOTS[scr+i][2]), bi_x==scr+i, mp)
   btn(pygame.Rect(520, 215, 200, 46), T('vsb'), ics.get('k'), True, mp, GRN); btn(pygame.Rect(520, 275, 200, 46), T('pvp'), ics.get('n'), False, mp)
   if not demo_an and pygame.time.get_ticks() - demo_tm > 650:
    if demo_bd.is_game_over() or demo_bd.fullmove_number > 45: demo_bd.reset()
    mvs_d = list(demo_bd.legal_moves)
    if mvs_d:
     dmv = random.choice([m for m in mvs_d if demo_bd.is_capture(m)] or mvs_d)
     dp = demo_bd.piece_at(dmv.from_square); d_pcs = SETS[set_idx][1]
     demo_an = {'im': d_pcs.get(('w' if dp.color==chess.WHITE else 'b')+dp.symbol().upper()), 'x1': chess.square_file(dmv.from_square)*28, 'y1': (7-chess.square_rank(dmv.from_square))*28, 'x2': chess.square_file(dmv.to_square)*28, 'y2': (7-chess.square_rank(dmv.to_square))*28, 't0': pygame.time.get_ticks(), 'to': dmv.to_square}
     demo_bd.push(dmv); demo_tm = pygame.time.get_ticks()
   dsurf = pygame.Surface((224, 224), pygame.SRCALPHA)
   for dr in range(8):
    for dc in range(8): pygame.draw.rect(dsurf, (*(LSQ if (dr+dc)%2==0 else DSQ), 115), (dc*28, dr*28, 28, 28))
   d_pcs = SETS[set_idx][1]
   for dsq, dp in demo_bd.piece_map().items():
    if demo_an and dsq == demo_an['to']: continue
    dim = d_pcs.get(('w' if dp.color==chess.WHITE else 'b')+dp.symbol().upper())
    if dim: dim_s = pygame.transform.smoothscale(dim, (24,24)); dim_s.set_alpha(150); dsurf.blit(dim_s, (chess.square_file(dsq)*28+2, (7-chess.square_rank(dsq))*28+2))
   if demo_an:
    dt = min(1.0, (pygame.time.get_ticks()-demo_an['t0'])/260.0); dez = 1-(1-dt)**3
    dx, dy = demo_an['x1']+(demo_an['x2']-demo_an['x1'])*dez, demo_an['y1']+(demo_an['y2']-demo_an['y1'])*dez
    if demo_an['im']: dim_s = pygame.transform.smoothscale(demo_an['im'], (24,24)); dim_s.set_alpha(180); dsurf.blit(dim_s, (dx+2, dy+2))
    if dt >= 1.0: demo_an = None
   pygame.draw.rect(screen, (60,65,75), (516, 336, 232, 232), 2, border_radius=10)
   screen.blit(dsurf, (520, 340))
  elif tab == 'ONLINE':
   screen.blit(fb.render(T('online'), True, YEL), (40, 185)); btn(pygame.Rect(40, 240, 340, 54), T('find'), ics.get('q'), True, mp, GRN)
  elif tab == 'FRIENDS':
   screen.blit(fb.render(T('friends'), True, YEL), (40, 175)); btn(pygame.Rect(40, 215, 280, 42), inp_txt + '|' if inp_mode=='FRIEND' else T('addf'), act=(inp_mode=='FRIEND'), mp=mp)
   for fi, fname in enumerate(prof['friends'][:6]):
    pygame.draw.rect(screen, CARD, (40, 275+fi*52, 320, 40), border_radius=8); screen.blit(fm.render(fname, True, WHT), (55, 285+fi*52))
    btn(pygame.Rect(370, 275+fi*52, 160, 40), T('inv'), act=True, mp=mp, col_act=GRN); btn(pygame.Rect(540, 275+fi*52, 42, 40), 'X', act=True, mp=mp, col_act=RED)
  elif tab == 'PROFILE':
   screen.blit(fb.render(T('prof'), True, YEL), (40, 175)); btn(pygame.Rect(40, 225, 280, 42), inp_txt + '|' if inp_mode=='NAME' else f'{prof["name"]} ({T("cname")})', act=(inp_mode=='NAME'), mp=mp)
   screen.blit(fm.render(T('pickav'), True, WHT), (40, 290))
   for ai, avf in enumerate(AVATARS):
    r_av = pygame.Rect(40+ai*95, 330, 82, 82); pygame.draw.rect(screen, YEL if prof['avatar']==avf else CARD, r_av, border_radius=10)
    im_a = fit(avf, 68, 68)
    if im_a: screen.blit(im_a, (r_av.centerx-im_a.get_width()//2, r_av.centery-im_a.get_height()//2))
  card = pygame.Rect(980, 180, 240, 360); pygame.draw.rect(screen, PANEL, card, border_radius=12); pygame.draw.rect(screen, GOLD, card, 2, border_radius=12)
  screen.blit(fm.render(T('prev'), True, YEL), (1020, 195))
  for pi, pk in enumerate(['wK','wQ','wR','wB','wN','wP']):
   im_p = SETS[set_idx][1].get(pk)
   if im_p: screen.blit(pygame.transform.smoothscale(im_p, (48,48)), (1000+(pi%3)*62, 235+(pi//3)*60))
  btn(pygame.Rect(980, 560, 240, 42), f'{T("mus")}: ON' if mus else f'{T("mus")}: OFF', mp=mp); btn(pygame.Rect(980, 612, 240, 42), f'{T("fs")} (F11)', act=is_fs, mp=mp)
 else:
  pcs = SETS[set_idx][1]
  sc_val = max(-1000, min(1000, ev(bd)))
  w_ratio = 0.5 + (sc_val / 2000.0)
  pygame.draw.rect(screen, (30,30,34), (25, BY, 28, BSZ), border_radius=4)
  wh_h = int(BSZ * w_ratio)
  pygame.draw.rect(screen, (242,242,242), (25, BY + BSZ - wh_h, 28, wh_h), border_radius=4)
  pygame.draw.rect(screen, PANEL, (BX, 16, BSZ, 52), border_radius=8)
  if bs: screen.blit(bs, (BX+8, 22))
  screen.blit(fm.render(f'{opp_name} ({opp_elo})', True, WHT), (BX+56, 30))
  for ci, ck in enumerate(cap_b[-12:]):
   im_c = pcs.get(ck)
   if im_c: screen.blit(pygame.transform.smoothscale(im_c, (22,22)), (BX+320+ci*22, 31))
  for r in range(8):
   for c in range(8): pygame.draw.rect(screen, LSQ if (r+c)%2==0 else DSQ, (BX+c*SQ, BY+r*SQ, SQ, SQ))
  if bd.is_check():
   ksq = bd.king(bd.turn)
   if ksq is not None:
    kx, ky = BX+chess.square_file(ksq)*SQ, BY+(7-chess.square_rank(ksq))*SQ
    s_chk = pygame.Surface((SQ, SQ), pygame.SRCALPHA); s_chk.fill((235, 50, 50, 120)); screen.blit(s_chk, (kx, ky))
    pygame.draw.rect(screen, RED, (kx, ky, SQ, SQ), 4)
  if sel is not None:
   s1 = pygame.Surface((SQ, SQ), pygame.SRCALPHA); s1.fill((252,232,131,140)); screen.blit(s1, (BX+chess.square_file(sel)*SQ, BY+(7-chess.square_rank(sel))*SQ))
   for t in tgs:
    tx, ty = BX+chess.square_file(t)*SQ, BY+(7-chess.square_rank(t))*SQ
    if bd.piece_at(t) is not None or bd.is_en_passant(chess.Move(sel, t)):
     s_cap = pygame.Surface((SQ, SQ), pygame.SRCALPHA); s_cap.fill((235, 65, 65, 95)); screen.blit(s_cap, (tx, ty))
     pygame.draw.rect(screen, RED, (tx, ty, SQ, SQ), 4)
    else:
     s2 = pygame.Surface((SQ, SQ), pygame.SRCALPHA); pygame.draw.circle(s2, (235,198,75,190), (SQ//2,SQ//2), 12); screen.blit(s2, (tx, ty))
  for sq, p in bd.piece_map().items():
   if anim and sq == anim['to']: continue
   im = pcs.get(('w' if p.color==chess.WHITE else 'b')+p.symbol().upper())
   if im: screen.blit(im, (BX+chess.square_file(sq)*SQ+(SQ-im.get_width())//2, BY+(7-chess.square_rank(sq))*SQ+(SQ-im.get_height())//2))
  if anim:
   t = min(1.0, (pygame.time.get_ticks()-anim['t0'])/220.0); ez = 1-(1-t)**3
   cx, cy = anim['x1']+(anim['x2']-anim['x1'])*ez, anim['y1']+(anim['y2']-anim['y1'])*ez
   if anim['im']: screen.blit(anim['im'], (cx+(SQ-anim['im'].get_width())//2, cy+(SQ-anim['im'].get_height())//2))
   if t >= 1.0: anim = None
  pygame.draw.rect(screen, PANEL, (BX, BY+BSZ+12, BSZ, 52), border_radius=8)
  av_me = get_av(40)
  if av_me: screen.blit(av_me, (BX+8, BY+BSZ+18))
  screen.blit(fm.render(f'{prof["name"]} ({prof["elo"]})', True, YEL), (BX+56, BY+BSZ+26))
  for ci, ck in enumerate(cap_w[-12:]):
   im_c = pcs.get(ck)
   if im_c: screen.blit(pygame.transform.smoothscale(im_c, (22,22)), (BX+320+ci*22, BY+BSZ+27))
  side = pygame.Rect(660, 16, 600, 688); pygame.draw.rect(screen, PANEL, side, border_radius=12); pygame.draw.rect(screen, (60,65,75), side, 2, border_radius=12)
  pygame.draw.rect(screen, CARD, (660, 16, 600, 48), border_radius=12)
  screen.blit(fb.render(T('moves'), True, YEL), (680, 27))
  txt_st = T('win') if (bd.is_checkmate() and bd.turn==chess.BLACK) else (T('lose') if bd.is_checkmate() else (T('draw') if bd.is_stalemate() else ((T('turnw') if bd.turn==chess.WHITE else T('turnb')) + (T('chk') if bd.is_check() else ''))))
  pygame.draw.rect(screen, CARD, (680, 80, 560, 46), border_radius=8)
  screen.blit(fb.render(txt_st, True, GRN if 'POBEDA' in txt_st or 'VICTORY' in txt_st else (RED if 'SAH' in txt_st or 'CHECK' in txt_st or 'PORAZ' in txt_st or 'DEFEAT' in txt_st else YEL)), (698, 91))
  pairs = [mv_hist[i:i+2] for i in range(0, len(mv_hist), 2)][-14:]
  start_num = max(1, (len(mv_hist)+1)//2 - 13)
  for idx_m, pr in enumerate(pairs):
   y_m = 142 + idx_m * 30
   if idx_m % 2 == 0: pygame.draw.rect(screen, (40,43,50), (680, y_m-3, 560, 28), border_radius=4)
   screen.blit(fs.render(f'{start_num+idx_m}.', True, MUT), (695, y_m))
   screen.blit(fm.render(pr[0], True, WHT), (745, y_m-2))
   if len(pr) > 1: screen.blit(fm.render(pr[1], True, WHT), (920, y_m-2))
  btn(pygame.Rect(680, 600, 130, 40), T('new'), mp=mp); btn(pygame.Rect(820, 600, 130, 40), T('menu'), mp=mp); btn(pygame.Rect(960, 600, 110, 40), T('mus'), act=mus, mp=mp); btn(pygame.Rect(1080, 600, 80, 40), lang, act=True, mp=mp, col_act=GRN); btn(pygame.Rect(1170, 600, 75, 40), 'FS', act=is_fs, mp=mp)
 win.blit(pygame.transform.smoothscale(screen, win.get_size()), (0, 0))
 pygame.display.flip(); clock.tick(60)
