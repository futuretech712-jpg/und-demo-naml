# NAML 2027 demo site – upute za Claude

Korisnik (Rafael, Underline Science) piše na hrvatskom i šalje izmjene koje traži klijent (NAML / AFCEA San Diego / NIWC Pacific). Odgovaraj na hrvatskom (latinica), kratko. Svaku izmjenu napravi, pokreni build, provjeri i pushaj na `main`.

## Što je ovo
Višestranični demo web za NAML 2027 (Naval Applications of Machine Learning, 11th Annual Workshop, April 12–15, 2027, San Diego). Kasnije se svaka stranica prebacuje u WordPress/Elementor (naml2027.org) kao jedan HTML widget. Stari web: naml2026.org.

## Konačni rezultat: Elementor HTML za svaku stranicu
Ono što ide u WordPress su datoteke u `wordpress/` (index, registration, agenda, venues, attendance-info, organizers, sponsors). Svaka je samostalna: fontovi, cijeli CSS, sadržaj i JS, bez headera i footera, jer njih daje WordPress tema. Kad korisnik traži "Elementor verziju" neke stranice, pošalji mu tu datoteku. Prije objave slike trebaju doći iz WordPress Media Libraryja (`SITE_URL` u `build.py` i URL-ovi s naml2026.org).

## WordPress
- Upute za postavljanje su u `WORDPRESS-SETUP.md`: nova stranica, prijenos domene, slugovi, header i footer, site icon.
- Svaki WP blok sadrži naš header, sadržaj i footer, i sam se širi na 100vw (WP_FIX u build.py), pa radi u bilo kojoj temi. Na WordPressu se koristi template "Blank" (Twenty Twenty-Four). Mobilni izbornik je `<details>`, bez JS-a.
- Loading ekran (logo u radaru, `src/parts/boot.html`, oštar SVG brojčanik kao glavni radar) je samo na naslovnici, čisti CSS, oko 1 s.
- Favicon i ikona stranice: stisnuti NAML logo u boji (`favicon.ico`, `favicon.png`, `apple-touch-icon.png`, za WordPress `site-icon-512.png`). Ne radar.
- Blokovi rade na svakom plaćenom planu (i Premium) kad su na stranici uključene hosting značajke (WordPress.com docs, studeni 2026). Nije potrebna posebna Premium verzija.

## WordPress konektor (od 7. 12. 2026, proba na Organizers)
- Claude ima WordPress.com konektor za naml2027.org i sam objavljuje izmjene. GitHub demo se i dalje ažurira paralelno (izvor istine je repo).
- Nova struktura (`python3 build.py` generira `wordpress/blocks/`):
  - CSS je jednom u Additional CSS (global styles, id 4); manje izmjene CSS-a idu `wpcom-global-styles-update` s `css_edits` (search/replace), ne cijeli CSS.
  - Header (izbornik, obavijest, boot loader) je synced pattern id 278 (`WP_HEADER_REF`), footer + JS je pattern id 279 (`WP_FOOTER_REF`). Izmjena izbornika ili footera = `wpcom-synced-patterns-update` jednom.
  - Stranica = `<!-- wp:block {"ref":278} /-->`, pa po jedan Custom HTML blok za svaku sekciju (`wordpress/blocks/pages/<stranica>.html`), pa `{"ref":279}`. Sitne izmjene: `wpcom-page-sections-list` + `wpcom-page-sections-replace` samo za taj blok.
  - Aktivna stavka izbornika se postavlja JS-om prema URL-u (header je zajednički).
