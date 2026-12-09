"""Write <target>/<feature>/<feature>.json (argument: the target res/localization/uk folder) for the add-on:
- keys TE shows through the game's message font (dialogue, letters, tutorials: GAME_FONT) get the game's encoding
  (Cyrillic -> Latin-1 slots of our patched game font);
- other keys TE draws with its own Hylia atlas (U+0020..U+00FF only) are left out unless pure ASCII, so TE falls back
  to English there (owner's decision 2026-12-09, until TE lets a language bring a Cyrillic font);
- all other keys stay Unicode. make_dusk_mod.py and make_standalone_dusk.py run it."""
import json, pathlib, shutil, collections, sys
SRC = pathlib.Path(__file__).resolve().parent / 'uk'
DST = pathlib.Path(sys.argv[1])
M = json.loads(pathlib.Path(r'E:\Emulators\RomHacking\Zelda\Twilight Princess\GC + Wii\picoripi\translation_map.json').read_text('utf-8'))
M = {k: v for k, v in M.items() if len(k) == 1 and len(v) == 1}
used = set(M.values())
PUNCT = {'«': '"', '»': '"', '—': '-', '–': '-', '…': '...', '’': "'", 'ʼ': "'", '“': '"', '”': '"', ' ': ' '}
PREFIX = ('advanced_collection.', 'flurry.', 'boss_rush.tutorial.', 'dungeon_rush.tutorial.', 'names.',
          'map_markers.hints.', 'map_markers.compass.', 'map_markers.symbols.', 'map_markers.colors.',
          'map_markers.palette.', 'quick_access.')
EXACT = {'common.done', 'dungeon_rush.map_label', 'dungeon_rush.splits_section', 'dungeon_rush.customize.items_section',
         'rush.best', 'rush.best_2', 'rush.best_3', 'rush.best_seg', 'rush.close', 'rush.continue', 'rush.final_time',
         'rush.new_record_2', 'rush.pb', 'rush.pb_seg', 'rush.personal_best', 'rush.segment', 'rush.split_time',
         'rush.splits', 'rush.sum_of_best', 'rush.sum_of_best_2', 'rush.add_remove', 'rush.clear_slots', 'rush.fight',
         'rush.leaderboard', 'rush.leave_boss_rush', 'rush.start_cave', 'rush.start_master_rush'}
def hylia(k):
    if k.startswith('quick_access.quick_access.') or k in ('quick_access.description', 'quick_access.mods'): return False
    if k.endswith('.help') and not k.startswith('advanced_collection.'): return False
    # the load / reset / exit confirm dialogs are Rml (Unicode font)
    if k.startswith(('advanced_collection.load.', 'advanced_collection.reset.', 'advanced_collection.exit.')): return False
    if k.startswith('collection.'): return True          # item names, descriptions, quest letters and dialogue
    return k.startswith(PREFIX) or k in EXACT
# Of those, the texts that go through the game's message window (they carry game control codes like {V}, {N}, *...*).
# ponytail: inferred from the text, not checked in game; a wrong guess only shows English instead of Ukrainian.
GAME_FONT = ('flurry.', 'boss_rush.tutorial.', 'dungeon_rush.tutorial.', 'collection.ordon_quest.')
# English 'Style' is one lookup for the settings panel (Unicode font) and the map hint (Latin-1 atlas): only ASCII
# draws the same in both, so the word is Cyrillic look-alike Latin capitals.
ASCII = {'customization.stamina_bar.style': 'CKIH', 'common.done': 'OK', 'map_markers.palette.title': 'Скін  %d/%d',
         # the collection menu items are also the confirm buttons of the Rml dialogs
         'advanced_collection.settings.exit': 'Quit', 'advanced_collection.settings.load': 'Load',
         'advanced_collection.settings.reset': 'Reset'}
# 'Done' is shared the same way: 'OK' is ASCII.
bad = collections.Counter()
def enc(s):
    out = []
    for ch in s:
        if ch in M: out.append(M[ch])
        elif ch in PUNCT: out.append(PUNCT[ch])
        elif ord(ch) < 0x80 or (ord(ch) <= 0xFF and ch not in used): out.append(ch)
        else: bad[ch] += 1; out.append('?')
    return ''.join(out)
shutil.rmtree(DST, ignore_errors=True); n = dropped = 0
for p in SRC.glob('*/*.json'):
    d = json.loads(p.read_text('utf-8'))
    for k in list(d):
        if k in ASCII: d[k] = ASCII[k]
        if not hylia(k): continue
        if k.startswith(GAME_FONT): d[k] = enc(d[k]); n += 1
        elif not d[k].isascii(): del d[k]; dropped += 1
    q = DST / p.parent.name / p.name; q.parent.mkdir(parents=True, exist_ok=True)
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', 'utf-8', newline='\n')
print('encoded', n, 'left to English (Hylia)', dropped, 'unmapped', dict(bad))
