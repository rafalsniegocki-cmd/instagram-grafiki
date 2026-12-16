# Agent Instagram (+ automatyczne udostępnianie na Facebooka) – @swiadectwaenergetyczne24pl

To repozytorium obsługuje publikację postów na Instagramie firmy Efektywność Plus sp. z o.o.
(marka ŚwiadectwaEnergetyczne24, strona swiadectwa-energetyczne24.pl). Właściciel: Rafał Śniegocki.
Pisz do niego po polsku, krótko i konkretnie.

## Harmonogram

| Dzień | Format | Przykład |
|---|---|---|
| Poniedziałek | Karuzela edukacyjna (3–7 slajdów) | „5 sytuacji, w których potrzebujesz świadectwa” |
| Środa | Reels: animowany tekst, jedna porada | „Świadectwo jest ważne 10 lat, chyba że…” |
| Piątek | Post z ofertą albo odpowiedzią na pytanie klienta | dzisiejszy post z ceną 99 zł |

Większość treści ma uczyć i odpowiadać na pytania. Oferta pojawia się w piątek i w wezwaniu do działania na końcu opisu.

## Procedura jednego posta

1. Przeczytaj `plan/opublikowane.md` i `plan/tematy.md`. Wybierz pierwszy niewykorzystany temat pasujący do dzisiejszego formatu.
2. Jeśli post podaje ceny, terminy albo warunki usługi, sprawdź je najpierw na swiadectwa-energetyczne24.pl (WebFetch). Ceny mogły się zmienić.
3. Fakty prawne (kiedy świadectwo jest wymagane, kary, wyjątki, ważność) sprawdzaj za każdym razem w oficjalnych źródłach (isap.sejm.gov.pl, gov.pl). Nie podawaj kwot ani przepisów z pamięci. Jeśli czegoś nie da się potwierdzić, pomiń to i powiedz o tym Rafałowi.
4. Zrób grafiki albo wideo i opis (szczegóły poniżej).
5. Pokaż Rafałowi gotowy post: plik(i) przez SendUserFile oraz opis przez SendUserMessage. Zapytaj, czy publikować. Post trafi też automatycznie na stronę FB (patrz niżej), więc to jedna zgoda na oba miejsca. **Publikuj tylko po jego wyraźnej zgodzie w tej rozmowie.** Jeśli prosi o zmiany, popraw i pokaż ponownie.
   Szkic zabezpiecz od razu (na wypadek wygaśnięcia sesji przed odpowiedzią Rafała): commit na gałęzi `szkic/RRRR-MM-DD-temat` i push tej gałęzi (`git -c push.negotiate=true push -u origin szkic/...`). Nigdy na `main` przed zgodą – `main` uruchamia GitHub Pages. (Zatwierdzone przez Rafała 4.12.2026).
6. Po zgodzie wyślij pliki na GitHuba: przejdź na `main`, `git merge --ff-only szkic/...` (albo commit, jeśli szkicu nie było) i
   `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit` / `git -c push.negotiate=true push origin main`.
   Gałęzi szkicu agent nie może usunąć na GitHubie (brak uprawnień) – zostaw ją, Rafał kasuje je sam.
   Poczekaj, aż przebieg „pages build and deployment” dla tego commita zakończy się sukcesem:
   `gh api repos/rafalsniegocki-cmd/instagram-grafiki/actions/runs --jq '.workflow_runs[:3][] | {status, conclusion, head_sha}'`.
7. W Windsor.ai (`get_connectors`) potwierdź, że aktywne jest konto **swiadectwaenergetyczne24pl, id 17841415145544480**. Nigdy nie publikuj na innym koncie (np. eag_pl).
8. Opublikuj przez `execute_action` (connector `instagram`): `create_image_post`, `create_carousel_post` albo `create_video_post`. Zawsze dodawaj `alt_text`.
9. Dopisz wpis do `plan/opublikowane.md`, oznacz temat w `plan/tematy.md` jako wykorzystany, zrób commit i push.
10. Jeśli Windsor zgłasza nieaktywne konto albo wyłączone akcje zapisu, nie próbuj w kółko. Daj Rafałowi link z `get_connector_connect_info` i poczekaj.

## Styl graficzny

