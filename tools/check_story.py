#!/usr/bin/env python3
"""Pre-render check for a Night story.json (run before tools/make_video.py).
Usage: python3 tools/check_story.py stories/<id>/story.json [...]
Exit 1 = fix before rendering."""
import json, re, sys
bad = 0
for path in sys.argv[1:]:
    s = json.load(open(path)); errs = []
    sc = s['scenes']
    words = sum(len(x.get('narration', '').split()) for x in sc)
    if not 60 <= words <= 100: errs.append(f'words {words} (target 60-100 = 25-40 s)')
    hw = len(s.get('hook_text', '').split())
    if not 3 <= hw <= 5: errs.append(f'hook_text {hw} words (need 3-5, with the time)')
    if not re.search(r'\d', s.get('hook_text', '')): errs.append('hook_text needs a clock time')
    if 'what would you do' not in sc[-1].get('narration', '').lower(): errs.append('last narration must ask "What would you do?"')
    fi = lambda x: (x['shots'][0].get('image_file') or x['shots'][0].get('prompt'))
    if fi(sc[0]) != fi(sc[-1]) and sc[-1]['shots'][-1].get('image_file') != fi(sc[0]): errs.append('loop: final shot must reuse the first shot image')
    for i, x in enumerate(sc):
        n_ = len(x.get('narration', '').split())
        if n_ / 2.3 / max(1, len(x['shots'])) > 4.2: errs.append(f'scene {i}: needs more shots (image change every 2-4 s)')
    if s.get('overlays_text_layer'): errs.append('one text layer only')
    first = re.split(r'(?<=[.!?])\s+', sc[0]['narration'].strip())[0]
    if s.get('hook_text', '').strip() not in (first, sc[0]['narration'].strip()): errs.append('hook_text differs from first sentence')
    for i, x in enumerate(sc):
        nar = x.get('narration', '').lower()
        for o in x.get('overlays', []):
            t = o.get('text', '')
            if o.get('kind') == 'choice':
                if len(t) > 24: errs.append(f'scene {i}: choice text {len(t)} chars (max 24, one line)')
                if len(re.split(r'\s+or\s+', t)) != 2: errs.append(f'scene {i}: choice needs two options with "or"')
            w = o.get('at_word')
            if w and w.lower() not in re.findall(r"[a-z']+", nar): errs.append(f'scene {i}: at_word "{w}" not in narration')
        for f in x.get('sfx', []):
            w = f.get('at_word')
            if w and w.lower() not in re.findall(r"[a-z']+", nar): errs.append(f'scene {i}: sfx at_word "{w}" not in narration')
    cap = s.get('post', {}).get('caption', '')
    if re.search(r'\b[ap]\.m\.', json.dumps(s), re.I): errs.append('a.m./p.m. in text (write "in the morning")')
    if len(re.findall(r'#\w+', cap)) != 5: errs.append('caption needs exactly 5 hashtags')
    yt = s.get('post', {}).get('youtube_title', '')
    if not yt or len(yt) > 100 or not yt.isascii(): errs.append('post.youtube_title missing/too long/non-ASCII (no local words)')
    yh = s.get('post', {}).get('youtube_hashtags', [])
    if not (2 <= len(yh) <= 3 and set(yh) <= {'#shorts', '#horrorstories', '#scarystories'}): errs.append('post.youtube_hashtags: 2-3 of #shorts #horrorstories #scarystories')
    print(('OK   ' if not errs else 'FAIL ') + path + (' | ' + '; '.join(errs) if errs else ''))
    bad += bool(errs)
sys.exit(1 if bad else 0)
