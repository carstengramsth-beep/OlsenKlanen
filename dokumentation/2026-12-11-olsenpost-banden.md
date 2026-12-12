# OlsenPost: skriv til OlsenBanden (de 5) med ét tryk

11\. december 2026 · Claude Code (ønske fra tråd Nr. 4,05 Medlemskab)

- `meddelelser.html`, fanen **📨 Send mail til medlem**: ny knap **»👥 Vælg OlsenBanden (de 5)«** ved »☑️ Vælg alle«.
  Vælger præcis Kurt, Karin, Tommy, Sanne og Carsten (også afsenderen selv) ud fra `hentOlsenbanden()` (mails fra kartoteket) og sætter kryds i »💬 Send også som intern besked«.
- Fanen **📚 Informationer**: boks »✍️ Skriv til OlsenBanden« – skifter til mail-fanen med de 5 valgt.
- Ét tryk på send: mail fra post@olsenklanen.dk til hver af de 5 + én intern besked til alle 5 (ingen 500-tegns-grænse her) +
  **kopi til postkassen** post@olsenklanen.dk (»[Kopi] emne« med modtagerliste). Kopien sendes ved alle almindelige mails (ikke velkomstbreve).
- Første brug: oplægget »Medlemskab i OlsenKlanen – vi har brug for klare regler« (kun til de 5).
- **Genvej med færdig besked:** `meddelelser.html?gruppe=banden&emne=…&tekst=…` åbner »Send mail til medlem« med de 5 valgt og emne + tekst udfyldt. Carsten trykker kun Send (+ PIN).
  **Teksten ligger kun i linket** – aldrig i en fil i repoet, for hjemmesiden er offentlig (GitHub Pages). Login husker genvejen (`login.html?videre=…`).
- **Fejl rettet (11-12-2026):** Carsten fik »Kun postansvarlige …«, selv om han er 8-B. OlsenPost læste et gammelt medlemsnummer fra fanen (sessionStorage) før det nye login (localStorage).
  Nu vinder det seneste login, nummeret gøres til store bogstaver, og beskeden viser, hvilket nummer siden ser – med »log ind igen« (kladden gemmes).
- **12-12-2026 (venter på/efter Carstens ja):** Beskeder mellem OlsenBanden (intern besked med `kilde: "mail"`, alle modtagere blandt de 5) vises også under **🆕 Nye mails** hos de 5 – blandet med de øvrige mails efter tid, nyeste øverst, mærket »👥 OlsenBanden«. »📖 Åbn og læs« markerer den som læst (`set_af`), og den flytter til **👁 Læste mails**. Tallet på »Nye mails« tæller dem med.
- Fanen **💬 Intern besked** har nu et rødt tal med antal ikke læste interne beskeder (`badge-intern`).
