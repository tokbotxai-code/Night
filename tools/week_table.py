#!/usr/bin/env python3
"""Build stories/tydzien-2026-12-02.md from rendered films 118..138 and copy cover/srt/post to published/."""
import json,os,shutil,datetime
ids=sorted(d for d in os.listdir('stories') if d[:3].isdigit() and 118<=int(d[:3])<=138)
slots=['00:00','03:00','20:00']; base=datetime.date(2026,12,2)
rows=[]
for n,i in enumerate(ids):
    o=f'output/{i}'
    if not os.path.exists(f'{o}/final.mp4'): continue
    p=json.load(open(f'{o}/post.json')); s=json.load(open(f'stories/{i}/story.json'))
    os.makedirs(f'published/{i}',exist_ok=True)
    for f in ('cover.jpg','captions.srt','post.json'): shutil.copy(f'{o}/{f}',f'published/{i}/{f}')
    d=base+datetime.timedelta(days=n//3)
    rows.append(f"| {i} | {d.day}.12.2026 {slots[n%3]} UK ({['19:00 ET','22:00 ET','20:00 UK'][n%3]}{' dzień wcześniej' if n%3<2 else ''}) | https://raw.githubusercontent.com/tokbotxai-code/Night/media/{i}/final.mp4 | {p['duration']:.1f} s | {s['voice']} | {p['caption'].replace('|','\\|')} | {p['tiktok_title'].replace('|','\\|')} | {p['firstCommentText']} | 8 |")
h="""# Tydzień 2.12–8.12.2026: filmy do zaplanowania w Metricool

Marka nightstories.tv (blogId 7593858), nigdy PepSafe. TikTok (z pierwszym komentarzem) i IG REEL jako DWA OSOBNE posty (IG minutę później, `firstCommentText` pusty przez pierwszy tydzień, `instagramData` REEL, isAiGenerated true). `isAigc: true`, PUBLIC_TO_EVERYONE, autoAddMusic false. Godziny UK (strefa marki Europe/London); zima, UK = UTC.
Seria: 118 = Post 6 (finał) „The Yellow Hours”, głos widzów brany jako B (brak komentarzy); pozostałe filmy samodzielne.

| id | publikacja (UK) | URL media | długość | głos | opis | tytuł TikTok | pierwszy komentarz (TikTok) | ocena strachu |
|---|---|---|---|---|---|---|---|---|
"""
open('stories/tydzien-2026-12-02.md','w').write(h+'\n'.join(rows)+'\n'); print(len(rows))
