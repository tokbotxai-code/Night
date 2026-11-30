#!/usr/bin/env python3
"""Compact story builder: python3 tools/build_story.py spec.json  -> stories/<id>/story.json
spec: id,title,voice,hook_type,imgs[list of bank files],lines[list of narration],choice,caption_q,comment,tag"""
import json,sys,os
import shutil
def cp(n,i):
    os.makedirs(f'stories/{i}',exist_ok=True)
    src=n if '/' in n else f'stories/_bank/{n}'
    b=os.path.basename(src)
    if os.path.abspath(src)!=os.path.abspath(f'stories/{i}/{b}'): shutil.copy(src,f'stories/{i}/{b}')
    return b
sp=json.load(open(sys.argv[1]))
for f in (sp if isinstance(sp,list) else [sp]):
    imgs=f['imgs']; L=f['lines']; sc=[]
    motions=['slow_zoom_in','zoom_in','slow_zoom_in','pan_right','zoom_in']
    for i,t in enumerate(L):
        img=cp(imgs[i%len(imgs)],f['id'])
        s={"narration":t,"pre":0.1,"post":0.3 if i==0 else 0.5,"shots":[{"image_file":img,"motion":"shake" if i==0 else motions[i%len(motions)]}],"sfx":[]}
        if i==0: s["sfx"]=[{"type":"hit","at":0.0},{"type":"vibrate","at":0.5}]
        elif i%3==2: s["sfx"]=[{"type":"drone","at":0.0,"until":"end"}]
        elif i%3==1 and i>3: s["sfx"]=[{"type":"riser","at":0.0,"until":"end"}]
        if i==len(L)-1: s["sfx"]=[{"type":"hit","at":0.0}]
        sc.append(s)
    first=L[0]
    sc.append({"narration":f['ask'],"pre":0.1,"post":0.6,"shots":[{"black":True}],"sfx":[],"overlays":[{"kind":"choice","text":f['choice'],"at_word":f['ask'].split()[0].lower().strip('.,'),"until":"end"}]})
    sc.append({"narration":"","pre":0.1,"post":0.5,"shots":[{"image_file":cp(imgs[0],f["id"]),"motion":"zoom_in"}],"sfx":[]})
    d={"id":f['id'],"title":f['title'],"tts":"qwen","voice":f['voice'],"speed":0.9,
       "style_prompt":"dark blue cinematic night, faceless silhouette, fog, minimal interior, no text, no watermark",
       "hook_text":first,"hook_scenes":1,"hook_type":f['hook_type'],"scenes":sc,
       "post":{"caption":f['caption'],"tiktok_title":f['title'],"firstCommentText":f['comment'],"cover_ms":1500}}
    os.makedirs(f"stories/{f['id']}",exist_ok=True)
    json.dump(d,open(f"stories/{f['id']}/story.json","w"),indent=1,ensure_ascii=False)
    print(f['id'],sum(len(s['narration'].split()) for s in sc))
