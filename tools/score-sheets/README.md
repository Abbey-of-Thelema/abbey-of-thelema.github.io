# Score sheet tools

Every score sheet page on the site is built the same way, from these files.
Ruled in order 2026-1205-900 (Dec 5, 2026). The model page is
/songs/the-police/every-breath-you-take-score-sheet/.

## The files

- `build_sheet.py` builds one final score sheet page from a content file.
- `sheets/every-breath-you-take.py` is the first content file. Copy it for a new song.
- The look is `/assets/score-sheet.css`. Do not style a sheet anywhere else.

## Build a sheet

From the repository root:

    python3 tools/score-sheets/sheets/<song>.py .

This writes the song's page. With `keep_as_filed: True` it first copies the old page to `as-filed/`. Pull before, push after.

## The outline (every sheet, in this order)

1. The song: four lines at most. Kind of song, what anyone hears, what the Tree shows, and how well the higher-self reading fits.
2. The climb: the floor (777, row 10), the gate with its one best reason, the other two gates, where it lands, the roads, where it stops and why.
3. The best finds: three to five, strongest first.
4. Line by line, in the order sung, only lines that carry something: what anyone hears, what the Tree shows, then the connections, Tree and cards first.
5. The voice. 6. The screen. 7. The story. 8. Weak and dropped (ten at most). 9. Still unknown (five at most). 10. Who found what.

## Rules for a content file

- A line is written `{L12}`. The page prints what the content file's `line_text` gives for line 12, or "line 12" if it gives nothing.
  Whoever builds the page fills `line_text`.
- Strength is one of five words: `book` (The book says it), `corr` (A correspondence), `ours` (Our reading),
  `poss` (Possible), `weak` (Weak).
- Every find names who found it.
- Never on a sheet: clock times, "page 2", "filed", house line numbers such as l.3945, codes such as [L14],
  "see 5e", checks that found nothing (except the floor and the gates), "he rules" or "he chooses".
- How the work was done (lyric copies, read logs, misses) goes on the song's record page. It is linked once, at the bottom.
- Write sentences that make sense read aloud. Antichrist listens to these pages.
