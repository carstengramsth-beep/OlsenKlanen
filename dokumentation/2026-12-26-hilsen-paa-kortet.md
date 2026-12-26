# Fødselsdagshilsen: kom ikke på kortet (Valde)

26\. december 2026 · Claude Code sammen med Carsten

- Problem: Carsten sendte en hilsen til Valde (12 år, 25. dec.). Mailen blev sendt, og der stod »✓ Hilsen sendt«.
  Men hilsenen blev ikke gemt i `hilsener`, så Valde fik intet ⭐ og intet fødselsdagskort.
  Årsag: gemningen efter mailen fejlede i stilhed (fejlen blev kun skrevet i konsollen).
- Nu: gemningen prøves to gange. Fejler den stadig, får afsenderen besked med det samme.
- Nyt: Står der i browseren, at mailen er sendt i dag, men hilsenen mangler på kortet, viser rækken
  knappen »⭐ Sæt hilsen på kortet«. Den gemmer hilsenen på kortet (`kun_kort: true`) uden at sende en ny mail.
