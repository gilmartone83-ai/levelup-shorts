# LEVELUP Shorts

Motore Python che genera gli Short pixel 1080x1920 del canale LEVELUP (video + miniatura), senza voce: testo a schermo e musica chiptune sintetizzata.

- `engines/` engine7 (base) e engine8-21 (varianti di stile). Ogni engine ridefinisce `scene` e `thumb`.
- `music/` chipN.py: musica in numpy. Uso: `python3 chipN.py out.wav durata`.
- `specs/` specifiche degli Short già prodotti (modello da copiare).
- `runs/` script di rendering.

Requisiti: Python 3 con PIL, numpy, cv2; ffmpeg; font DejaVu Sans Bold.
Mux: `-c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart`, poi loudnorm I=-14 TP=-1.5 LRA=9.
Regole contenuto: fatti verificati su almeno 2 pagine, prezzi solo in euro, invito a iscriversi sempre legato a una promessa (con promemoria programmato).
