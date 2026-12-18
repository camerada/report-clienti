---
name: report-came
description: Impagina in PDF i report di CAME Comunicazione (agenzia di Maurizio Camerada, Genova) con il layout del report mensile del sito, cioè copertina petrolio, logo CAME e font Bricolage, Inter Tight e Space Mono. Usala ogni volta che serve un report, un resoconto, un'analisi o un confronto prima/dopo in PDF per CAME o per un cliente di CAME (siti, SEO, Search Console, Analytics, social, lavoro svolto), anche se l'utente non nomina il layout e scrive solo «fammi il report» o «fai il PDF».
---

# Report CAME: il layout del report mensile

I clienti di CAME ricevono ogni mese un report del sito con un aspetto preciso. Ogni altro report
(sito nuovo, analisi SEO, prima/dopo, resoconto di lavoro) deve avere lo stesso aspetto: il cliente
riconosce CAME e i documenti sembrano della stessa agenzia. Maurizio l'ha chiesto il 18/12/2026, dopo
un report consegnato col PDF esportato da un editor di documenti, che aveva un aspetto diverso.
Quindi niente PDF esportati da Claude Docs, Google Docs o Word, e niente HTML con uno stile improvvisato.
Una bozza da leggere in un editor va bene, se l'utente la chiede; il PDF finale si fa con questa skill.

## Cosa c'è nella skill
- `assets/modello.html`: tutti i componenti del layout, con testi segnaposto e commenti. Leggilo per intero prima di scrivere.
- `assets/came.css`: lo stile, con i colori e le misure del report mensile. Non modificarlo per un singolo report.
- `assets/logo-came.png`, `assets/font/`: logo e font (licenza OFL), incorporati nel PDF.
- `scripts/crea_pdf.py`: crea il PDF. Usa Chrome se c'è, altrimenti Playwright o WeasyPrint.

## Come si fa
1. **Raccogli i contenuti** e decidi le sezioni. L'ordine del mensile è un buon punto di partenza:
   copertina → «In breve» (2-3 frasi, tre numeri, un grafico) → cosa abbiamo fatto → cosa ci dicono i
   dati (punti numerati) → i numeri (barre e tabelle) → cosa si potrebbe migliorare → firma.
2. **Copia `assets/modello.html`** accanto al report (in un repo: di solito `docs/`, con un nome parlante)
   e riempilo. Nello `<style>` in testa metti il nome del cliente per il piè di pagina
   («CAME Comunicazione per <cliente>»): Chrome non sa leggerlo dalla pagina. Togli i blocchi che non servono.
3. **Crea il PDF**: `python3 <cartella della skill>/scripts/crea_pdf.py report.html "Report.pdf"`.
4. **Guarda ogni pagina** prima di consegnare (per esempio `pdftoppm -r 40 -png report.pdf p`, oppure
   `pypdfium2`). Cerca tabelle spezzate male, pagine quasi vuote, il grafico, la copertina. Si
   correggono con `<section class="sezione">` (pagina nuova), `.nuova-pagina` (salto a mano) e
   `.insieme` (blocco da tenere unito).
5. **Consegna**: in un repo il PDF sta accanto all'HTML; altrimenti dai il file all'utente.

## Regole dei testi
- Italiano. Al cliente si dà del **tu** («il tuo sito»). Nei report per Maurizio si parla del cliente in terza persona.
- Numeri all'italiana: `7.138`, `8,1`, percentuali senza spazio (`46%`).
- Solo numeri verificati sui dati; indica sempre la fonte e la data di lettura (`.fonte` in fondo alla sezione).
- Contatti dal sito = «tocchi» o «clic» su WhatsApp e telefono, non «chiamate».
- I consigli sono **proposte** da valutare insieme, non lavori già decisi: la sezione si chiama
  «Cosa si potrebbe migliorare», con la frase «non partono senza il tuo ok» se il report va al cliente.
- Analytics conta solo chi accetta i cookie: dillo nella nota finale quando usi i suoi numeri.

## Componenti (dettagli in `assets/modello.html`)
| Classe | A cosa serve |
| --- | --- |
| `.copertina` | prima pagina: etichetta mono lime, titolo su tre righe, cliente e sito, «Preparato per/da», luogo e data |
| `h2` + `p.sotto` | titolo di sezione petrolio e riga di introduzione |
| `p.apertura` | il paragrafo di apertura di «In breve» |
| `.kpi` | tre numeri in riquadri, il terzo con la riga lime |
| `.grafico` | colonne mese per mese: altezza = valore / massimo × 105pt; `.evidenza` in lime per il periodo che conta; `.vuota` per i mesi senza dati; `.media` per la linea tratteggiata |
| `.righe` | etichetta mono ciano a sinistra + testo (lavoro fatto, consigli, cautele) |
| `ol.scoperte` | punti numerati nei cerchi ciano, con titolo in grassetto |
| `.barre` | barre orizzontali (provenienza delle visite, pagine) |
| `table` | tabelle; `td.n` per i numeri, `td.n.forte` per la colonna in evidenza (il periodo attuale va per primo) |
| `.riquadro` | blocco petrolio con titolo lime: richieste, invito a sentirsi, pulsante WhatsApp |
| `.chiaro` | nota in riquadro grigio |
| `.firma` + `p.fonte` | firma di Maurizio con il logo e la nota «come leggere questi numeri», dentro `.insieme` |
