#!/usr/bin/env python3
"""Builds the "Later Start Dates Overhaul" EU4 mod from the installed vanilla files.
Only files that change are written. Every change is dated after 1444.11.11 (or gated by a flag that only later starts have),
so the standard 1444 start is identical to vanilla. Usage: build.py OUTPUT_MOD_DIR"""
import re, os, sys, glob, shutil
G = os.path.expanduser('~/.local/share/Steam/steamapps/common/Europa Universalis IV')
OUT = sys.argv[1]
NAME = 'Later Start Dates Overhaul'
L1 = dict(encoding='latin-1', newline='')           # latin-1 round-trips every byte of the cp1252 files
DATED = re.compile(r'(?m)^[ \t]*(\d+)\.(\d+)\.(\d+)[ \t]*=[ \t]*\{')
log = []

def rd(p):
    with open(p, **L1) as f: return f.read()
def blank_comments(s): return re.sub(r'#[^\n]*', lambda m: ' ' * len(m[0]), s)
def blocks(s):
    """(date, start, end) of each top-level dated block; comments cannot confuse the brace count."""
    c = blank_comments(s); r = []; pos = 0
    while (m := DATED.search(c, pos)):
        n = 0; i = m.end() - 1
        while i < len(c):
            n += (c[i] == '{') - (c[i] == '}')
            if n == 0: break
            i += 1
        r.append((tuple(map(int, m.groups())), m.start(), i + 1)); pos = i + 1
    return r
def vals(b, key): return re.findall(r'(?<![\w])' + key + r'[ \t]*=[ \t]*"?([\w\-\']+)', blank_comments(b))
def ds(t): return '.'.join(map(str, t))

