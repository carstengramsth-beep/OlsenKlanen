# Foreningens hilsen på bryllupsdagen

27\. december 2026 · Claude Code sammen med Carsten

- Carstens beslutning: Par får også en hilsen fra foreningen på bryllupsdagen – hvert år.
- Serveren (`sendForeningensBryllupsHilsner` i `functions/index.js`, kaldt fra `tjekIndkommendeMail`) finder par,
  hvor begge er aktive og har en bryllupsdato (samme regel som »Bryllupsdag« på forsiden), fra kl. 7 dansk tid.
- Mærkebryllupper nævnes ved navn (fx »jeres guldbryllup – 50 år som ægtepar«).
- Mailen går til begges egne mails, ellers husstandens. Fast id i `foreningshilsner` oprettes før mailen, så ingen får to.
