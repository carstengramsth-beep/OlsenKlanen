# Foreningens hilsen på fødselsdagen

26\. december 2026 · Claude Code sammen med Carsten

- Carstens beslutning: Alle medlemmer får altid en hilsen fra foreningen på selve fødselsdagen.
  De personlige hilsner fra medlemmerne kommer oven i.
- Serveren (`sendForeningensHilsner` i `functions/index.js`, kaldt fra `tjekIndkommendeMail` hvert 5. minut)
  finder alle aktive med fødselsdag i dag, fra kl. 7 dansk tid.
- Hilsenen gemmes i `hilsener` med `fra: "OlsenKlanen"` og `forening: true`, så den altid står på fødselsdagskortet.
  Har personen en mail (egen, husstandens eller mor/fars for børn), sendes den også som mail fra post@olsenklanen.dk.
- Fast id `forening_<år>_<fornavn>_<fødselsdato>` oprettes før mailen, så ingen får to.
- Teksten: »Kære X – Stort tillykke med de N år! Vi håber, du får en rigtig dejlig dag. Kærlig hilsen fra hele familien i OlsenKlanen«.
- Kræver at »Deploy Cloud Functions« køres (Actions).
