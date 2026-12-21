# Buď v chille

Bezplatná krízová pripravenosť pre domácnosti: audit, kalkulačka zásob, výbava, evakuačný batoh, rozhodovač zostať/odísť, osobný plán, núdzové karty, správy od inštitúcií a tlačoviny (PDF) pre deti, školy aj dospelých. Vychádza z odporúčaní MV SR.

- Web: https://vchille.sk
- Bez registrácie, údaje ostávajú len v prehliadači používateľa (localStorage), funguje aj offline (service worker).
- Jazyky: `i18n/*.json` (zdroj je `sk.json`). Nový jazyk = kópia `sk.json` s rovnakou štruktúrou.
- Správy: `feed.json` (snímka, obnovuje sa commitom).

## Nasadenie
Každý push do vetvy `main` sa automaticky nasadí cez GitHub Pages na doménu `vchille.sk` (súbor `CNAME`).

## Dizajn
Jediný zdroj pravdy: `design-system/MASTER.md`.
