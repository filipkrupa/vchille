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
