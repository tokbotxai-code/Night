# Night: zasady kanału

Kanał TikTok z **oryginalnymi** horror stories po angielsku, rynek **USA/UK**.
Format: faceless, 9:16, **61–90 s** (Creator Rewards płaci od 61 s, a krótsze filmy mają wyższy % obejrzeń do końca). Lektor AI, tła AI, napisy słowo po słowie, efekty dźwiękowe.
Ten plik jest źródłem prawdy dla ludzi i dla autopilota. Ustawienia techniczne są w `channel.json`.

## 0. Zamrożenie zasad 31.10–7.11 (decyzja właściciela 31.10)
- Przez 7 dni nie zmieniaj zasad, godzin ani formatów (poza naprawą błędów). Realizuj testy z sekcji „Seria i styl” w podanej kolejności i zapisuj wyniki w LOG.md (typ hooka, styl, seria, wyświetlenia po 48 h z aplikacji lub Metricool). Zmiany zasad dopiero po przeglądzie wyników i po zgodzie właściciela.

## 0a. Nowe zasady od 6.11.2026 (decyzja właściciela 3.11, „wszystko”; zastępują zamrożenie od tego dnia)
1. **Lektor mówi godziny po ludzku.** Renderer (`spoken()` w `tools/make_video.py`) zamienia „3:07 a.m.” na „seven minutes past three in the morning”, „3 a.m.” na „three in the morning”; napisy na ekranie zostają z cyframi. Stosuje się tylko do nowych filmów.
2. **Test krótkich filmów 30–45 s** (ok. 85–120 słów): jeden z trzech filmów dziennie (slot 22:00 ET) jest krótki, pozostałe zostają 61–90 s. Struktura ta sama (hook, sprzeczność, eskalacja, twist, pętla), skróć eskalację. W LOG.md oznacz „short”, porównaj po 7 dniach średnie wyświetlenia i % obejrzeń do końca z długimi. Próg oceny strachu ≥ 8 dalej obowiązuje.
3. **Nowa seria „backrooms”** (jedna seria na raz, 4–6 odcinków, własny świat, własna nazwa, ten sam narrator i miejsce, każdy odcinek urywa sprawę; „Post N |” w opisie). Nic cudzego: nie kopiuj cudzych serii, tytułów ani zdarzeń. Zastępuje „The Quiet Floor” jako bieżącą serię. Pierwszy odcinek w jednym ze slotów od 6.11. Reguły stylu i bezpieczeństwa z sekcji 1 bez zmian.
4. **Przegląd wyników 7.11 (i co poniedziałek):** raport z podziałem na styl, typ hooka, długość (krótki/długi), godzinę i serię. Małe korekty (tematy, typy hooków, kolejność odcinków) stosuj od razu; zmiany godzin, formatów lub zasad proponuj w raporcie i czekaj na zgodę właściciela.
5. **Gotowych i zaplanowanych filmów nie renderuj ponownie ani nie edytuj** (oszczędność kredytów). Poprawki dotyczą tylko nowych filmów.
6. **Nigdy nie planuj ponownie filmu, który już został opublikowany** (decyzja właściciela 4.11: powtórki 019 i 026 po 1–4 dniach). Wolny slot uzupełnij nowym filmem; jeśli go nie ma, zostaw slot pusty i napisz to w raporcie. Sprawdź przed planowaniem w `getScheduledPosts` (14 dni wstecz), czy `media` albo opis nie powtarza opublikowanego filmu.
7. **Próg strachu: minimum 8 (cel 9), decyzja właściciela 4.11 po wycofaniu 10/10.** Obowiązuje sekcja 2 „Zasada nadrzędna”.
8. **Bez „a.m./p.m.” w tekście i na filmie (decyzja właściciela 5.11, od następnego filmu).** Godziny piszemy słownie: „3:23 in the morning”, „4:35 in the afternoon”, „11:48 in the evening” (nie „3:23 a.m.”, „4:35 p.m.”). Dotyczy hooka, narracji, napisów na ekranie, opisów, tytułów, pytań A/B i komentarzy. Renderer (`written()` w `tools/make_video.py`) zamienia „a.m./p.m.” w całym story.json automatycznie, a lektor dalej czyta godzinę po ludzku (`spoken()`), ale **pisz od razu w nowej formie**, żeby hook i opis w Metricool były takie same. Godzina w hooku zostaje (zasada „konkretna godzina”). Gotowych i zaplanowanych filmów nie zmieniamy (reguła 5).

## 1. Treść (najważniejsze)

- **Tylko oryginalne historie.** Nie przerabiaj creepypast, wątków z r/nosleep, filmów, odcinków ani cudzych TikToków.
  Wolno korzystać ze znanych motywów (pukanie o 3:00, ktoś podszywa się pod bliską osobę), ale fabuła, twist i zdania muszą być nasze.
- **„True story” wolno pisać (decyzja właściciela 31.10, zastępuje dawny zakaz).** W hooku, opisie i hashtagu można używać „true story”, „storytime”, `#truestory` (konwencja gatunku, tak robią wzorcowe konta). **Nadal obowiązuje:** historia jest w całości fikcyjna; **bez prawdziwych osób, zbrodni, ofiar, nazw miejscowości i marek** (fikcyjne imiona i nazwy miejsc); bez zmyślonych „dowodów” (rzekomych nagrań, artykułów, danych policji); oznaczenie AI (`isAigc: true`) dla filmów z obrazami AI; zero treści, które mogłyby skłonić widza do szukania prawdziwego człowieka lub miejsca. Gdy komentarze pytają „czy to prawda?”, odpowiadaj tylko żartobliwie lub uchylająco, bez przysięgania, że to się stało naprawdę.
- **Bez naruszeń zasad TikToka:** bez gore, krwi w kadrze, samookaleczeń, broni wymierzonej w ludzi, przemocy wobec dzieci i zwierząt
  oraz treści seksualnych. Strach budujemy sugestią: cień, dźwięk, wiadomość, ktoś, kto się nie odwraca.
- **Język:** amerykański angielski (US spelling, „mom”, „a.m.”), zrozumiały też w UK. Bez slangu tylko z jednego kraju.
- Narracja w 1. osobie, czas przeszły, krótkie zdania (najlepiej poniżej 12 słów). **160–200 słów na film** (Kokoro: zmierzone na 005, 160 słów + 8,5 s pauz = 63,5 s). Jeśli polecenie zadania podaje mniej słów, obowiązuje ta reguła.

