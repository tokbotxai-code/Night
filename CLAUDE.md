# Night: zasady kanału (krótka wersja od 1.12.2026)

Kanał TikTok (+ IG Reels) z **oryginalnymi** horror stories po angielsku, rynek USA/UK. Format faceless 9:16, **25–40 s** (od 8.12.2026), lektor Kokoro, tła AI, napisy. Ustawienia techniczne w `channel.json`.

## Marka i kanały
- **Tylko marka nightstories.tv, Metricool blogId 7593858** (strefa Europe/London). Nigdy pepsafe.info (7506075). Gdy marki lub TikToka brak: zatrzymaj się i zgłoś. TikTok (@nightstories.tv) + Instagram REEL w jednym poście Metricool (IG +1 min, `isAiGenerated: true`, `showReelOnFeed: true`, **bez firstCommentText na IG**). Facebook tylko gdy jest w `networksData`. **YouTube (od 2.12; tytuł od 8.12: strach w pierwszych słowach, bez lokalnych słów, `post.youtube_title` + 2–3 hashtagi z #shorts #horrorstories #scarystories):** kanał @thenightstoriestv; Shorts dodajemy w Metricool dopiero po sprawdzeniu `getBrandSettings`, że YouTube jest podłączony (ten sam film 9:16, `youtubeData` wg dokumentacji narzędzia).
- TikTok: `tiktokData` `{title, privacyOption: PUBLIC_TO_EVERYONE, isAigc: true, autoAddMusic: false}`, bez okładki. Pierwszy komentarz tylko na TikToku.
- Sloty: 3 filmy dziennie (19:00 ET, 22:00 ET przeliczone na Europe/London, 20:00 UK). Godzin nie zmieniaj bez właściciela. Nigdy nie planuj ponownie filmu już opublikowanego (sprawdź `getScheduledPosts` 14 dni wstecz).
- Wideo NIE trafia do historii repo: `python3 tools/upload_media.py <id>` (branch `media`), URL `https://raw.githubusercontent.com/tokbotxai-code/Night/media/<id>/final.mp4` w `createScheduledPost`.

## Treść (twarde zasady)
- Tylko oryginalne historie; „true story”/storytime wolno, ale fikcja: bez prawdziwych osób, zbrodni, miejsc i marek, bez zmyślonych „dowodów”. Bez gore, krwi, samookaleczeń, przemocy wobec dzieci i zwierząt, treści seksualnych. Strach sugestią. Oznaczenie AI zawsze.
- Narracja 1. osoba, czas przeszły, krótkie zdania, 60–100 słów. Godziny słownie („3:23 in the morning”), **bez a.m./p.m.** Hook 3–5 słów z godziną = pierwsze zdanie lektora = `hook_text` (widać go jako jedyną warstwę napisów: jedno animowane słowo na środku kadru); koniec zapętlony (ostatni kadr = pierwszy) i pytanie „What would you do?"; zmiana obrazu co 2–4 s; `whisper`/`silence_before` w scenie zwrotu, cicha muzyka tła; nie powtarzaj cudzych hooków (np. 3:07 / „wszystkie telefony”).
- Opis: pierwsza linijka urwana w pół zdania z 1–2 emotkami, pytanie A/B, „Want a Part 2? Comment YES 👇” (nigdy dat), dokładnie 5 hashtagów (`#horrortok #storytime #horrorstoriestok #scarystories #fyp`).
- Seria: jedna naraz, 4–6 odcinków, „Post N |”. Wariant „instrukcja pracy” raz na 3–4 filmy. Głosowanie A/B domykamy w następnej części.

- **Grafika marki (od 2.12):** logo Night to czerwono-czarny obraz z popękanym telewizorem CRT i napisem „nightstories.tv” (awatar TikToka/IG @nightstories.tv; kolory czerń i czerwień, nie żółty księżyc). Przed zrobieniem jakiejkolwiek grafiki najpierw pobierz i obejrzyj żywy profil (`curl` strony TikToka, pole `avatarLarger`), potem rób spójnie z nim. „nightstories.tv” to nazwa marki, nie potwierdzona strona www.

- **YouTube Night:** kanał @thenightstoriestv, https://www.youtube.com/channel/UCw1QAkosmNQboWx3ASYCwbQ (sprawdzony 2.12; w planie na razie tylko TikTok + IG).

## Produkcja
- `python3 tools/check_story.py stories/<id>/story.json` (kod 1 = popraw), potem `python3 tools/render_check.py <id>` jako zadanie w tle (Bash `run_in_background`, **nie** `&`/`nohup`), jeden film naraz. Render jest wznawialny; niedokończony `final.mp4` nie idzie do planu. Długość 25–40 s, obejrzyj arkusz klatek (`output/<id>/sheet.jpg`): bez czarnych kadrów, bez niepasujących miejsc (np. pralnia przy opisie wagonów), napisy poza dolnymi 20% i prawym pasem 120 px. Kod 3/4 = film nie idzie do planu.
- Przed końcem pracy: `getScheduledPosts` 3 dni wstecz (ERROR, brakująca sieć) i kanał YouTube na żywo: `node tools/yt-audit.js UCw1QAkosmNQboWx3ASYCwbQ` (kod 1 = duplikat). PUBLISHED w Metricool nie dowodzi jakości filmu na platformie.
- Ocena strachu 1–10; minimum 8 (cel 9). Poniżej 8: popraw (max 3 razy), a jak nadal poniżej, nie publikuj. Już zaplanowanych filmów nie renderuj ponownie ani nie edytuj bez potrzeby naprawy.
- Bank kadrów `stories/_bank/`; po zaplanowaniu wiersz w `stories/LOG.md`. Autopilot pracuje na `night-autopilot`, po pushu `git push origin HEAD:main`.

## Praca i raportowanie (zasady właściciela, obowiązują stale)
- Właściciel (Polak, telefon): raporty po polsku, krótko, tylko wyniki. Nie pytaj o zgodę; planujesz, pushujesz i wdrażasz sam, potem krótki raport. Pytaj tylko gdy potrzebne konto, hasło, płatność lub kliknięcie właściciela (jedno zdanie, jeden krok).
- Nowe sesje: Sonnet 5.5, effort low. Jedno zadanie naraz, nigdy dwie sesje na tym samym repo. Bez pętli odpytywania. Przy limicie 5 h ustaw `send_later` i zapisz stan w repo; wszystko ma mieścić się w limicie 5 h.
- **Inicjatywa (decyzja właściciela 10.12, ma pierwszeństwo):** po skończeniu zadania NIE pytaj „co dalej?” ani „zacząć?”. Sam wybierz najbardziej przydatne następne działanie (najpierw to, co daje klientów lub naprawia błąd) i od razu je rób, w granicach limitu. Właścicielowi tylko krótki raport, co zrobione. Pytaj wyłącznie o konto, hasło, płatność lub kliknięcie właściciela.
- **Weryfikacja:** nie ufaj raportom innych sesji. Wynik, który ma trafić do ludzi lub do właściciela, sprawdzasz sam w systemie źródłowym (Metricool `getScheduledPosts`, strona na żywo, plik, przeglądarka 390 i 1280 px). Zanim napiszesz, że coś jest zepsute, podłączone lub działa, sprawdź to realnym wywołaniem; pusta odpowiedź API to nie dowód.
- **W raporcie tylko to, co zrobione i sprawdzone (decyzja właściciela 1.12, ma pierwszeństwo).** Nigdy nie pisz „nie sprawdziłem”, „nie zrobiłem”, „chcesz, sprawdzę” ani list braków: jeśli możesz coś sprawdzić albo zrobić, zrób to przed odpowiedzią i podaj wynik. Przy próbce napisz tylko, co dokładnie sprawdziłeś (np. „dni 9–11.12 w całości”), bez wymieniania reszty. Jedyny wyjątek: coś, co może zrobić wyłącznie właściciel (konto, jego telefon): jedno zdanie, czemu. Nowe narzędzie pomiarowe najpierw testuj na przypadkach o znanym wyniku.
- Zero „na później”: zauważony błąd naprawiasz od razu. Wada przed publikacją = naprawa przed publikacją.
- Repo publiczne: bez sekretów, bez force-push, w commitach NIE dodawaj `Co-Authored-By` z modelem ani `Claude-Session` ani wzmianek o narzędziach.
- Marki osobno: PepSafe, Night, NovoPix/FridgeBite nigdy się nie mieszają.
- **Sesje potomne tylko do długiej produkcji (decyzja właściciela 1.12):** odczyty, kontrole, poprawki postów i małe zmiany w kodzie robisz sam w tej sesji (zlecanie ich innej sesji kosztuje więcej limitu, bo i tak trzeba po niej czytać i poprawiać). Nowa sesja tylko do pracy, która trwa godzinami i wymaga mało czytania po niej: render filmów, 100+ przepisów, duże partie plików.
- **Test sesji potomnej (decyzja właściciela 9.12):** zlecenie budowy czegoś dla ludzi (aplikacja, strona, grafika, posty) zawiera obowiązkowy test pełnej ścieżki jak nowy użytkownik (kilka kroków po kolei: dodaj, kliknij, odłóż, zmień zakładkę, wróć), w 390 i 1280 px, jasny i ciemny, plus obejrzenie zrzutów oczami użytkownika (co rozprasza, zasłania, irytuje). Sam test techniczny (konsola, układ) nie wystarcza. Przed wdrożeniem wynik sesji potomnej sprawdzasz sam tą samą ścieżką.
