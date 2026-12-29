# Wheel to turn

> !! **[Open the tool](f57v_kolo/index.html)**

The wheel from folio f57v cut into the centre and four rings that can be turned in the browser. It was made on 6 Oct 2026 at RemoteFox's request; since 8 Oct it shows the wheel in our reading, the same as the [wheel analysis](../remotefox_analyza_kola.md).

## What it can do

- **Turn the rings.** A ring is grabbed with the mouse and turned, or stepped with the buttons: "place" is one place of the row of seventeen (360/68°), "quadrant" is a quarter of the circle. The button "rings back" returns the rings to their initial position.
- **Three views.** The default is the scan with Latin script above every word: the label stands in the empty band just outside its ring and turns with it; words are blue, marks red, signs written as a number purple. With the choice "on the wheel" one can switch to the bare scan or to the transcription into Latin script written along the rings instead of the scan (there the words are black).
- **Lines.** The red line is a ray. It is grabbed with the mouse anywhere outside the wheel (there is a free margin around the wheel for that, the line ends in it with a small circle) and turned the same way as a ring; it also works with a slider. The button "add" adds another line of a different colour, a quarter of the circle further; the mouse outside the wheel grabs the line nearest to it. The mark "↕" next to the small circle at the end of a line extends it through the centre to the other side and the next click shortens it again; an extended line can be grabbed by both ends and the table next to it shows what stands on one side and on the other. The table below the wheel has a column for each line and says what stands on it in which ring; it is collapsed and opens by clicking on "what stands on the lines and stepping the rings" (the buttons for stepping are in it as well). Angles have zero at the top and run clockwise. The reading of the manuscript along the wheel (below) always starts from the first, red line.
- **Quadrants of the row.** Four black dashed lines from the centre to the edge divide the wheel into quadrants of the row of seventeen: each goes through the middle of the gap between `172` and `o` (at 304.3°, 44.7°, 134.1° and 219.1°, the same boundaries as in the [wheel analysis](../remotefox_analyza_kola.md)). They stand in place even when the rings are turned: they show the quadrants of the wheel as it is drawn. They are switched off with the checkbox "row quadrants".
- **Drawing.** The choice "mouse" switches the mouse from turning to drawing in the chosen colour. The drawing either stands (like a transparent foil over the wheel), or belongs to the ring on which the stroke began and turns with it; this way a sign can be marked and one can follow where it ends up when turning. The last stroke can be taken back, the whole drawing can be erased.
- **Notes and folio f66r next to the wheel.** On a wide monitor there is a small field for notes to the right of the wheel (a few words that are being read just now) and below it folio f66r as text: the word of the column, the sign of the column, the line of text, as it stands on the scan ([folio in the gallery](../images/teorie/f66r_sken_s_prepisem.jpg)). By ticking a checkbox the scan of the folio with the transcription is added under the text. In a narrow window both move below the wheel.
- **The state is remembered.** The turn of the rings, the lines, the drawing and the notes are saved in the browser (on the computer where the wheel is being worked with) and are back after the page is opened again.
- **Discs on top of each other.** With the switch a turned ring carries all the inner ones, as if they lay on it.
- The word `dairal` outside the circle turns with the first ring.

## Read the manuscript along the wheel

Below the wheel one can type or choose a line of the manuscript. Each of its signs (or only the last sign of a word, or the whole word) is found on the chosen ring, from several occurrences the first one clockwise from the ray, and what stands at that place in the other rings, as they are currently turned, is listed. The only setting is the turning.

## The aid from the experiment

Collapsed below that is the aid that we built and measured according to the wheel theory (`docs/FACTS.md` I39, [write-up](../remotefox_analyza_kola_pokusy.md#an-aid-with-step-2-the-start-of-a-word-by-setting)): a Latin sentence is typed and one sees syllable by syllable what the aid makes of it and in what setting. It is not a drawn wheel read literally; from the folio it takes only the order of the row of seventeen.

## What changed against the transcription

The drawing of the rings, the table of the ray and the reading of the manuscript take the items as we read them ([why](../remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription)):

| place | before, per the transcription | now |
|---|---|---|
| first ring, beginning | `sal`, `y` | `saly` |
| first ring | `dy`, `das` | `dydas` |
| first ring, end | `s`, `aiin` | `saiin` |
| first ring | `vs`, `ar` black as words | red as marks |
| third ring | `yf`, `vo` black as words | red as marks |
| third ring | `ch'` | `sh`, red as a mark |
| first ring | `sh` black as a word | red as a mark |
| row, sixteenth place of the first quadrant | `I` | `c` |
| centre | `ara?arar` | `aralarar` |

The first ring thereby has 51 items instead of 54. Searching for a whole word on the first ring now finds `saly`, `dydas` and `saiin`, and searching by signs finds `sh` also in the third ring.

## Limits

- **`169v` is still one item.** In the wheel analysis we have read it as two signs since 8 Oct; in the shared reading (`scripts/f57v_reading.py`) this is not yet so, so it is not so here either.
- **The positions are measurements of ink on the scan** (`data/f57v_prstence.tsv`). A word joined from two items of the transcription reaches from the beginning of the first to the end of the second.
- **Searching by signs finds only a sign that stands alone.** A sign inside a word of a ring is not searched for.

- **Folio f66r is copied onto the page from the printout `data/f66r_figure_run.txt`.** When the reading of the folio changes, `scripts/figures/f66r_figure.py` and then `scripts/figures/f57v_turntable.py` must be run.

**Files:** `scripts/figures/f57v_turntable.py`, `scripts/f57v_reading.py`, `tools/f57v_kolo/index.html`, `data/f57v_prstence.tsv`, `data/f66r_figure_run.txt`