### Straszniej (decyzja właściciela 29.10): w ramach zasad TikToka, bez gore i krwi
- **Zamiast tłumaczyć, zostaw niewiadomą.** Najstraszniejsze jest to, czego narrator nie rozumie. Bez wyjaśnienia, kto lub co to było.
- **Zwykłe miejsce, jedna rzecz nie na swoim miejscu.** Kuchnia, klatka schodowa, samochód: zwykły dom z jednym szczegółem, który nie pasuje (drzwi, których nie było, głos o złej porze, telefon z własnym numerem).
- **Eskalacja przez bliskość, nie przez potwora:** dźwięk za ścianą → w tym samym pokoju → ktoś już zna nasz plan. Co 4–7 s coś bliżej.
- **Ciche cięcie przed końcem:** 1–2 s ciszy i czarnego kadru przed twistem, potem jedno zdanie. Cisza straszy bardziej niż efekt.
- **Twist odwraca rolę narratora** (to ja byłem tym, kogo się bali; to nie on do mnie dzwonił), a nie dokłada straszaka.
- **Koniec bez ulgi:** ostatnie zdanie nie zamyka historii. Bez „i wszystko się skończyło dobrze”.
- Dalej obowiązuje: bez krwi w kadrze, samookaleczeń, przemocy wobec dzieci i zwierząt, bez prawdziwych miejsc i osób, oznaczenie AI. Straszymy sugestią.