class File:
    def __init__(s, path):
        s.rel = os.path.relpath(path, G); s.t = s.orig = rd(path); s.add = []
    def edit(s, date, old, new, count=1):
        """regex-replace inside the dated block(s) of `date`; must match, or the build stops."""
        hit = 0
        for d, a, b in reversed(blocks(s.t)):
            if ds(d) != date or (count and hit >= count): continue
            nb, n = re.subn(old, new, s.t[a:b], count=count)
            if n: s.t = s.t[:a] + nb + s.t[b:]; hit += n
        if not hit: raise SystemExit(f'BUILD ERROR: {s.rel} {date}: pattern not found: {old}')
    def append(s, date, body): s.add.append(f'{date} = {{ {body} }}')
    def save(s):
        t = s.t
        if s.add: t = t.rstrip('\r\n \t') + '\r\n\r\n# Later Start Dates Overhaul\r\n' + '\r\n'.join(s.add) + '\r\n'
        if t == s.orig: return
        p = os.path.join(OUT, s.rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', **L1) as f: f.write(t)
        log.append(s.rel)
C = {os.path.basename(p)[:3]: File(p) for p in sorted(glob.glob(G + '/history/countries/*.txt'))}
P = {int(re.match(r'\d+', os.path.basename(p))[0]): File(p) for p in sorted(glob.glob(G + '/history/provinces/*.txt'))}
W = {os.path.basename(p)[:-4]: File(p) for p in glob.glob(G + '/history/wars/*.txt')}
REL = r'religion[ \t]*=[ \t]*'

# ---------------------------------------------------------------- 1. Church of England
ACT = (1534, 11, 3)                                  # vanilla enables Anglicanism on this day
e = C['ENG']
e.edit('1534.1.1', REL + 'protestant', '# religion set on 1534.11.3 (Act of Supremacy)')
e.append('1534.11.3', 'religion = anglican')
e.edit('1558.11.17', REL + 'protestant', 'religion = anglican')
e.edit('1646.5.5', r'add_government_reform = presidential_despot_reform', 'government = republic\r\n\tadd_government_reform = protectorate_parliament_reform')
e.edit('1646.5.5', r'set_legacy_government = \w+', '')
e.edit('1659.5.25', REL + 'protestant', 'religion = anglican')
e.edit('1659.5.25', r'set_legacy_government = \w+', '')
e.edit('1660.5.29', r'set_legacy_government = \w+', 'religion = anglican\r\n\tgovernment = monarchy\r\n\tadd_government_reform = english_monarchy')
e.edit('1672.1.1', REL + 'protestant', 'religion = anglican')
e.edit('1685.2.6', REL + 'catholic', '')  # James II was Catholic, the Church of England was not
e.edit('1688.12.11', REL + 'protestant', 'religion = anglican')
e.edit('1689.2.15', r'set_legacy_government = \w+', '')
C['GBR'].append('1534.11.3', 'religion = anglican')
C['GBR'].append('1707.5.12', 'government = monarchy add_government_reform = british_monarchy')

PENN = {956, 955, 2554, 2555, 2556, 2557, 4876, 957, 962}         # Quaker/Lutheran middle colonies
for i, f in P.items():
    owner = None; ang = False
    base = blank_comments(f.t); fb = blocks(f.t); head = base[:fb[0][1]] if fb else base
    o = vals(head, 'owner'); owner = o[-1] if o else None
    todo = []
    for n, (d, a, b) in sorted(enumerate(fb), key=lambda x: (x[1][0], x[0])):
        blk = f.t[a:b]; o = vals(blk, 'owner'); prev = owner
        if o: owner = o[-1]
        r = vals(blk, 'religion')
        if r and r[-1] == 'protestant' and owner in ('ENG', 'GBR') and i not in PENN:
            if d >= ACT: todo.append((a, b, 'swap')); ang = True
        elif r: ang = False
        # Disestablishment: the new republic has no Church of England
        if owner == 'USA' and prev in ('ENG', 'GBR') and ang and not r: todo.append((a, b, 'usa')); ang = False
    for a, b, k in sorted(todo, reverse=True):
        blk = f.t[a:b]
        blk = re.sub(REL + 'protestant', 'religion = anglican', blk) if k == 'swap' else blk[:-1] + 'religion = protestant }'
        f.t = f.t[:a] + blk + f.t[b:]
P[236].edit('1534.11.1', r'religion = anglican|religion = protestant', '')
P[236].edit('1534.11.1', r'reformation_center = protestant', '')
P[236].append('1534.11.3', 'religion = anglican')  # no reformation centre: it would convert the French and Dutch coasts
# Puritan counties conform again after the 1662 Act of Uniformity (vanilla leaves them Reformed forever)
for i in (1860, 1861, 233, 235, 240, 4371, 4372, 4373, 4376): P[i].append('1662.5.19', 'religion = anglican')
# Wales follows the Welsh Prayer Book and Bible instead of staying Catholic until 1750
for i in (241, 242, 4366, 4369):
    P[i].append('1588.1.1', 'religion = anglican'); P[i].edit('1750.1.1', REL + 'reformed', 'religion = anglican')
P[4375].append('1600.1.1', 'religion = anglican')    # Chester
P[244].append('1690.1.1', 'religion = anglican')     # Lancashire, the last recusant county
P[4361].append('1560.8.1', 'religion = reformed')    # East March was missed by the Scottish Reformation

# ---------------------------------------------------------------- 2. Empire and Reformation
for T, date, rel in [('NUM', '1533.1.1', 'protestant'), ('FRN', '1533.4.23', 'protestant'), ('MEM', '1525.1.1', 'protestant'),
        ('GOS', '1528.1.1', 'protestant'), ('LAU', '1531.1.1', 'protestant'), ('THU', '1531.1.1', 'protestant'),
        ('SHL', '1542.3.9', 'protestant'), ('RIG', '1530.1.1', 'protestant'), ('NSA', '1536.1.1', 'protestant'),
        ('NSA', '1578.1.1', 'reformed'), ('HES', '1605.1.1', 'reformed'), ('ANH', '1596.1.1', 'reformed'),
        ('BRE', '1581.1.1', 'reformed'), ('PAL', '1563.1.19', 'reformed'), ('PAL', '1576.10.27', 'protestant'),
        ('PAL', '1583.10.23', 'reformed'), ('PAL', '1685.5.27', 'catholic')]:
    C[T].append(date, f'religion = {rel}')
for i, date, rel in [(1876, '1533.4.23', 'protestant'), (83, '1578.1.1', 'reformed'), (1762, '1605.1.1', 'reformed'), (81, '1605.1.1', 'reformed'),
        (1874, '1581.1.1', 'reformed'), (58, '1596.1.1', 'reformed'), (77, '1563.1.19', 'reformed'), (1761, '1563.1.19', 'reformed'),
        (1757, '1556.4.19', 'protestant'), (1757, '1628.2.22', 'catholic'), (1872, '1531.1.1', 'protestant')]:
    P[i].append(date, f'religion = {rel}')
for i in (78, 4718): P[i].edit('1556.4.19', REL + 'protestant', 'religion = catholic')   # the Archbishop of Mainz never converted

# ---------------------------------------------------------------- 3. Governments lost to the reform rework
AUTO = 'government = monarchy\r\nadd_government_reform = autocracy_reform\r\n'
for T, date, ref in [('HAB', '1740.10.22', 'austrian_archduchy_reform'), ('POR', '1750.8.2', 'portuguese_monarchy_reform'),
        ('SPA', '1759.8.12', 'autocracy_reform'), ('SPA', '1813.12.11', 'autocracy_reform'), ('TUS', '1740.1.1', 'autocracy_reform'),
        ('PAR', '1731.1.21', 'autocracy_reform'), ('NAP', '1734.6.2', 'autocracy_reform'), ('MOD', '1737.10.27', 'autocracy_reform'),
        ('MOD', '1806.12.25', 'autocracy_reform'), ('MKL', '1740.1.1', 'autocracy_reform'), ('SIC', '1806.3.11', 'autocracy_reform'),
        ('SPI', '1796.10.14', 'autocracy_reform'), ('THU', '1775.9.3', 'autocracy_reform'), ('LUC', '1814.4.11', 'autocracy_reform')]:
    C[T].edit(date, r'government = monarchy', f'government = monarchy\r\n\tadd_government_reform = {ref}')
C['HAB'].edit('1556.10.2', 'autocracy_reform', 'austrian_archduchy_reform')
C['POR'].edit('1481.1.1', 'autocracy_reform', 'portuguese_monarchy_reform')
C['POR'].edit('1706.12.11', 'autocracy_reform', 'portuguese_monarchy_reform')
C['DAN'].append('1523.6.6', 'government = monarchy add_government_reform = feudalism_reform')   # Kalmar Union dissolved
C['NED'].append('1579.1.23', 'government = republic add_government_reform = dutch_republic')     # Union of Utrecht
C['GWA'].append('1731.1.1', 'government = monarchy add_government_reform = feudalism_reform')  # Scindia rule, Rajput kingdom no longer valid
C['USA'].append('1776.7.4', 'government = republic add_government_reform = american_republic')
MODERN = {'administrative_monarchy': ('monarchy', 'autocracy_reform'), 'constitutional_monarchy': ('monarchy', 'feudalism_reform'),
          'constitutional_republic': ('republic', 'oligarchy_reform'), 'administrative_republic': ('republic', 'oligarchy_reform'),
          'noble_republic': ('republic', 'noble_elite_reform'), 'republican_dictatorship': ('republic', 'presidential_despot_reform'),
          'theocratic_government': ('theocracy', 'leading_clergy_reform')}
KEEP = {'AHM', 'PAT', 'SER', 'HAM', 'BRE', 'RIG', 'POR', 'MNS', 'LEI', 'TYR', 'USA', 'SWI', 'TTL', 'GNV'}  # current reform already right: only drop the shim
for T, f in C.items():
    for d, a, b in reversed(blocks(f.t)):
        blk = f.t[a:b]
        if not (m := re.search(r'(?m)^(?![ \t]*#)(.*?)set_legacy_government[ \t]*=[ \t]*(\w+)', blk)): continue
        gov, ref = MODERN[m[2]]; has = 'add_government_reform' in blank_comments(blk)
        new = '' if T in KEEP or has else f'government = {gov} add_government_reform = {ref}'
        f.t = f.t[:a] + re.sub(r'set_legacy_government[ \t]*=[ \t]*\w+', new, blk) + f.t[b:]
C['NED'].edit('1747.11.22', r'government = monarchy add_government_reform = autocracy_reform', 'government = republic add_government_reform = dutch_republic')  # hereditary stadtholders, still a republic

# ---------------------------------------------------------------- 4. Disasters and set pieces that are already history
for T, date, flags in [('ENG', '1487.6.16', 'had_war_of_the_roses'), ('ENG', '1651.9.3', 'eng_civil_war_happened'),
        ('GBR', '1707.5.12', 'eng_civil_war_happened'), ('CAS', '1479.9.4', 'had_cas_civil_war ended_infantes_disaster_flag'),
        ('DAN', '1536.7.29', 'had_counts_feud'), ('SWE', '1523.6.6', 'swe_had_vasa_event'), ('SWE', '1543.7.1', 'had_the_dacke_feud'),
        ('FRA', '1598.4.13', 'had_religious_turmoil FRA_wars_of_religion_ended had_edict_de_nantes'),
        ('KHM', '1500.1.1', 'had_dark_age'), ('MAL', '1610.1.1', 'had_decline_of_mali'), ('AYU', '1688.8.1', 'had_siamese_revolution'),
        ('GEO', '1490.1.1', 'geo_crisis_completed'), ('HAB', '1711.5.1', 'hab_austria_hungary_revolt_flag'),
        ('TEU', '1466.10.19', 'pru_confederation_happened'), ('BOH', '1471.3.22', 'boh_hussite_aftermath_flag')]:
    C[T].append(date, ' '.join(f'set_country_flag = {x}' for x in flags.split()))
C['HAB'].append('1495.1.1', 'set_global_flag = italians_leave_hre')      # vanilla sets only the pre-Emperor name of this flag
for w, date, t in [('CrusadeOfVarna', '1444.11.12', 'rem_attacker = MOL'), ('DanishSwedishWar', '1457.1.2', 'rem_attacker = SHL'),
        ('HundredYearsWarFinalPhase', '1475.8.30', 'rem_defender = BRI'), ('SecondInterTimuridWar', '1461.1.2', 'rem_attacker = SIS'),
        ('Cliveswar', '1757.6.24', 'rem_defender = HAN')]: W[w].append(date, t)

# ---------------------------------------------------------------- 5. Capitals the country no longer owns
def state(f, date, keys):
    seq = []; bl = blocks(f.t); c = blank_comments(f.t); last = 0; head = ''
    for d, a, b in bl: head += c[last:a]; last = b
    head += c[last:]
    seq = [head] + [c[a:b] for d, a, b in sorted(bl, key=lambda x: x[0]) if d <= date]
    r = {}
    for s in seq:
        for k in keys:
            v = vals(s, k)
            if v: r[k] = v[-1]
    return r
BM = [(1453,5,29),(1492,1,1),(1508,12,10),(1579,1,23),(1618,5,23),(1701,9,1),(1718,12,17),(1756,5,15),(1763,2,16),(1775,4,19),(1776,7,4),(1789,7,14),(1792,9,21)]
capfix = 0
own = {}
for dt in BM:
    own[dt] = {}
    for i, f in P.items():
        s = state(f, dt, ('owner', 'base_tax', 'base_production'))
        if s.get('owner'): own[dt].setdefault(s['owner'], []).append((-float(s.get('base_tax', 0)) - float(s.get('base_production', 0)), i))
for T, f in C.items():
    cur = None; seen = None                         # capital in effect, last capital read from the file
    for dt in BM:
        l = own[dt].get(T)
        cap = state(f, dt, ('capital',)).get('capital')
        if cap and int(cap) != seen: cur = seen = int(cap)   # the file itself moved the capital
        if not l or not cap: continue
        ids = {i for _, i in l}
        want = seen if seen in ids else cur if cur in ids else min(l)[1]
        if want != cur: f.append(ds(dt), f'capital = {want}'); capfix += 1; cur = want

# `start_date = X` is an exact match in this engine, so it cannot mean "started after X". Dated history can:
# an entry runs only when the campaign starts on or after its date. Each needed date becomes a global flag.
START = {}
def started(date):
    y = date.split('.')[0]; START[y] = date; return f'has_global_flag = lsd_start_{y}'

# ---------------------------------------------------------------- 6. Start-up script, active only for later starts
def put(rel, text, bom=False):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8-sig' if bom else 'latin-1').write(text); log.append(rel)
def tier1(gov):
    """first-tier reforms of a government type, read from the game"""
    c = blank_comments(rd(G + '/common/governments/00_governments.txt')); i = re.search(r'(?m)^' + gov + r'\s*=\s*\{', c).end()
    i = c.index('reform_levels', i); i = c.index('reforms = {', i) + len('reforms = {')
    return ' '.join(f'has_reform = {x}' for x in c[i:c.index('}', i)].split())
STEPS = [('1492.1.1', 140), ('1508.1.1', 180), ('1579.1.1', 480), ('1618.1.1', 760), ('1701.1.1', 1100), ('1756.1.1', 1500), ('1789.1.1', 1900)]
prog = ''
for n, (d, v) in enumerate(STEPS):
    end = f'NOT = {{ {started(STEPS[n+1][0])} }} ' if n + 1 < len(STEPS) else ''
    prog += f'\tif = {{\n\t\tlimit = {{ {started(d)} {end}NOT = {{ government = native }} NOT = {{ government = tribal }} is_colonial_nation = no }}\n\t\tchange_government_reform_progress = {v}\n\t}}\n'
put('common/scripted_effects/lsd_startup_effects.txt', f'''# Later Start Dates Overhaul: runs once per country from event lsd_startup.1. Nothing here applies to a 1444 start.
lsd_startup_effect = {{
	# Reform progress a country would have earned by this date (vanilla starts everyone at zero)
{prog}	# A few countries lose their history reform on load at some dates; give them a plain one
	if = {{
		limit = {{ government = monarchy NOT = {{ OR = {{ {tier1('monarchy')} }} }} }}
		add_government_reform = feudalism_reform
	}}
	if = {{
		limit = {{ government = republic NOT = {{ OR = {{ {tier1('republic')} }} }} }}
		if = {{ limit = {{ culture_group = latin }} add_government_reform = signoria_reform }}
		else = {{ add_government_reform = oligarchy_reform }}
	}}
}}
''')
# EU4 merges only the event list of a second on_startup block and ignores direct effects, so go through an event.
put('common/on_actions/lsd_on_actions.txt', 'on_startup = {\n\tevents = {\n\t\tlsd_startup.1\n\t}\n}\n')
put('events/lsd_startup.txt', '''namespace = lsd_startup
country_event = {
	id = lsd_startup.1
	title = "x"
	desc = "x"
	picture = ADVISOR_eventPicture
	hidden = yes
	is_triggered_only = yes
	trigger = { ''' + started('1453.1.1') + ''' NOT = { has_country_flag = lsd_startup_done } }
	immediate = {
		set_country_flag = lsd_startup_done
		lsd_startup_effect = yes
	}
	option = { name = "x" }
}
''')
g = File(G + '/events/Incident_Great_Peasants_War.txt')
i = g.t.index('id = great_peasant_war.1'); j = g.t.index('trigger = {', i) + len('trigger = {')
g.t = g.t[:j] + '\r\n\t\tNOT = { ' + started('1525.6.1') + ' } # already fought before later start dates' + g.t[j:]; g.save()

# One-time national events with "not before year Y" but no end: skip them when the campaign starts 60+ years after Y.
# Only when is_year is a direct condition of the trigger; nested in an OR it is an alternative to a mission reward.
SKIP = {'USADLC.txt', 'AmericanRevolution.txt', 'RandomEvents.txt', 'Natives.txt', 'flavorGOT.txt'}   # overridden by Divided Colonies
def close(c, i):
    n = 0
    while True:
        n += (c[i] == '{') - (c[i] == '}'); i += 1
        if n == 0: return i
gated = []
for path in sorted(glob.glob(G + '/events/*.txt')):
    if os.path.basename(path) in SKIP: continue
    f = File(path)
    if f.rel == g.rel: continue
    c = re.sub(r'"[^"\n]*"', lambda m: '"' + '_' * (len(m[0]) - 2) + '"', blank_comments(f.t)); ins = []
    for m in re.finditer(r'(?m)^(?:country|province)_event\s*=\s*\{', c):
        a = m.end() - 1; e = c[a:close(c, a)]
        if re.search(r'is_triggered_only\s*=\s*yes', e) or not re.search(r'fire_only_once\s*=\s*yes', e): continue
        tm = re.search(r'\n[ \t]+trigger\s*=\s*\{', e)
        if not tm: continue
        i = tm.end() - 1; tr = e[i:close(e, i)]
        top = ''; n = 0
        for ch in tr:
            n -= ch == '}'
            if n == 1: top += ch
            n += ch == '{'
        y = re.search(r'\bis_year\s*=\s*(\d+)', top)
        if not y or not re.search(r'\b(?:was_|is_or_was_)?tag\s*=\s*[A-Z]{3}\b', tr): continue
        if re.search(r'(?i)not\s*=\s*\{\s*(?:is_year|start_date)', tr) or int(y[1]) + 60 > 1792: continue
        ins.append((a + i + 1, int(y[1]) + 60)); gated.append(re.search(r'\bid\s*=\s*([\w.]+)', e)[1])
    for pos, y in reversed(ins): f.t = f.t[:pos] + f'\r\n\t\tNOT = {{ {started(f"{y}.1.1")} }} # Later Start Dates: long past' + f.t[pos:]
    f.save()
for y, date in sorted(START.items()): C['HAB'].append(date, f'set_global_flag = lsd_start_{y}')
for f in [*C.values(), *P.values(), *W.values()]: f.save()
desc = f'name="{NAME}"\nversion="1.0"\ntags={{\n\t"Historical"\n\t"Gameplay"\n\t"Fixes"\n}}\nsupported_version="v1.37.*"\n'
put('descriptor.mod', desc)
print(f'{len(log)} files written, {capfix} capital fixes, {len(gated)} one-time events gated')
