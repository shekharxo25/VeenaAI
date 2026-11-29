"""Writes project/canvas.json: one page per section, boards in rows, a title note per page."""
import json, os, sys, datetime

ROOT = sys.argv[1]
PHONE = (390, 844)
WIDE = (1440, 900)
GAP = 80

PAGES = [
    ('system', 'Design system', 'VeenaAI iOS design v2: the system', [
        ['Main', 'sys-colour', 'sys-type', 'sys-components'],
        ['sys-motion', 'sys-capture', 'sys-flow', 'sys-permissions', 'sys-rhythm']]),
    ('firstrun', 'First run', 'First run: give before you ask', [
        ['welcome', 'who', 'conditions', 'first-check', 'medicines', 'camera-ask', 'labs'],
        ['labs-confirm', 'targets', 'habits', 'budgets', 'notify-ask', 'plans']]),
    ('today', 'Today', 'Today: the plate, the day, the rhythm', [
        ['today', 'today-scrolled', 'nutrient', 'day-summary', 'week', 'rhythm'],
        ['logged', 'today-empty', 'offline']]),
    ('check', 'Check a meal', 'Check a meal: photo, voice, label, menu, search, verdict', [
        ['log-sheet', 'camera', 'photos', 'portion', 'voice', 'voice-confirm', 'barcode-scan', 'barcode-notfound', 'barcode', 'menu', 'search'],
        ['verdict-go', 'verdict-less', 'verdict-breakdown', 'swaps', 'verdict-skip', 'ask-first', 'urgent']]),
    ('kitchen', 'Kitchen', 'Kitchen: recipes with the kitchen\'s edits in pen', [
        ['kitchen', 'recipe', 'recipe-off', 'cooking', 'week-plan', 'shopping', 'family-meal']]),
    ('health', 'Health', 'Health: conditions, medicines, labs, the doctor', [
        ['health', 'lab-result', 'lab-review', 'scan-error', 'medicines-list'],
        ['medicine', 'health-conditions', 'visit-prep', 'readings']]),
    ('family', 'Family and account', 'Family, plans, settings and privacy', [
        ['family', 'caregiver', 'alerts', 'sharing'],
        ['settings', 'privacy', 'evidence']]),
    ('platform', 'Widgets and lock screen', 'Widgets, Live Activity and the lock screen', [
        ['widgets', 'lock-screen', 'live-activity']]),
    ('modes', 'Dark, Hindi, AX5', 'Every person, every mode: dark, Hindi and the largest text', [
        ['today-dark', 'verdict-dark', 'recipe-dark', 'today-hi', 'verdict-hi', 'verdict-hi-ax3', 'portion-hi-ax5', 'verdict-ax5']]),
]

TITLES = {}
LINKLESS = {'sys-colour', 'sys-type', 'sys-components', 'sys-motion', 'sys-flow', 'sys-permissions', 'sys-rhythm', 'widgets', 'lock-screen', 'live-activity'}

def board_title(name):
    p = os.path.join(ROOT, 'project', name + '.dc.html')
    if os.path.exists(p):
        s = open(p, encoding='utf8').read()
        a = s.find('<title>'); b = s.find('</title>')
        if a >= 0:
            return s[a + 7:b]
    return name

boards, order, notes = {}, [], {}
for pid, pname, title, rows in PAGES:
    y = 300
    maxw = 0
    for row in rows:
        x = 0
        h_row = 0
        for name in row:
            w, h = WIDE if (name == 'Main' or name.startswith('sys-')) else PHONE
            key = name + '.dc.html'
            if not os.path.exists(os.path.join(ROOT, 'project', key)):
                print('MISSING', key); continue
            e = {'x': x, 'y': y, 'w': w, 'h': h, 'title': board_title(name), 'page': pid}
            if w == PHONE[0]:
                e['radius'] = 44
            if name not in LINKLESS:
                e['is_interactive'] = True
            boards[key] = e
            order.append(key)
            x += w + GAP
            h_row = max(h_row, h)
        maxw = max(maxw, x - GAP)
        y += h_row + 120
    notes[pid + '-title'] = {'x': 0, 'y': 0, 'text': title, 'kind': 'title1', 'maxW': max(maxw, 1800), 'page': pid}

notes['system-read'] = {'x': 6080, 'y': 300, 'w': 520, 'page': 'system', 'fill': 'gray',
    'text': 'How to read this canvas\n\nPages run top to bottom through the product: first run, Today, checking a meal, Kitchen, Health, Family, the lock screen, then dark, Hindi and the largest text size.\n\nPress Play on any phone screen to click through it like the app.\n\nEvery phone screen has a Theme tweak (light or dark).\n\nAll nutrient values, lab values, limits and medicine rules are illustrative sample data, not clinical fact.\n\nThe written spec is DESIGN.md in the repository.'}

# keep Main first in order (entry)
order.remove('Main.dc.html'); order.insert(0, 'Main.dc.html')
idx = {
    'v': 3,
    'createdOnFiles': {'v': 1, 'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},
    'title': 'VeenaAI iOS design v2',
    'launch': {'view': 'canvas', 'page': 'system'},
    'pages': [{'id': pid, 'name': pname} for pid, pname, _, _ in PAGES],
    'boards': boards,
    'order': order,
    'notes': notes,
    'designSystems': [],
}
out = os.path.join(ROOT, 'project', 'canvas.json')
json.dump(idx, open(out, 'w'), indent=1, ensure_ascii=False)
print('wrote', out, len(boards), 'boards')