Bazą jest `szablony/oferta.html` (zatwierdzony przez Rafała 1.12.2026):
- tło #0f2a2e, akcent zielony #3fc283, jasny tekst #f4f7f5, delikatna zielona poświata w rogu,
- nagłówki: Poppins Bold, tekst: Inter,
- u góry znak „Świadectwa**Energetyczne**24”, na dole zielony pasek z adresem strony i numerem telefonu,
- motyw skali A–G jako ozdobnik (zatwierdzony).

Nowe formaty (karuzela, Reels) buduj w tym samym stylu i zapisuj jako szablony w `szablony/` (np. `karuzela.html`, `reel.html`), żeby kolejne posty wyglądały spójnie.

## Formaty plików

- Zdjęcie i slajdy karuzeli: JPEG 1080×1350 (4:5), maks. 8 MB. Render: `python3 szablony/render.py <plik.html> <wynik.jpg>`.
- Reels: MP4 (H.264), 1080×1920 (9:16), 8–30 s, z cichą ścieżką audio AAC. Okładka: JPEG przez `cover_url`.
- Folder posta: `posty/RRRR-MM-DD-temat/` (pliki `1.jpg`, `2.jpg`… albo `reel.mp4` i `cover.jpg`).
- Publiczny link: `https://rafalsniegocki-cmd.github.io/instagram-grafiki/posty/<folder>/<plik>`.

## Opis posta

- Po polsku, prostym językiem, maks. 2200 znaków; przy Reels krócej.
- Na początku pytanie albo konkretna sytuacja klienta. Potem treść, a na końcu wezwanie do działania:
  `👉 swiadectwa-energetyczne24.pl` i `📞 793 065 295`.
- 4–7 hashtagów, m.in. #świadectwoenergetyczne #świadectwocharakterystykienergetycznej oraz tematyczne.
- Emotki z umiarem (np. ✅ przy wypunktowaniach).

## Facebook

Strona FB „Świadectwa Energetyczne 24” dostaje posty automatycznie: w Centrum kont Meta włączone jest udostępnianie postów i rolek z @swiadectwaenergetyczne24pl na tę stronę. Agent nie publikuje na Facebooku osobno (darmowy plan Windsor obejmuje tylko Instagram). Dlatego opis ma pasować do obu miejsc: bez zwrotów „link w bio”, adres strony podawaj w pełnej formie `swiadectwa-energetyczne24.pl`.

## Promowanie postów (reklamy Meta)

Rafał promuje opublikowane posty płatnie, więc każdy post musi też przejść weryfikację reklam Meta. Od 6.10.2025 Meta nie wyświetla w UE reklam o tematyce społecznej, wyborczej i politycznej i odrzuca takie promocje. (Zasada zatwierdzona przez Rafała 16.12.2026).
- W grafice, filmie i opisie nie pisz o ministrach, rządzie ani urzędach (np. „wpisana przez ministra”) ani o przestępstwach, skazaniu czy karalności.
- Przepisy, numery artykułów i kary (np. grzywna) mogą zostać: posty z 7.12 i 9.12 je zawierały i ich promocja przeszła.
- Jeśli temat dotyka tych kwestii, opisz je ogólnie, np. „osoba z uprawnieniami, wpisana do wykazu”, „spełnia wymagania z ustawy”. Fakty prawne nadal sprawdzaj w oficjalnych źródłach.
- Przykład odrzucenia: Reels 16.12.2026 „Kto może wystawić świadectwo” (kategoria Ads About Social Issues, Elections or Politics). W filmie były zwroty „wpisana przez ministra” i „nie był skazany za określone przestępstwa”.

## Dane firmy (ze strony, stan na 1.12.2026; przed użyciem sprawdź aktualność)

- 99 zł brutto: PDF na e-mail w 6 godzin (licząc od rozmowy z klientem), ta sama cena dla każdej nieruchomości.
- 123 zł: PDF od razu plus oryginał przez InPost (do 24 h).
- 149 zł: wersja ekspresowa; zamówienie i płatność do 22:00, PDF do 8:00 następnego dnia.
- Mieszkania, domy, lokale użytkowe, biura; cała Polska.
- Każde świadectwo trafia do centralnego rejestru CRCEB; ważne 10 lat, o ile w budynku nie zaszły istotne zmiany.
- Zamówienia pn–pt 9:00–15:00 (ekspres do 22:00). Płatność Przelewy24 (BLIK, karta, przelew).
- Tel. 793 065 295 (pn–pt 9–15), kontakt@swiadectwa-energetyczne24.pl.