- ID-ovi stranica: Home 10, Registration 46, Agenda 50, Venue 56, Organizers 59, Sponsors 62, Previous Workshops 67 (draft od 8. 12., ne brisati, trebat će), Attendance Info 151.
- Sve stranice (Home, Registration, Agenda, Venue, Attendance Info, Organizers, Sponsors) su na novoj strukturi (7. 12. 2026). `wordpress/<stranica>.html` (stari jedan blok) ostaje samo kao rezerva.
- Slike su u Media Libraryju (`WP_MEDIA` u build.py), .ics je inline data: link.
- SEO naslovi i opisi su u Yoastu (`_yoast_wpseo_title`, `_yoast_wpseo_metadesc` preko meta u pages-update; Jetpack SEO polja se ne spremaju).
- Upute za kolegu (njegov vlastiti Claude): dokument https://claude.ai/artifact/3G12ZSxAbBMmHhPDn8YorR (doc 124a7350-0270-46e5-9c77-190db1010512). Kad se promijeni struktura, ID, kontakt ili pravilo, ažuriraj ga i dodaj redak u Dnevnik izmjena.
- Site je lansiran 8. 12. 2026 (javan). Google Search Console: property https://naml2027.org/ potvrđen na rafael.grabovica@gmail.com, rgrabovica@underline.io je Owner (delegiran, korisnik rekao da tako ostane), HTML tagom (verification code u WP site settings) + TXT zapis u DNS-u; sitemap_index.xml predan 9. 12.
- Email prosljeđivanja: info@naml2027.org -> naml2027@underline.io (17. 12.), volunteers@naml2027.org -> racurato@deloitte.com, sponsorship@naml2027.org -> michael.lindsey@hpe.com (čekaju potvrdu; tek tada zamijeniti adrese na stranici).
- 17. 12.: Mailchimp domain authentication (Entri): DNS CNAME k2._domainkey -> dkim2.mcsv.net, k3._domainkey -> dkim3.mcsv.net. DMARC (p=none) i SPF (wpcloud) već postoje.
- 10. 12.: "Hello World!" post u smeću, kategorija Uncategorised + author i date arhive noindex (Yoast remote abilities), footer teme TT4 ispražnjen (template part twentytwentyfour//footer), site icon = media 357 (NAML logo).
- 15. 12.: Early Bird banner ispod headera na svim stranicama (`EARLY_BIRD` u build.py, u header patternu 278, JS u 279, CSS u Additional CSS). Odbrojava do 19. 2. 2027 AoE ("or after the first 200 registrants") i sam se sakrije. Siječanjska verzija s "Refer a friend" ($50) je samo prijedlog u `preview/early-bird/?jan` (tools/preview_eb.py, kod izmišljen), nije live.
- WordPress pretvara && u JS-u u &#038;&#038; i razbije skriptu: u JS-u ne koristiti &&. Logotipi na WP-u su PNG (naml27-logo-*-1210.png), WebP nije radio preko image CDN-a.

## Kako se radi izmjena
1. Uređuj samo `src/pages/*.html`, `src/svg/*.svg`, `assets/css/naml.css`, `assets/js/naml.js` ili `build.py` (izbornik i footer su u `build.py`).
2. Pokreni `python3 build.py`, koji generira stranice u rootu i `wordpress/*.html`. Generirane datoteke ne uređuj ručno.
3. Provjeri izgled (screenshot desktop i mobitel ako možeš), pa commitaj i pushaj na `main`. GitHub Pages servira root grane `main`.

Placeholderi u stranicama: `{{base}}` (putanja do assets), `{{link:stranica}}` (interni link), `{{svg:ime}}` (ilustracija iz `src/svg`).

## Alati (tools/)
- `python3 tools/qa.py`: provjera linkova, sidara, ID-ova, alt i balansa tagova. Mora završiti s "NO ISSUES".
- `python3 tools/shot.py index venues ...`: screenshotovi desktop (1366) i mobitel (390) u `shots/` (treba `pip install playwright && playwright install chromium`).
- `python3 tools/dd.py`: screenshot padajućeg izbornika i mobilnog menija.
- Za WordPress korisnik lijepi `wordpress/<stranica>.html` u jedan Custom HTML blok. Kad se mijenja header, footer ili CSS, treba zalijepiti sve stranice; inače samo promijenjenu. Slug za Venue na WP-u je `venue` (WP_SLUG u build.py).

## Pravila dizajna
- Sav CSS je pod `.naml` (da radi u Elementor HTML widgetu bez sukoba s temom).
- Paleta NAML 2027: teal #16929E, tamni teal #02565E, koralj #FF544B, žuta #FFC54B, narančasta #FFA04B. Pozadine #013A40 (deep) i #E8F4F5 (mist).
- Fontovi: Bebas Neue (naslovi), Barlow (tekst), IBM Plex Mono (radar, oznake sektora), s Google Fontsa.
- Potpisni detalj: "pomaknuta sjena" kao kod broda u logu (žuta ili koraljna `box-shadow`/`text-shadow` 3–6px).
- Logo: vektoriziran iz originala, `assets/img/naml27-logo-color.svg|.webp` (svijetla pozadina) i `naml27-logo-white.svg|.webp` (tamna); WebP je 2421 px širok.
- Hero na naslovnici: bijeli logo, ispod naslovni blok (bijela linija, veliko žuto "2027", "APRIL 12–15 / SAN DIEGO, CA"), formacija mlažnjaka u pozadini (`src/svg/jets.svg`), gumbi, odbrojavanje do početka radionice (12. 4. 2027, data-end na #naml-count) i radar (`src/parts/radar.html`, radar s oznakama "La Jolla · Days 1–2" i "NIWC Pacific · Days 3–4" i legendom ispod; na unutarnjim stranicama `radar-mini.html`). Bez "11th Annual Workshop" u naslovu.
- Logotipi organizacija (`src/parts/orglogos.html`: NIWC Pacific, AFCEA San Diego, Underline) su velike pločice (`.logos.big`) na Organizers; Underline logo je lokalni (`assets/img/underline-logo.png`). Osobe su u karticama (`.person`).
- Venues ima sekciju "Getting to NIWC Pacific" (`#niwc-access`): Visitor Center (DBIDS, taxi), Mills St. Gate (CAC/DBIDS), parking i karta `assets/img/niwc-access-map.webp` (iz Restricted_Session_locations.pdf).
- Radar (glavni na naslovnici, mali na ostalim stranicama i loading ekran) je obavezni dio identiteta. Ne micati ga i ne zamjenjivati.
- "CIC" mrežasta pozadina (`.gridbg`) samo na tamnim dijelovima: heroji, page heroji i sekcija lokacija. Bijele sekcije ostaju bijele.
- Venues koristi tamne "sektor" kartice (`.sector`) umjesto slika lokacija; ne stavljati fotografije lokacija dok se ne potvrdi smijemo li.
- Placeholder `{{part:ime}}` ubacuje HTML iz `src/parts/` (radar, radar-mini, cal = dodavanje u kalendar, types = vrste prezentacija).
- Kontrast: koralj #FF544B nikad kao sitan tekst na svijetlom, nego `--coral-ink` #C2352D. Žuta i narančasta samo kao pozadine ili trake, ne kao tekst na svijetlom.
- Dani 1–2 su teal (open), dani 3–4 koralj (restricted), dosljedno svugdje.
- FAQ je na naslovnici (`#faq`). Odgovori smiju biti samo iz službenog CfP-a.
- Mailto linkovi imaju unaprijed upisan naslov (`?subject=`).
- Bez "AI znakova" (vidi falia.co članak): nema srednjih točkica "·" kao razdjelnika, nema dugih crtica (– —), nema strelica na linkovima i gumbima. Rasponi datuma pišu se s običnom crticom (April 12-15), kao na naml2026.org. Nema kutija s brojkama ni tri jednake kartice; koristi rečenicu, tablicu (`part:dates`) ili listu (`.next`, `part:types`).
- Tamni CIC dijelovi i monospace oznake ostaju (namjerna odluka), ali bez jakog sjaja. Hover samo na gumbima, linkovima i karticama koje su linkovi.
- WP blokovi se generiraju bez komentara u CSS-u i JS-u.
- Boje naslova, teksta i gumba su eksplicitno zadane ("Guard against theme typography" u CSS-u), jer WordPress teme boje h1-h6, p i a. Kod novih elemenata na tamnoj pozadini uvijek zadaj boju.
- Nakon izmjena pokreni QA: svi linkovi i sidra, ID-ovi, alt, JS greške (vidi AUDIT.md).
- CSS i JS imaju `?v=hash` u linkovima (cache-busting) koji dodaje build.

## Stranice
Home, Registration (mjesto za Paperform: PAPERFORM_ID ili PAPERFORM_URL u build.py), Agenda (za NAML 2027; Underline embed je zakomentiran, čeka EVENT_ID), Venues (Hyatt Regency La Jolla dani 1–2, NIWC Pacific dani 3–4), Attendance Info (Know before you go + hotel; link u `HOTEL_URL` u build.py, dok je prazan piše "coming soon"), Organizers (General chairs: Erin Hausmann, Pedro Forero; AFCEA chair: RaChelle Curato; Registration chair; Website chair), Sponsors (kontakt michael.lindsey@hpe.com, "Sponsorship info", tablica paketa 2027 `#packages` s 5 razina: Diamond $25,000, Gold $15,000, Silver $7,500, Bronze $3,500, Supplemental Event $2,000 + "NAML 2027 sponsors: To be announced." (NAML 2026 sponzori maknuti 7. 12. na zahtjev organizatora; raspored s razinama ostaje kao zakomentirani predložak u src/pages/sponsors.html, za nove sponzore kopiraj blok, logo u Media Library)), Previous Workshops nema svoju stranicu: popis godina u footeru (u headeru skriveno, SHOW_PAST_IN_MENU = False u build.py) (PAST u build.py, linkovi na Underline). U headeru je zadnji gumb "Register" (žuti) umjesto stavke Registration; svuda piše "Register".

## Kontakti na stranici (footer: bez linka na službeni site)
- Organizatori: naml@us.navy.mil
- Registration support: naml2027@underline.io
- Ostala pitanja: naml@us.navy.mil.
- Sponzorstvo: AFCEA POC Michael Lindsey, michael.lindsey@hpe.com (klijent potvrdio 3. 12.), na Organizers, Sponsors, FAQ i u footeru.
- Info: https://sites.google.com/go.spawar.navy.mil/naml/naml-2027 (umjesto go.mil/naml). Rok za abstracte (13. 12. 2026) je prošao: obavijest (`NOTICE` u build.py) i redak u Key dates maknuti 14. 12. Nema sadržaja o abstractima ni CfP-u.

## Otvoreno
- Vidi i `AUDIT.md` (zona roka, NIWC zgrada i pristup, potvrda tablice pristupa, .ics i slike u WP Media Library).
- Fotografije organizatora i logotipi sponzora učitavaju se s naml2026.org. Za WordPress ih treba prebaciti u Media Library.
- Odbor za 2027 još nije potvrđen (CfP potpisuju Erin Hausmann i Pedro Forero). Website chair je Rafael-Leopold Grabovica (bez linka, samo slika).
- Previous Workshops linkovi (2021-2026) vode na Underline library stranice, korisnik ih je dao.
- Agenda 2027: kad event postoji na Underlineu, upiši EVENT_ID u `src/pages/agenda.html`.
