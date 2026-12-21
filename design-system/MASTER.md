# Buď v chille – dizajnový systém (smer A · Signál)

Občiansky, pokojný, dôveryhodný. Švajčiarska mriežka, jedna signálna farba.

## Farby
| Token | Hodnota | Použitie |
|---|---|---|
| --red | #c8102e | 112, hlavné CTA, varovania (biely text 5,9:1) |
| --night | #101418 | hero, tmavé plochy, vybraný stav |
| --blu | #0b4f8a / tmavý režim #3b7fd0 | ukazovatele postupu, sekundárne tlačidlá |
| --soft | #f1efea / #1e1e1e | podklady, výstrahy |
| --line2 | #cfd4d9 / #3a4048 | tenké okraje 1px |
| --yel | #f2b705 | len detské tlačoviny a stav „pozor“ |

## Písmo
Archivo (latinka) + Golos Text (cyrilika) ako záloha. Škála 13 / 15 / 17 / 21 / 28 / 40 / 60–76 px. Nadpisy 800–900, text 400, `text-wrap: balance`.

## Rozostupy a tvary
4 / 8 / 12 / 16 / 24 / 32 / 48 / 72 px. Zaoblenie 6 px. Okraje 1 px, tlačidlá 2 px.

## Komponenty
Tlačidlo (červené = hlavná akcia, max. 1 na sekciu), karta (1px okraj, 6px), karty vždy v jednom riadku (posuv do strany s prechodom do stratena), segmentový prepínač, krok cesty (kruh s číslom → ✓), výstraha (červený ľavý pruh), „Ďalší krok“ (tmavý pruh na konci každej sekcie), spodná lišta na mobile.

## Logo
Biela paprička v tvare ucha v červenom kruhu: „počúvame ťa“ + paprička.

## Tón textov
Tykanie, krátke vety, slovesá v rozkazovacom spôsobe, žiadna panika ani výplň.

## Pohyb
240 ms, cubic-bezier(.2,.8,.2,1). Len transform a opacity: plnenie ukazovateľov, „pop“ dokončeného kroku, šípka pri „Ďalší krok“. Rešpektuje prefers-reduced-motion.

## Tlačoviny (PDF) – šablóna a pravidlá (dec. 2026)

Jeden systém pre všetky PDF. Nové materiály sa skladajú len z týchto dielov, nič sa nekreslí nanovo.

### Typografia a čitateľnosť
- Písmo: Atkinson Hyperlegible Next (latinka), Golos Text (azbuka), Noto Sans Devanagari (hindčina). Všetko uložené v `fonts/`, žiadne CDN.
- Telo 16 px = 12 pt (deti 19 px), riadkovanie 1,5, mierne väčšie rozostupy písmen a slov.
- Zarovnanie vľavo, žiadna kurzíva, žiadne bloky verzálkami, odseky max. 64 znakov.
- Kontrast textu ≥ 8:1, informácia nikdy len farbou. Funguje aj čiernobielo.
- Polia na písanie ≥ 12 mm, štvorčeky na zaškrtnutie 6 mm (dysgrafia).
- PDF sa tlačí z prehliadača ako text s tagmi (čítačky obrazovky), nikdy ako obrázok.

### Farba podľa publika (jediný akcent na dokument)
| Publikum | Akcent | Použitie |
|---|---|---|
| Deti, škôlka | žltá #f6c21a (text čierny) | Misia, A4 pre škôlku |
| Škola | modrá #0b4f8a | A4 pre školu |
| Dospelí, domácnosť | červená #c8102e | Príručka, A4 zhrnutie |
| Rodina, osobné | čierna #1b1f24 | Rodinný list, zošit, karty, zoznamy, plán |

### Diely
- **Obálka** (`COVER`, viacstranové brožúry): pruh 10 px v akcentovej farbe, značka (logo + „Buď v chille“ + vchille.sk), jedna veľká linková ikona, názov 52 px, podnadpis, poznámka o zdroji dole. Žiadny farebný panel.
- **Prvá strana** (`TOP`, jednostranové materiály, karty, zoznamy, zošit): pruh 10 px v akcentovej farbe, značka, nadpis 34 px.
- **Ďalšie strany** (`HD`): malé logo + nadpis, čiara pod ním.
- **Päta**: „Buď v chille · názov · vchille.sk“ vľavo, „strana / počet“ vpravo (okraje strany v tlači).
- Komponenty: `p-box`, `p-alert` (červený ľavý pruh), `p-sos` (112), `p-num` (čísla), `p-check`, `p-field`, `p-draw`, `p-bub` (deti).

### Jednostranové materiály
Musia sa zmestiť na 1 A4 v každom jazyku. `fitPages` postupne zhusťuje medzery a v krajnom prípade zmenší písmo na 15 px (11,25 pt). Ak sa ani tak nezmestia, dokument dostane druhú stranu, obsah sa nikdy neoreže.

### Šetrenie atramentom (pravidlo od 21. 12. 2026)
- Žiadne veľké plochy sýtych farieb. Farba len ako tenký pruh, rámik, čiara ikony alebo text.
- Žiadne geometrické ilustrácie (štvorec/kruh/trojuholník, geometrický maskot). Ilustrácie = linkové ikony Tabler Icons (MIT), hrúbka 1,2–1,6, cez `ICO(názov, veľkosť, farba)`.
- Zvýraznenia (112, dôležité upozornenia) sú orámované, nie vyplnené. Signálne karty do okna: biely papier, hrubý farebný rám, veľké farebné slovo.
- Svetlo-sivé podklady (#f6f7f8) len pre malé boxy.

### Mnemotechnické obrázky pre deti (zoznam, používať všade rovnako)
| Čo si zapamätať | Obrázok | Kde |
|---|---|---|
| 150 hasiči | 0 je jazero s vlnkami (odtiaľ berú vodu), modrá čiara | Misia s. 2–3, A4 škola |
| 155 záchranka | 5 je vozíčkar (Tabler wheelchair), červená čiara | Misia, A4 škola |
| 158 polícia | 8 sú putá (dva krúžky so zámkom), modrá čiara | Misia, A4 škola |
| 112 | veľké červené číslo v rámiku + telefón | všade |
| Keď niečo húka / zhasne svetlo | zvonček (bell-ringing) | A4 škôlka |
| Číslo pomoci | telefón (phone-call) | A4 škôlka |
| Moje meno a adresa | menovka (id-badge-2) | A4 škôlka |
| Cudzí človek | ruka stop (hand-stop) | A4 škôlka, pravidlá |
| Dym | plameň (flame), ísť dole pri zemi | A4 škôlka |
| Veľká voda | schody hore (stairs-up), nie do pivnice | A4 škôlka |
| Strach | balón = nafúknem papričku (balloon) | A4 škôlka, Keď mám strach |
| Hračka a kartička | hračka (horse-toy) | A4 škôlka |
| Zastav sa / Počúvaj / Pomôž | ruka, ucho, srdce | Moje tri zlaté pravidlá |
| Maskot Čili | linková paprička (Tabler pepper), červená | celá Misia |

Číslice sú v `NUMPIC(číslo, výška)`, ikony v `ICO(názov, veľkosť, farba)`.
