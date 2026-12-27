# Haydn Info Card

Find out more about this card [here](https://haydnenthusiasts.org/haydn_card.html)

**Interactive web version:** **<https://jsundram.github.io/haydn-info-card/>** — a
periodic-table-style card of all 68 quartets (playable movements, dark mode,
print/mobile layouts). Source and build notes in [`web/`](web/).

Traffic to the web version is tracked with [GoatCounter](https://www.goatcounter.com/);
the dashboard is at
**<https://haydn-periodic-table.goatcounter.com/>**.

## To Generate the latest card:

1. Make whatever edits need to be made.
2. `run ./make_card.sh`
3. This will create the file  `output/Haydn Info Card - Sundram - YYYY-MM-DD.pdf`
4. You may wish to update [haydnenthusiasts.org](https://github.com/jsundram/haydnenthusiasts.org), running the build script there should take care of pulling the latest, and the post-commit hook will take care of the deploy.
5. You may also wish to update the screenshots which are included on haydnethusiasts.org; modify `./make_card.sh` to uncomment out the lines that generate those images.


For a dark front (charcoal background, light text; the back stays white graph
paper), run `THEME=dark ./make_card.sh`. It writes `output/Haydn Info Card - Dark - Sundram - YYYY-MM-DD.pdf`.

## To make a marathon poster

```sh
./make_poster.sh                                    # 36x48, dark, "2027 Philadelphia Haydn Marathon"
./make_poster.sh "2028 Boston Haydn Marathon"       # another title
./make_poster.sh "2028 Boston Haydn Marathon" 24x36 # another size (any WIDTHxHEIGHT in inches)
THEME=light ./make_poster.sh                        # white background
```

This writes `output/<title> - <size>.pdf` and a `.png` preview next to it.
The poster is the card front scaled up, with the title made bigger. It's
vector, so it stays sharp at any size. Every font is embedded, so the shop
prints what you see. The PDF is exactly the poster's size. The background
runs to the edge, and all content stays at least 1" in (`MARGIN=` changes
that), so a slightly off trim never shows white or cuts anything.

To print it on foam board:

* **FedEx Office:** order a *Mounted Poster*, 36" x 48", foam board, and
  upload the PDF.
* **Staples:** order a *Foam Board* poster (it prints straight onto the board
  and is delivered in 5–7 days), or a 36" x 48" poster mounted to foam board,
  which you can pick up the same day. Upload the PDF.
* Pick **matte**. On a dark poster, gloss shows glare.
* If the uploader offers "fit" or "fill", choose **fit**. Since the file is
  already the right size, both should look the same.
* If a person at the counter asks for bleed, make the file again with
  `BLEED=0.125 ./make_poster.sh`. That adds 1/8" of background on every side,
  and the PDF's TrimBox marks the finished size.

Rich darks look darker on paper than on screen. If you can, ask for a small
proof first, or look at the preview.

## Version History
* 2024-04-14 -- first official version of the card with the legend on it.
* 2024-07-15 -- add nickname "lemon" to opus 64#2
* 2024-07-26 -- add nickname "da capo" to opus 1#3
* 2024-10-28 -- added haydn's age during the year of composition to the upper right corner for each opus block.
* 2025-01-02 -- fix a small overlap between the cell anatomy graphic and the table borders.
* 2025-01-07 -- move title down, add copyright/version info to both sides of card. Gray Graph Paper.
* 2025-01-10 -- add a new vertical timeline to the back of the card.
* 2025-05-08 -- use the more common "Graveyard Largo" nickname for opus 76#5.
* 2026-12-26 -- dark theme (`THEME=dark ./make_card.sh`) and marathon posters (`make_poster.sh`). Helvetica is now embedded. The Cell Anatomy box is one hand-drawn outline that is both its border and the edge of its colored bars, so they line up.