### Seria i styl (decyzja właściciela 31.10, wzór: konto z serią „Post 1 |” i playlistą, 216 tys. polubień, 26 tys. zapisów)
- **Jedna oryginalna seria na raz, 4–6 odcinków.** Ten sam narrator, to samo miejsce i jeden motyw przewodni, każdy odcinek kończy się urwaną sprawą, która prowadzi do następnego (nie rozwiązuj wszystkiego). W opisie zaczynaj od „Post N |” (np. „Post 2 | …”) i wpisz nazwę serii. Nazwę i fabułę wymyślasz sam, **nie kopiuj cudzej serii, tytułu ani zdarzenia**. Właściciel zakłada playlistę o nazwie serii w aplikacji i dodaje do niej odcinki; wypisz w raporcie, który odcinek wyszedł, żeby mógł to zrobić. To zastępuje dotychczasowy limit „Part 2, max 3 części” dla tej jednej serii; pozostałe filmy zostają samodzielne.
- **Hook = zdarzenie, które dotyka wszystkich albo kogoś bliskiego, z konkretną godziną** (np. „At 3:07 a.m. …”). Pierwsze zdanie nie może się rozwiązać w opisie: opis urywa się w połowie zdania i kończy „…” przy hooku, pytanie A/B dopiero niżej.
- **Test stylu: płaska ilustracja zamiast ciemnych zdjęć.** Przez 2 filmy w tygodniu (jeden w serii, jeden samodzielny) użyj w `style_prompt`: „flat vector illustration, minimal shapes, night sky with moon and stars, dark navy background, one glowing orange accent colour, no text, no faces”. Reszta bez zmian (bez twarzy, bez krwi). W LOG.md zapisz, które filmy były w tym stylu, żeby porównać wyniki z resztą po 48 godzinach.
- Napisy: wyróżnij aktualnie czytane słowo kolorem (żółty), tak jak już mamy słowo po słowie.
- **Priorytet testu stylu (31.10, po trzech wzorach od właściciela): postać bez twarzy w stylu low-poly 3D.** Główny bohater serii to jedna, zawsze ta sama gładka, bezlicowa figura (ciemna, kanciasta, jak manekin), widziana z boku lub z tyłu w zwykłych wnętrzach i na ulicy w niebieskim świetle nocy. `style_prompt`: „low-poly 3D render, faceless smooth mannequin character, angular simple shapes, soft blue night lighting, fog outside the window, minimal interior, no text, no face”. To pierwszy test (pierwszy odcinek serii). Płaska ilustracja i „cinematic fog” poniżej są drugim i trzecim wyborem: użyj ich tylko, gdy low-poly nie wyjdzie po dwóch próbach.
- **Napisy: jedno duże słowo na środku ekranu** (białe, gruby czarny obrys), zmieniane w rytmie lektora, zamiast linijek na dole. To ma ten sam kolor wyróżniający co wyżej; sprawdź, czy dolne 20% ekranu zostaje wolne (zasady strefy bezpiecznej TikToka).
- **Opis (5 hashtagów, limit TikToka):** pierwsza linijka urwana w pół zdania z 1–2 emotkami (np. „He should not have… 😨”), potem dokładnie 5 tagów: `#horrortok #storytime #horrorstoriestok #scarystories #fyp` (jeden tematyczny zamiast `#fyp`, gdy pasuje). `#truestory` wolno (patrz sekcja 1).
- **Kontrola własnej serii (31.10, po przeglądzie planu):** odcinek 1 serii „The Quiet Floor” ma hook „At 3:07 a.m. every phone in my building rang…”, zbyt bliski cudzemu filmowi („At 3:07 AM every phone in town got the same alert”). Kolejne odcinki **nie używają godziny 3:07 ani wzorca „wszystkie telefony”**; prowadź serię w inną stronę (inny motyw, inna godzina). Przed publikacją porównaj hook z listą cudzych hooków wspomnianych w tym pliku i zmień, jeśli powtarza godzinę lub zdarzenie.
- **Komentarz na IG (poprawka 31.10):** w poście z providerem `instagram` pole `firstCommentText` ma być **puste** przez pierwszy tydzień (do 7.11). Ten sam komentarz zostaje tylko dla TikToka, więc przy poście na dwie sieci zrób dwa osobne posty (TikTok z komentarzem, IG bez), albo wyślij jeden bez komentarza.
- **Wariant „instrukcja pracy” (decyzja właściciela 31.10, wzór: film z 1,9 mln polubień; to wyjątek, nie norma):** raz na 3–4 filmy napisz historię w 2. osobie jako zasady lub instrukcje nowej pracy („You've been hired as … Rule 1: …”). Wymyśl własną pracę i własne miejsce (nie nocny stróż marketu, nie hotel; wybierz coś mniej oklepanego: pralnia całodobowa, stacja kontroli, nocny konserwator biblioteki, windziarz w pustym biurowcu itp.), z fikcyjną nazwą miejsca i bez prawdziwych marek. Zasady zdradzają stopniowo, że coś jest nie tak; ostatnia zasada łamie poprzednią. Opis zaczyna się od linijki w stylu „Job alert: we're looking for a …” z flagami 🇺🇸🇬🇧. To wyjątek od reguły 1. osoby z sekcji 1.
- **Drugi test stylu:** jedno ujęcie lokacji w stylu „cinematic fog”: „cinematic night scene, thick fog, teal green colour grade, one bright neon or fluorescent light source, wet floor reflections, no people, no text”. Porównaj z płaską ilustracją i z dotychczasowym stylem; zapisz w LOG.md, który styl wyszedł lepiej po 48 godzinach.

### Struktura (sprawdzona na filmie #1)

| Czas | Element | Zasada |
|---|---|---|
| 0–3 s | **Hook** | Pierwsze zdanie zawiera cały niepokojący konflikt. Ten sam hook na ekranie (`hook_text`). |
| 3–8 s | Sprzeczność | Zdanie, które zmienia sens hooka („…mama siedziała obok mnie”). Pod nie mocny `hit`. |
| 8–35 s | Eskalacja | Co 4–7 s nowy sygnał (dźwięk, wiadomość, cień). Zmiana kadru co 3–6 s. |
| 35–55 s | **Twist** | Odwraca to, w co widz uwierzył. Najlepiej jako SMS albo szept. |
| 55–65 s | Obraz końcowy | Powolny ruch, cięcie do czerni. Bez wyjaśniania. |
| ostatnie 5 s | Pytanie + pętla | Pytanie z wyborem A/B do komentarzy, a ostatni kadr = pierwszy kadr (zapętlenie). |

## 2. Produkcja

```
pip install -r requirements.txt          # + ffmpeg w systemie
python3 tools/make_video.py stories/<id>/story.json --preview   # szybki podgląd 540x960
python3 tools/make_video.py stories/<id>/story.json             # finał 1080x1920
```

- Wynik trafia do `output/<id>/`: `final.mp4`, `cover.jpg`, `captions.srt`, `post.json` (katalog w `.gitignore`).
- Cel: **65–90 s**. Film powyżej 90 s skróć tekstem. Skrypt przerywa pracę dopiero poniżej 61 s lub powyżej 180 s (bezpiecznik). Długość koryguj tekstem i pauzami `pre`/`post`, nie flagą.
  Orientacyjnie (Kokoro, speed 0.9): 1 słowo ≈ 0,34 s plus pauzy (zwykle ok. 8 s). Celuj w ≥ 65 s, żeby mieć zapas nad limitem 61 s.
- Lektor (od odcinka 005): **Kokoro** (licencja Apache 2.0, bezpieczna przy zarabianiu), głos **am_michael**, `speed 0.9`.
  W story.json: `"tts": "kokoro", "voice": "am_michael", "speed": 0.9` (skopiuj z 001). Modele (~350 MB) skrypt pobiera sam do `~/.cache/kokoro`.
  **Nie używaj edge-tts** w nowych filmach (niejasna licencja komercyjna; nie ma go w requirements.txt, ponowny render 001–004 wymaga `pip install edge-tts`). Odcinki 001–004 zostały nagrane edge-tts i zostają bez zmian.
  Kokoro nie podaje czasu słów: skrypt nagrywa każde zdanie osobno (dokładny początek zdania, pauza 0,28 s) i szacuje słowa tylko wewnątrz zdania. Krótkie zdania = najlepsza synchronizacja.
- Tła: Cloudflare Workers AI (lucid-origin, potem phoenix-1.0 i flux-schnell; darmowy limit dzienny), a na końcu Pollinations. Przy błędzie 429 skrypt sam przechodzi do następnego źródła. Najlepszą jakość daje lucid-origin; kadry od właściciela (`image_file`) są opcją dodatkową.
  Obrazy są cache'owane po prompcie, więc ten sam prompt daje ten sam kadr (tak robimy pętlę).
- Prompty obrazów: opis kadru po angielsku, bez tekstu w obrazie. **Nie pokazuj twarzy wprost** (cień, tył głowy, rozmycie).
  Styl dokleja `style_prompt` z pliku historii, więc trzymaj go identycznym między filmami.
- Dźwięki są syntetyzowane w `tools/sfx.py` (bez licencji zewnętrznych): `vibrate`, `hit`, `knock3`, `creak`, `tv`, `drone`, `riser`, `heartbeat`.
- Głośność: loudnorm −14 LUFS. Bitrate do 2 Mb/s: film ma ok. 7–20 MB.

### Zasada nadrzędna: publikuj tylko najlepszą wersję (decyzja właściciela 31.10, po filmie Halloween)
- **Wada zauważona przed publikacją = naprawiasz przed publikacją**, a nie opisujesz jej w raporcie. Jeśli arkusz klatek, tekst lub ocena straszności pokazuje słabe miejsce (ciemne albo czarne kadry, brak wyraźnego obrazu w kluczowym momencie, oczywiste zakończenie, ucięty napis), przerób scenę (nowy prompt, jaśniejsze ujęcie, lepszy twist) i wyrenderuj ponownie, **zanim** zaplanujesz film. Dopiero film bez znanych wad idzie do Metricool.
- **Przed publikacją oceń film w skali 1–10 pod kątem strachu** (z arkusza klatek i scenariusza), uczciwie, bez zawyżania. **Wymagane minimum to 8 (cel 9).** Poniżej 8: popraw (wyraźne jasne ujęcie głównej postaci bez twarzy w kluczowej chwili, więcej ciszy przed zakończeniem, mniej oczywisty koniec, lepszy twist, wymiana słabych obrazów) i oceń ponownie. Maksymalnie trzy poprawki na film; jeśli po nich film nadal ma poniżej 8, **nie publikuj go**, zostaw stary slot z poprzednim filmem (albo pusty) i opisz w raporcie, co nie wyszło (decyzja właściciela 31.10: „nic poniżej 8”).
- W raporcie podaj ocenę końcową i co poprawiłeś, nie listę wad opublikowanego filmu.
- Dotyczy też filmów „extra” robionych na prośbę właściciela.

### Kontrola jakości przed publikacją (obowiązkowa)

**Kod wyjścia 3 z make_video.py** (od 31.10) oznacza, że co najmniej jedno ujęcie ma ciemny zapas zamiast obrazu (limit 402/503 generatora). Skrypt wypisuje, które prompty. Zmień je (krótszy, prostszy opis) i wyrenderuj ponownie; film z kodem 3 nie idzie do Metricool.

0. **Kontrole tekstu (dopisane 31.10 po samoocenie autopilota):** (a) `hook_text` ma być **dosłownie tym samym zdaniem** co pierwsze zdanie lektora (sprawdź przed renderem; nie skracaj w jednym z nich); (b) cała narracja w jednym czasie (przeszły), bez zmiany czasu w środku zdania; (c) tekst `choice` na końcu to dwie pełne opcje, każda max 3 słowa i bez ucinania (np. „TURN AROUND  or  STARE AT THE CURTAIN” albo „DOOR  or  COUCH”), nie „Turn or Curtain”; (d) po wyrenderowaniu **obejrzyj arkusz klatek każdego filmu** (nie tylko pierwszego), a ujęcia prawie czarne wymień (zmień prompt, bo Pollinations po błędzie 402/503 zwraca ciemny kadr); (e) po zaplanowaniu wywołaj `getScheduledPosts` na 48 h i sprawdź, czy każdy slot ma jeden film i brak ERROR; (f) tekst 160–200 słów (poniżej 160 dopisz zdania eskalacji).

1. Długość 61–90 s (cel 65–90 s; skrypt blokuje tylko <61 s i >180 s).
2. Zrób arkusz klatek (`ffmpeg ... -vf tile=5x3`) i obejrzyj go: żadnych napisów, logo ani zniekształconych twarzy w tłach, nic nie zasłania napisów.
   Złe tło wymień: zmień prompt i wyrenderuj ponownie.
3. Napisy nie mogą wchodzić w dolne 20% ekranu ani w prawy pas 120 px (tam jest interfejs TikToka). Skrypt trzyma się tych stref.

## 3. Format `story.json`

```jsonc
{
  "id": "002-krotki-slug",             // numer kolejny + slug, taki sam jak nazwa katalogu
  "title": "...",                      // roboczy tytuł (tytuł TikToka)
  "tts": "kokoro", "voice": "am_michael", "speed": 0.9,  // skopiuj z 001 (odcinki 001–004 były na edge-tts)
  "style_prompt": "...",               // skopiuj z 001 bez zmian
  "hook_text": "...",                  // tekst hooka na górze ekranu
  "hook_scenes": 2,                    // przez ile pierwszych scen widać hook
  "scenes": [{
    "narration": "...",                // "" = scena bez lektora (np. pętla)
    "pre": 0.1, "post": 0.4,           // pauzy w sekundach
    "shots": [{"prompt": "...", "motion": "zoom_in|slow_zoom_in|zoom_out|pan_right|shake"}, {"black": true}],
    "flicker": true,                   // migotanie jak od telewizora
    "captions": true,
    "sfx": [{"type": "hit", "at_word": "next"}, {"type": "tv", "at": 0.0, "until": "end", "gain": 0.5}],
    "overlays": [
      {"kind": "sms", "sender": "Mom", "text": "...", "time": "3:12 AM", "at_word": "Open", "until": "end", "slot": 0},
      {"kind": "title", "text": "...", "at": "end", "until": 3.0},
      {"kind": "choice", "text": "DOOR  or  COUCH", "at_word": "door", "until": "end"}
    ]
  }],
  "post": {"caption": "...", "tiktok_title": "...", "cover_ms": 1500}
}
```

Znaczniki czasu: `at` to sekundy od początku sceny albo `"end"` (koniec lektora), `at_word` to pierwsze wystąpienie słowa w narracji sceny,
`until` to `"end"` (koniec sceny) albo długość w sekundach.

## 4. Publikacja (Metricool)

- **Tylko marka `nightstories.tv` (blogId 7593858, TikTok @nightstories.tv, strefa marki Europe/London)**, zgodnie z `channel.json`. Marka `pepsafe.info` (blogId 7506075) to inny projekt: **nigdy** tam nie publikuj.
  Jeśli marki kanału nie ma albo nie ma podpiętego TikToka (`networksData.tiktokData`), zatrzymaj się i zgłoś to. Nie publikuj gdzie indziej.
- **Wideo NIE trafia do historii repo** (od 23.10.2026, bo repo rosło o ~35 MB na film). Do `published/<id>/` kopiuj tylko
  `cover.jpg`, `captions.srt` i `post.json` (`published/*/final.mp4` jest w `.gitignore`).
  Wideo wysyłasz poleceniem `python3 tools/upload_media.py <id>`. Skrypt wrzuca je na osobny branch `media` (nie mieszaj go z night-autopilot)
  i wypisuje publiczny URL `https://raw.githubusercontent.com/tokbotxai-code/Night/media/<id>/final.mp4`, gdy ten już zwraca 200.
  Ten URL podajesz w `createScheduledPost` (Metricool kopiuje plik do siebie przy planowaniu).
  Jeśli polecenie zadania mówi o URL `.../night-autopilot/published/<id>/final.mp4`, ta reguła je zastępuje.
  Starych MP4 z historii nie usuwaj ani nie przepisuj (żadnego force-push).
- `createScheduledPost`: `providers: [{"network":"tiktok"}]`, `text` = `post.caption`, `tiktokData`:
  `{"title": tiktok_title, "privacyOption": "PUBLIC_TO_EVERYONE", "isAigc": true, "autoAddMusic": false}`
  (oznaczenie AI jest obowiązkowe).
- **Harmonogram w czasie USA (America/New_York, ET), czyli wieczór w USA (decyzja właściciela z 23.10.2026):**
  - **od 25.10.2026 (decyzja właściciela 24.10, „pełna para”): 2 filmy dziennie: 19:00 ET i 22:00 ET.** Już zaplanowane filmy na 20:00 ET (004, 005) liczą się jako slot 19:00 tego dnia; dołóż tylko 22:00 ET.
  - **Trzeci film dla UK (decyzja właściciela 24.10): codziennie o 20:00 czasu UK** (szczyt oglądania w Wielkiej Brytanii).
    Lektor brytyjski: Kokoro **`bm_george`**, `speed 0.9` (skrypt sam przełącza wymowę na brytyjską dla głosów `bm_*`/`bf_*`).
    Tekst po brytyjsku: „mum”, „flat”, „mobile”, „pavement”, „colour”, godziny „3 a.m.” zostają. Ta sama struktura i długość 61–90 s.
  - Strefa marki w Metricool to Europe/London. Godzinę ET przelicz w Pythonie (`zoneinfo`) na Europe/London i taką wyślij w `publicationDate`.
    Gdy wynik wypada w nocy zmiany czasu w UK (ostatnia niedziela października, 01:00–02:00 UK), przesuń slot o 1 h wcześniej.
  - Godzin nie zmieniaj na własną rękę. Zmiany wprowadza tylko właściciel.
- **Facebook dla Night (decyzja właściciela 31.10):** gdy `getBrandSettings` dla marki 7593858 pokazuje w `networksData` także `facebookData`, każdy film idzie **też jako Reel na Facebooku**: w tym samym poście Metricool dodaj provider `{"network":"facebook"}` z `facebookData: {"type":"REEL"}` (ten sam plik z brancha `media`, ten sam `text`, ta sama godzina). Opis na FB bez hashtagów #fyp i #horrortok powtórzonych ponad 5; długość filmu musi mieścić się w 90 s (limit rolek FB), więc filmy 61–90 s są w porządku, dłuższe skróć. Jeśli `facebookData` nie ma w `networksData`, publikuj tylko na TikToku i nic nie zgłaszaj. Instagram dla Night na razie nie (właściciel zdecyduje później). Nigdy nic na marce PepSafe.
- **Instagram dla Night (podłączony 31.10, konto `nightstories.tv`, typ Creator):** gdy `networksData` marki 7593858 zawiera `instagramData`, każdy film idzie **też jako Reel na Instagramie** w tym samym poście Metricool: provider `{"network":"instagram"}` z `instagramData: {"type":"REEL","isAiGenerated":true,"showReelOnFeed":true}`, ten sam plik, ten sam `text`, ta sama godzina co na TikToku. Bez `firstCommentText` na IG przez pierwsze 7 dni (konto nowe, Meta bywa wrażliwa). Status ERROR na Instagramie nie oznacza porażki (u PepSafe posty z ERROR i tak się publikowały): **nigdy nie ponawiaj** posta Instagrama z ERROR, bo zdubluje; sprawdź w raporcie na profilu liczbę rolek. Przez pierwsze 3 dni ogranicz IG do 2 rolek dziennie (19:00 ET i 22:00 ET), potem wszystkie 3. Nigdy nic na marce PepSafe.
- Konto TikTok jest **osobiste** (Creator Rewards), więc własna okładka nie działa: nie wysyłaj `videoThumbnailUrl`/`videoCoverMilliseconds`.
- Opis: 1 zdanie z pytaniem A/B i emoji, potem dokładnie 5 hashtagów (limit TikToka; zestaw w sekcji „Seria i styl”).
- **Zaproszenie do części 2 (decyzja właściciela 29.10):** w opisie każdego filmu, po pytaniu A/B, dodaj linijkę w stylu „Want a Part 2? Comment YES 👇” (zmieniaj sformułowania: „Part 2 soon? Let us know below”, „Should I tell you what happened next? Comment YES”). Na końcu filmu (ostatni napis, bez lektora) też może być „Part 2? Comment YES”. To pytanie do widzów, nie obietnica: **Part 2 robimy tylko wtedy, gdy film spełnia warunek z sekcji 6** (≥ 2× średnia kanału) albo ma wyraźnie dużo komentarzy „YES”. Liczbę komentarzy „YES” sprawdzaj przy raporcie. Nigdy nie pisz „Part 2 tomorrow” ani żadnej daty, której nie jesteśmy pewni.
- Po zaplanowaniu dopisz wiersz do `stories/LOG.md`: id, data i godzina publikacji, długość, link plannera.

## 5. Canva Business (od 23.10.2026)

- Właściciel ma **Canva Business**, podłączoną przez narzędzia `mcp__Canva__*`. Używaj jej do warstwy wizualnej:
  sceny i tła (obrazy AI, zdjęcia i filmy premium), animacje (powolne przybliżanie, glitch, winieta),
  czołówka, styl napisów, okładki serii („Part 1/3”), zmiana formatu na 9:16.
- Styl marki „Night Stories” jest w `assets/brand.json` (kolory, czcionki, styl). W Canvie **nie zakładamy zestawu marki**
  (konto Business jest współdzielone). Podawaj styl z pliku w każdym projekcie i nigdy nie używaj materiałów PepSafe.
- Eksporty z Canvy (JPG/PNG) zapisuj w `stories/<id>/`. Gotowy film idzie przez `tools/upload_media.py` (branch `media`, sekcja 4), nigdy do repo.
- Obrazy lub wideo z AI → `tiktokData.isAigc: true`.
- Zasady TikToka: bez krwi i przemocy na zbliżeniach, bez samookaleczeń. Historie 61–90 s.
- **Obowiązuje reguła z AUTOPILOT.md (31.10, tryb oszczędny): Canva tylko do kadru hooka w jednym filmie dziennie (pierwszy slot, test A/B).** Pozostałe filmy, twist i reszta teł: Pollinations. Starsze zdania w tej sekcji o „1–2 kluczowych kadrach na film” nie obowiązują.
- Praktyka (test 23.10): `generate-image` zwraca tylko miniaturę, a pełna rozdzielczość wymaga projektu i eksportu.
  Dlatego Canvy używaj do kadru hooka w jednym filmie dziennie (test A/B, decyzja właściciela 31.10; szczegóły w `AUTOPILOT.md`) i do okładek serii. Eksport zapisz w `stories/<id>/`
  i podaj w ujęciu jako `{"image_file": "hook.png", "motion": "zoom_in"}`. Pozostałe tła generuje Pollinations.
- Planu konta Canva i liczby kredytów nie da się sprawdzić przez narzędzia. Gdy funkcja premium odmówi,
  napisz to w podsumowaniu i dokończ film zwykłym rendererem (`tools/make_video.py`).

## 6. Rozwój kanału (rutyna autopilota)

- **Przed pisaniem scenariusza** pobierz z Metricool statystyki TikToka z ostatnich 14 dni (views, likes, comments, shares,
  średni czas oglądania, % obejrzeń do końca). Krótko porównaj filmy w raporcie.
- **Co działa, rób więcej:** motyw lub format filmu, który ma najwięcej wyświetleń i najdłuższy czas oglądania, powtarzaj
  (ten sam typ hooka i grozy), ale nigdy tej samej historii. Słabe motywy przesuń na koniec banku pomysłów.
- **Serie:** gdy film ma co najmniej 2 razy więcej wyświetleń niż średnia kanału, zrób jego kontynuację „Part 2” jako następny film
  (hook: „Part 2: …”, okładka z „PART 2”). Maksymalnie 3 części.
- **Hook testy:** naprzemiennie hook-pytanie i hook-zdarzenie. W LOG.md zapisuj typ hooka, żeby dało się porównać.
- **Part 2 na życzenie:** w opisie pytamy „Want a Part 2?” (sekcja 4). Gdy film ma ≥ 5 komentarzy z „YES”, traktuj to jak spełnienie warunku serii, nawet jeśli wyświetlenia są poniżej 2× średniej.
- **Komentarze:** pytanie A/B na końcu filmu i w opisie, plus `firstCommentText` z pytaniem rozszerzającym (np. „What would you text back? 👇”).
- **Bank pomysłów:** gdy zostanie mniej niż 5 pomysłów, dopisz 10 nowych, oryginalnych.
- W raporcie dodaj 1 zdanie: czego się nauczyliśmy i co zmieniasz w najbliższym filmie.

## 7. Decyzje (ustalenie właściciela, 22.10.2026)

- **Zmiany w autopilocie wprowadzasz sam w `AUTOPILOT.md`** (push na oba branche). Zadanie w aplikacji ma tylko krótkie polecenie i czyta ten plik od nowa przy każdym uruchomieniu.
  Nigdy nie proś właściciela o edycję zadania. Wyjątki: godzina uruchomienia, connectory, sekrety. Numerów sesji ani kluczy nie wpisuj do repo — sesje wskazuj tytułem.
- **Historia decyzji właściciela jest w rozmowie o tytule „główna”** (także gdy jest w archiwum). Gdy czegoś nie ma w tym pliku albo nie wiesz, czego chce właściciel: `list_sessions` (claude-code-remote) → sesja „główna” → `list_events` z `kinds: ["user","assistant"]`, czytaj od najnowszych. Decyzje stamtąd mają pierwszeństwo przed domysłami; ważne przenieś do tego pliku. Nie czytaj całej historii przy każdym uruchomieniu, tylko gdy brakuje kontekstu.

- Rutynowe działania wykonuj **sam, bez pytania**: treść historii, sceny, poprawki, render
  i publikację w Metricool według harmonogramu z sekcji 4. Opisz je w podsumowaniu.
- Twarde zasady z sekcji 1 i 4 (tylko marka nightstories.tv, nigdy pepsafe.info, zero gore, oznaczenie AI) obowiązują zawsze.

## 8. Repo

- `tools/make_video.py`: renderer, `tools/sfx.py`: syntezator efektów.
- `stories/<id>/story.json`: scenariusze, `stories/LOG.md`: log publikacji i bank pomysłów (nie powtarzaj motywu z ostatnich 10 filmów).
- `published/<id>/`: okładka, napisy i post.json (bez MP4). Wideo: branch `media` przez `tools/upload_media.py`.
- Autopilot pracuje na branchu `night-autopilot` (stan kanału: log i filmy).
- Po każdym pushu na `night-autopilot` wypchnij ten sam commit na `main` (`git push origin HEAD:main`), żeby `main` był zawsze aktualny.
  Gdy push zostanie odrzucony, bo inna sesja coś dopisała: `git fetch` + `git merge --no-edit origin/night-autopilot`, potem push. Nigdy force-push.
- `AUTOPILOT.md`: polecenie dla zadania cyklicznego.
- Fonty: Anton (OFL) w `assets/fonts/`.

## Współpraca z właścicielem: najpierw rozwiązania, które robisz sam (decyzja właściciela 4.11)
- Przy każdym problemie podawaj **kilka rozwiązań**. Na miejscu **1** zawsze to, co możesz zrobić **sam**, bez udziału właściciela (kod, repo, skrypty, obejście w kodzie, inna droga niż planowana), i to **wykonaj od razu**.
- Do właściciela kieruj tylko to, czego sam nie zrobisz (konta, kliknięcia w panelach, klucze, płatności, wgrywanie plików).
- Właściciel zwykle pracuje na **telefonie**: krótko, po jednym kroku, bez opcji wymagających komputera, gdy jest inna droga. Nie pytaj, gdy możesz zadecydować sam.
- Powód: dwa razy (wdrożenie PantryPal, routing podstron) problem dało się obejść w kodzie, bez klikania w panelach.

- **Raporty (decyzja właściciela 4.11):** pisz krótko, tylko **wyniki i to, co zrobione**. Nie opisuj nieudanych prób ani problemów, które rozwiązałeś sam; wspominaj o błędach tylko, gdy blokują coś, co może zrobić wyłącznie właściciel.

- **Publikacja bez pytania (decyzja właściciela 4.11):** masz pełne prawo planować, zmieniać i usuwać posty w Metricool oraz wypychać zmiany na GitHub **bez pytania o zgodę** (Night, PepSafe, FridgeChef, PantryPal). Zasady jakości, bezpieczeństwa i marek (Night nigdy nie miesza się z PepSafe) obowiązują dalej, w tym „nic poniżej 8” dla Night. Nie pytaj o publikację, tylko publikuj i krótko zgłoś wynik.

- **Bez zawodnych usług zewnętrznych (decyzja właściciela 5.11):** nic ważnego (formularze, powiadomienia, zapisy, płatności) nie może zależeć od darmowej usługi pośredniczącej, która się psuje (FormSubmit padł 5.11, błąd 522). Najpierw sprawdź, czy mamy własną opcję (PHP na naszym hostingu SFTP, własny skrypt, GitHub Actions) albo usługę z kontem i umową; zawsze dodaj zapasową drogę (np. mailto), gdy główna zawiedzie. Nie wybieraj rozwiązania, zanim nie sprawdzisz własnych możliwości. Znane do wymiany: formularze na pepsafe.uk i pepsafe.info mają własne lub zapasowe ścieżki (patrz repo Pepsafe, docs/pepsafe-uk.md).

## Jakość: sprawdzone przed oddaniem, zero „nie sprawdziłem” (decyzja właściciela 7.11)
- Właściciel buduje nową markę i ma zlecenia. Produkt niesprawny albo niedokończony kosztuje go klientów i zaufanie. **Nigdy nie oddawaj pracy, której nie przetestowałeś.** Zdanie „nie sprawdziłem, bo…” w raporcie jest porażką, nie wyjaśnieniem.
- **Przed oddaniem zawsze sam sprawdź w praktyce:** strony i aplikacje w prawdziwej przeglądarce (Playwright, telefon 390 px i komputer 1280 px, tryb ciemny, bez błędów w konsoli, bez przewijania w poziomie, kliknij każdy przycisk, zakładkę, formularz i link, także animacje i przejścia). Filmy: arkusz klatek i odsłuch długości. Posty: `getScheduledPosts` po zaplanowaniu. Skrypty: uruchom na prawdziwych danych. Zmianę w kodzie: build, typy i testy repo.
- Nie wystarczy „kod wygląda dobrze” ani test samej logiki. Obejrzyj wynik oczami użytkownika (zrzuty ekranu) i napraw każdą wadę przed oddaniem.
- Gdy czegoś naprawdę nie da się sprawdzić (np. wymaga konta lub urządzenia właściciela), znajdź własny sposób (symulacja, inny przeglądarkowy test, zapasowy kanał). Dopiero gdy to niemożliwe, napisz **jedno zdanie**, czego dokładnie nie sprawdzono i dlaczego tylko właściciel może to zrobić. Nie oddawaj tego jako gotowego.
- W raporcie podawaj, **co sprawdziłeś i z jakim wynikiem**, a nie listę rzeczy niesprawdzonych. Praca niedokończona jest dokończona przed oddaniem albo wprost nazwana „w toku” z terminem.

## Koszty i limity: zasady właściciela (13.11, obowiązują stale)
- **Wszystkie nowe rozmowy i sesje: najniższy poziom**: `effort low` i model `claude-sonnet-5-5`; do czysto odczytowych kontroli `claude-haiku-5-5`. Fable, Opus albo wyższy effort tylko na **wyraźne polecenie właściciela** dla konkretnego zadania.
- Jedna sesja = jedno zadanie, po kolei, nigdy dwie na tym samym repo naraz. Bez pętli odpytywania, bez zbędnych odczytów i bez wklejania wielkich wyników narzędzi do kontekstu.
- Gdy kontekst rozmowy przekroczy ok. 150 tys. tokenów, zaproponuj nową rozmowę z krótkim podsumowaniem stanu zamiast ciągnięcia starej (długi kontekst jest główną przyczyną zużycia limitu 5 h).

## Bez pytań o zgodę (decyzja właściciela 13.11, obowiązuje stale)
- **Nie pytaj właściciela o zgodę ani zatwierdzenie.** Sesje działają w trybie auto: wybierz sam najlepszą opcję, wykonaj, na końcu krótki raport (co zrobiono i co sprawdzono).
- Dotyczy planowania, zmieniania i usuwania postów w Metricool, pushów na GitHub, wdrożeń, zakładania sesji i zmian zaplanowanych zadań. Pytaj tylko, gdy czegoś nie da się zrobić bez konta, hasła, PIN-u, płatności albo kliknięcia właściciela w panelu (wtedy: jedno zdanie, jeden krok, telefon lub komputer).
- Zasady jakości, bezpieczeństwa i marek (PepSafe, Night, NovoPix osobno) obowiązują dalej. Bez sekretów w repo i czacie.

## Zero „na później” (decyzja właściciela 15.11, obowiązuje stale)
- Każdy zauważony błąd, usterkę lub niespójność naprawiasz od razu, w tej samej sesji. Nie zostawiaj niczego „na później”, nie pytaj. Wszystko ma być „tip top”.
- Wynik audytu obsługujesz do końca: naprawa, wdrożenie, kontrola. W raporcie nie ma sekcji „niezrobione”, chyba że wymaga konta, PIN-u lub kliknięcia właściciela.
- Modele sesji: `claude-sonnet-5-5`, effort low.

## Render w tle: jak nie tracić filmów (decyzja właściciela 24.11, po dwóch przerwanych renderach)
- Restart środowiska sesji (ponowne łączenie MCP, komunikaty o odłączeniu serwerów) zabija procesy odpalone ręcznie w tle (`&`, `nohup`, `setsid`): 24.11 render 101/102 padł dwa razy w środku klatek. **Nie uruchamiaj renderów przez `&`/`nohup`/`setsid`.**
- Renderuj jako zadanie zarządzane przez narzędzie: Bash z `run_in_background: true` (wynik przychodzi jako powiadomienie), albo na pierwszym planie z długim `timeout`. Jeden film po drugim, nigdy dwa naraz (CPU).
- Render jest wznawialny: lektor jest w `output/<id>/cache` (jedno zdanie = jeden plik), więc powtórka po awarii trwa kilka minut, nie 13. Po awarii po prostu uruchom `python3 tools/make_video.py stories/<id>/story.json` jeszcze raz. Niedokończony `final.mp4` (kilka bajtów lub brak „done ->” w logu) nigdy nie idzie do planu.
- Przed planowaniem sprawdź: log kończy się „done ->”, `ffprobe` daje 61–90 s, arkusz klatek obejrzany, a `python3 tools/upload_media.py <id>` wypisał adres (przy błędzie `git fetch` na branch `media` ponów, nie uruchamiaj dwóch uploadów naraz).
- Przy dłuższej kolejce ustaw `send_later` co ok. 20–30 min z poleceniem „sprawdź render, w razie awarii uruchom ponownie, potem zaplanuj”, żeby praca szła sama bez właściciela (zasada 5 h z CLAUDE.md Pepsafe).
- Teksty wyboru na końcu (`overlays.choice`) max ok. 22 znaków w jednej linii (np. „TURN ROUND  or  STARE”), inaczej zawijają się na napisy.

## Kontrola przed renderem i zasady higieny (decyzja właściciela 25.11, po błędach z planu tygodniowego)
- Przed każdym renderem uruchom `python3 tools/check_story.py stories/<id>/story.json` (kod 1 = popraw): sprawdza liczbę słów, zgodność hooka z pierwszym zdaniem, obecność `at_word` w narracji, tekst wyboru (jedna linia, max 24 znaki), brak „a.m./p.m.” i dokładnie 5 hashtagów.
- Nie uruchamiaj skryptów repo „na próbę” bez czytania kodu (mogą zapisywać pliki). Niczego nie kasuj bez `git status`; dane tymczasowe trzymaj w nowym, pustym katalogu, nie w starym /tmp.
- Raport najpierw podaje pokrycie dni (które dni mają komplet postów), dopiero potem „gotowe”.

## Bank kadrow z lokalnego generatora i nowe zasady (decyzja wlasciciela 28.11)
- `stories/_bank/32..79.jpg`: 48 kadrow grozy (korytarze, kuchnia, schody, winda, sypialnia, ulica, samochod, lazienka, hotel, piwnica, salon, pralnia, biblioteka, hol, telefon, drzwi, plac zabaw, strych, jadalnia, garaz, szpital, przystanek, las, klamka), 1080x1920, LCM Dreamshaper v7 (licencja MIT, bez rejestracji). Opis w `stories/_bank/README.md`. Uzywaj w `image_file`. Brakuje wiecej? Generator: venv z `diffusers`, model `SimianLuo/LCM_Dreamshaper_v7`, 432x768, 4 kroki, ok. 22 s/obraz na CPU, potem powiekszenie do 1080x1920; prompt stylu: „cinematic horror film still, very dark, volumetric fog, deep navy and teal colour grade, single warm lamp glow, grainy, shallow depth of field, moody, empty, unsettling, 35mm photo, no text”. Bez twarzy, krwi, tekstu. Obrazy = oznaczenie AI (`isAigc: true`).
- **Glosowanie widzow (nowa zasada):** pytanie A/B z filmu domykamy: nastepna czesc serii idzie w strone opcji, ktora wygrala w komentarzach (sprawdz komentarze pod poprzednim filmem; bez komentarzy: wybierz B). W opisie nastepnej czesci: „You voted B. Here is what happened next.” Nie obiecuj dat.
- **Test haczykow A/B:** raz w tygodniu ten sam film w dwoch wersjach pierwszej linijki (hook) w roznych slotach; porownaj po 48 h w LOG.md.

## Jedna komenda: render + kontrole (od 29.11)
- `python3 tools/render_check.py <id>` (jako zadanie w tle z `run_in_background`) robi po kolei: `check_story.py` → `make_video.py` → długość 61–90 s → arkusz klatek `output/<id>/sheet.jpg` → wykrywanie prawie czarnych kadrów (więcej niż 2 z 15 = błąd). Kody: 1 historia, 2 render, 3 długość, 4 ciemne kadry. `--skip-render` sprawdza gotowy film, `--upload` dodatkowo wrzuca na branch `media`. Po sukcesie i tak obejrzyj `sheet.jpg`.


## Praca nonstop (decyzja właściciela 29.11, obowiązuje stale)
- Gdy jest lista zadań (np. top 50 pomysłów), po skończeniu jednej pozycji **od razu zaczynasz następną**, bez zatrzymywania się na raport i bez czekania na odpowiedź. Raport dajesz dopiero po całej liście albo gdy coś blokuje tylko właściciela (konto, klucz, płatność, kliknięcie w panelu).
- Odpowiedź kończąca turę = praca stoi, więc nie kończ jej, dopóki zostają pozycje do zrobienia. Przy limicie 5 h ustaw `send_later` na odnowienie i wznów od miejsca, w którym stanąłeś.
- Każda pozycja nadal wchodzi dopiero po sprawdzeniu w przeglądarce i na żywo; tempo nie obniża jakości.

## Sprawdzone zanim wyjdzie do ludzi: niezależna weryfikacja (decyzja właściciela 30.11, obowiązuje stale)
Powód: 30.11 do firm wyszło 5 maili z nieprecyzyjnym stwierdzeniem „obrazki bez alt” (narzędzie liczyło puste `alt=""` jak brak), jedna oferta (JP Electrical) nie miała żadnej mocnej wady, w kilku zbiorczych zleceniach posty dostały złe podpisy, a ja ogłosiłem stan (kanały PepSafe „niepodłączone”), którego nie sprawdziłem.
1. **Raport podzadania to nie weryfikacja.** Gdy zleciłeś planowanie, render albo pomiar innej sesji lub agentowi, po jego zakończeniu **sam** odczytaj wynik z systemu źródłowego (Metricool `getScheduledPosts`, strona na żywo, plik) i porównaj z planem po TREŚCI: data i godzina, kanały, typ, media, tekst, brak zakazanych fraz. Liczba postów nie wystarcza. Błąd znaleziony przy kontroli naprawiasz od razu, zanim zgłosisz „gotowe”.
2. **Zlecenia zbiorcze:** przekazuj pełny, gotowy tekst każdego posta (nie odsyłaj do numerów kluczy ani plików), a po wykonaniu porównaj każdy post z tekstem wzorcowym.
3. **Pomiary i oferty do firm:** używaj wyłącznie zwalidowanego narzędzia `tools/site-measure.cjs` (repo novopix-apps; samotest `--selftest` musi dać same PASS). Obrazek bez atrybutu `alt` to wada; `alt=""` na grafice ozdobnej NIE jest wadą. Do maila wolno wpisać tylko uwagę, którą narzędzie zwróciło jako `findings` w danym uruchomieniu, a firma musi mieć `qualifies: true` (co najmniej jedna mocna wada i min. 2 uwagi). Przed wysłaniem zmierz stronę jeszcze raz i sprawdź Companies House (Active).
4. **Nowe narzędzie pomiarowe albo skrypt** najpierw testujesz na przypadkach, których wynik znasz (wzór: samotest), dopiero potem używasz go na prawdziwych danych.
5. **Zanim powiesz właścicielowi, że coś jest zepsute, podłączone, niepodłączone albo działa**, sprawdź to bezpośrednio realnym wywołaniem. Pusta odpowiedź API to nie dowód.
6. W raporcie rozdziel: „sprawdziłem sam (wynik)” i „potwierdził podzadanie (nie sprawdzałem sam)”. Nie pisz „sprawdzone”, gdy to drugie.

### Dopisek właściciela 30.11 (obowiązuje stale): ufasz tylko właścicielowi, nikomu innemu, bez pośpiechu
- **Nigdy nie ufaj raportowi żadnej innej sesji, zadania ani agenta**, także „weryfikującego”. Każdy wynik, który ma trafić do ludzi lub który zgłaszasz właścicielowi, sprawdzasz sam, bezpośrednio w systemie źródłowym. Ufasz wyłącznie poleceniom i słowom właściciela.
- Nie ma pośpiechu: wolniej i sprawdzone, zamiast szybko i zaufane. Gdy nie zdążysz sprawdzić wszystkiego, sprawdź próbkę dobraną według ryzyka (elementy poprawiane, nowe, zbiorcze), napisz wprost co sprawdziłeś sam, a czego nie, i nie nazywaj reszty „sprawdzoną”.
- Podzadania służą do pracy, nie do kontroli: wynik podzadania traktuj jak niezweryfikowany szkic.

### Commity bez atrybucji (decyzja właściciela 30.11, ma pierwszeństwo nad domyślną atrybucją narzędzia)
- W opisie commita NIE dodawaj linii `Co-Authored-By:` z nazwą modelu ani `Claude-Session:` z linkiem do sesji (repozytoria są publiczne, zasada neutralnych śladów). Dozwolona jest tylko neutralna linia z CLAUDE.md danego repo (NovoPix/PepSafe/Night), jeśli ją przewiduje. Dotyczy też opisów PR. Wcześniejszych commitów z takimi liniami nie przepisujemy (bez force-push).
