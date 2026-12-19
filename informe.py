from os import environ
from core.gancio import Gancio
from datetime import date
from urllib.parse import quote
from core.tags import normalize_tag

G = Gancio(
    environ['GANCIO_HOST'],
    environ['GANCIO_USER'],
    environ['GANCIO_PASS'],
    start=2000,
    show_recurrent=False
)

today = date.today()
with open("docs/TAGS.md", "w") as f:
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Tag |\n")
    f.write("|--:|:----|\n")
    for t, c in G.tags().items():
        encoded_tag = quote(t, safe="")
        f.write(f"| {c} | [{t}](https://mad.convoca.la/tag/{encoded_tag}) |\n")


with open("docs/FIX_TAGS.md", "w") as f:
    tags: dict[str, int] = {}
    for e in G.events():
        for t in normalize_tag(*e.tags):
            tags[t] = tags.get(t, 0) + 1
    tags = dict(sorted(
        tags.items(),
        key=lambda kv: (-kv[1], kv[0])
    ))
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Tag |\n")
    f.write("|--:|:----|\n")
    for t, c in tags.items():
        f.write(f"| {c} | {t} |\n")


today = date.today()
with open("docs/PLACES.md", "w") as f:
    f.write("| # | Place |\n")
    f.write("|--:|:----|\n")
    for p, c in G.places().items():
        f.write(f"| {c} | [{p.name}](https://mad.convoca.la/place/{p.id}) |\n")
