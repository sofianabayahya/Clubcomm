# Stijlvoorbeeld Leerlijn Sofian 1.3 (Spoor 1, concept)

- `voorbeeld.pdf`: 8 voorbeeldpagina's ter beoordeling. Dit is **geen** volledig handboek.
- `bouw.py`: maakt `voorbeeld.html` uit `../register/methodiekregister.json`.
- `pdf.js`: maakt `voorbeeld.pdf` met Playwright. Optioneel geef je een map mee voor schermafbeeldingen per pagina.
- `stijl.css` is de basis. `stijl-knvb.css` is de KNVB-stijl en is standaard; zonder die stijl draai je `python3 bouw.py --eigen`. De lettertypen in `fonts/` zijn allemaal open source.

Opnieuw maken: `python3 bouw.py && node pdf.js`
