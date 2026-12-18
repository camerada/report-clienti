# Modello dei report CAME (resoconto/)

Serve per i report **scritti a mano** (da Claude Code) per CAME Comunicazione e i suoi clienti:
report su un sito nuovo, analisi, resoconti di lavoro, confronti prima/dopo. Ha lo **stesso aspetto
del report mensile del sito** (`lib/impagina.php`): copertina petrolio con la fascia ciano e la
barra lime, logo CAME, Bricolage Grotesque + Inter Tight + Space Mono, «In breve» con tre numeri e
grafico, righe con l'etichetta ciano, firma di Maurizio, piè «CAME Comunicazione per <cliente>».

Il report mensile automatico resta com'è (`report.php`): questo modello non lo sostituisce.

## File
- `came.css`: lo stile. Colori e misure presi da `lib/impagina.php`: se cambia uno, va cambiato l'altro.
- `modello.html`: tutti i componenti, con testi segnaposto e commenti.
- `logo-came.png`: logo per copertina e firma. I font li prende da `../risorse/` (gli stessi del mensile).
- `crea-pdf.sh`: fa il PDF con Google Chrome, senza intestazioni del browser e senza scaricare niente.

## Come si usa
1. Copiare `modello.html` nel repo del cliente, accanto al report di testo (di solito `docs/`), con un nome parlante.
2. Riempire: piè di pagina con il nome del cliente, copertina, sezioni. Togliere i blocchi che non servono.
3. `sh ~/github/report-clienti/resoconto/crea-pdf.sh docs/report.html "docs/Report.pdf"`
4. Guardare le pagine (`pdftoppm -r 40 -png`) prima di consegnare: salti pagina, tabelle, grafico.

Il primo report fatto così: `ferramentagenova/docs/REPORT-SITO-NUOVO-2026-12-18.html` (18/12/2026),
un esempio completo con grafico mese per mese, tabelle prima/dopo e riquadro petrolio.

## Da sapere
- Chrome non legge testi della pagina nel piè di pagina: il nome del cliente si scrive nello `<style>` in testa all'HTML.
- Ogni `<section class="sezione">` comincia su una pagina nuova, come le sezioni del mensile.
  `.nuova-pagina` forza un salto, `.insieme` tiene un blocco sulla stessa pagina.
- Tono: come il mensile. Al cliente si dà del **tu**; i report per Maurizio parlano del cliente in terza persona.
- Mai i PDF esportati da Claude Docs o da altri strumenti per un report CAME: hanno un altro aspetto.
