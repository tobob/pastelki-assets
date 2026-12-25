# Pastelki — free SVG pictures for little kids

**[pastelki.club](https://pastelki.club/?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets)** is a library of gentle, colourful SVG illustrations for children aged 2–6:
animals, food, vehicles, toys, the sea, space, feelings and more. Every picture is free for personal and commercial
use under the MIT license — for picture books, worksheets, colouring pages, apps, games and videos.

This repository is the downloadable copy of the whole library: every **approved, current** picture from pastelki.club
as an SVG file, plus a catalog with names in 17 languages. It is refreshed automatically from the site.

- Simple shapes, thick soft outlines, a calm pastel palette — nothing scary, loud or busy.
- Every picture is a square `viewBox="0 0 100 100"`: scale it to any size without losing quality.
- Small, clean SVG (no scripts, no external references, no embedded images) — a few kilobytes each.
- Moving parts carry stable ids (`pk-head`, `pk-eye-l`, `pk-leg-r`, `pk-tail`, …) so you can animate them.

## Download

| How | |
|---|---|
| **Everything as a ZIP** | Green **Code → Download ZIP** button on GitHub, or [download the ZIP from pastelki.club](https://pastelki.club/api/download/pastelki.zip) (SVGs only, same files) |
| **A versioned package** | [Releases](https://github.com/tobob/pastelki-assets/releases): every update of the pictures is a release (`v2026.12.10`…) with a ZIP — all SVGs + the catalogue in Polish and English — and a list of new / updated / removed pictures. Prefer an earlier version? Download that release. Latest: [releases/latest](https://github.com/tobob/pastelki-assets/releases/latest) |
| **With git** | `git clone https://github.com/tobob/pastelki-assets.git` — then `git pull` for new pictures |
| **One picture** | Open it in the [gallery](gallery/README.md) and click *raw*, or use a link like `https://raw.githubusercontent.com/tobob/pastelki-assets/main/svg/zwierzeta/cat.svg` |
| **From a CDN** | `https://cdn.jsdelivr.net/gh/tobob/pastelki-assets@main/svg/<category>/<slug>.svg` |
| **On the website** | Browse, search, recolour and download single SVG/PNG files at [pastelki.club](https://pastelki.club/?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets) |

### What's inside

```
svg/<category>/<slug>.svg   the pictures (current approved version only)
catalog.json                every picture: names in 17 languages, category, tags, colour, version, links, sha256
catalog.csv                 the same as a spreadsheet
data/categories.json        category names in 17 languages
gallery/                    preview pages, one per category
scripts/sync.py             refreshes the repository from the public pastelki.club API
scripts/render-png.mjs      renders PNGs at any size
LICENSE, NOTICE.md          MIT license + the additional permission
```

Languages in the catalog: `pl en de fr es it pt nl uk cs sk sv ro hu tr ja zh`. Tags (`tags_pl`) are in Polish.

<details>
<summary>An entry in <code>catalog.json</code></summary>

```json
{
  "slug": "buzka-psa",
  "title": { "pl": "buźka psa", "en": "Dog face", "de": "Hundegesicht", "…": "…" },
  "category": "buzki",
  "tags_pl": ["pies", "buźka", "zwierzę", "szczeniak", "oklapnięte uszy"],
  "color": "brown",
  "color_hex": "#9A6B4A",
  "version": 1,
  "updated_at": "2026-11-20T09:10:31.149740",
  "license": "MIT",
  "file": "svg/buzki/buzka-psa.svg",
  "bytes": 2187,
  "sha256": "…",
  "page_url": "https://pastelki.club/en/image/buzka-psa",
  "raw_url": "https://raw.githubusercontent.com/tobob/pastelki-assets/main/svg/buzki/buzka-psa.svg",
  "site_svg_url": "https://pastelki.club/files/buzka-psa/buzka-psa-v1.svg",
  "site_png_url": "https://pastelki.club/files/buzka-psa/buzka-psa-v1.png"
}
```

`version` grows when a picture is redrawn; the repository always holds the newest approved version.
`site_png_url` is a ready 512 × 512 PNG on pastelki.club.
</details>

## Using the pictures

- **Apps and websites:** use the SVG directly (`<img src="cat.svg">`, `react-native-svg`, Android Vector Drawable
  import, Flutter `flutter_svg`, …). Read `catalog.json` to show the names in the child's language.
- **Print:** SVG is vector — it stays sharp at any size. Open it in Inkscape, Illustrator, Affinity, Figma, Canva or a
  browser and print, or render a large PNG (below).
- **Colouring pages:** the outlines are thick and closed. Remove the `fill` colours (or set them to white) in any
  vector editor, or use the colouring app [Kolorowanki](https://github.com/tobob/kolorowanki), which is built on these pictures.
- **Animation:** groups such as `pk-head`, `pk-arm-l`, `pk-leg-r`, `pk-tail` pivot naturally; `pk-shine-*` and
  `pk-shade-*` mark highlights and shading.
- **Recolouring and editing:** pastelki.club has an editor in the browser (open a picture → *Edit*).

### PNG files

PNGs are not stored in the repository (it stays small and diffs stay readable), but they are easy to make:

```bash
npm install
npm run png                  # png/512/<category>/<slug>.png
npm run png -- 256 1024      # several sizes
npm run png -- 1024 --bg=#ffffff
```

This uses [resvg](https://github.com/RazrFalcon/resvg) — the same renderer pastelki.club uses. Any SVG tool works too,
e.g. `rsvg-convert -w 512 cat.svg -o cat.png` or `inkscape cat.svg -w 512 -o cat.png`.

## License and attribution

The pictures are released under the [MIT license](LICENSE) — © 2026 Pastelki ([pastelki.club](https://pastelki.club/?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets)) —
with an **[additional permission](NOTICE.md)**:

- **Using a picture inside your own work** (a picture book, print, poster, worksheet, app, game, website, video,
  classroom material…), personal or commercial: you **don't** need to show the license or credit anyone.
- **Redistributing the files themselves** (for example as a downloadable asset pack, or on a stock site): include the
  [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) files, and please link back to the source, [pastelki.club](https://pastelki.club/?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets).
  Don't present the pictures as your own stock collection or claim exclusive rights to them.

You may edit, crop, combine and recolour them as much as you like. The pictures are provided "as is", without any
warranty. The name and logo "Pastelki" are not covered by the license. More in plain words:
[pastelki.club/en/license](https://pastelki.club/en/license?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets).

The pictures are Pastelki's own work: they are written as SVG with the help of AI (the Claude model) following a strict
style guide, and a person checks and approves every picture before it is published. No third-party artwork is included.

## Made with these pictures

- **Kolorowanki** — a gentle colouring app for children 2–6: [github.com/tobob/kolorowanki](https://github.com/tobob/kolorowanki) · [pastelki.club/en/apps/kolorowanki](https://pastelki.club/en/apps/kolorowanki?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets)
- **Pasujki** — a calm, offline matching game for children 2–5: [github.com/tobob/pasujki](https://github.com/tobob/pasujki) · [pastelki.club/en/apps/pasujki](https://pastelki.club/en/apps/pasujki?utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets)

## Feedback, problems, ideas for pictures

Found a mistake in a picture or a name, or would you like a picture that's missing?
Tell us at **[pastelki.club/en/feedback](https://pastelki.club/en/feedback?app=other&utm_source=github&utm_medium=readme&utm_campaign=pastelki-assets)**, or
[open an issue](https://github.com/tobob/pastelki-assets/issues). Pictures are fixed on pastelki.club and reach this
repository with the next sync — see [CONTRIBUTING.md](CONTRIBUTING.md).

## How this repository is updated

[`scripts/sync.py`](scripts/sync.py) (Python standard library only) reads the public API
`https://pastelki.club/api/library`, which lists only approved pictures in their current version. It downloads the
SVGs, checks each one (valid XML, `viewBox 0 0 100 100`, no scripts or external references), removes pictures that are
no longer published, and regenerates `catalog.json`, `catalog.csv` and the gallery. A
[GitHub Action](.github/workflows/sync.yml) runs it every day and commits the changes after `npm run validate` has
rendered every SVG. Each such change is also published as a release:
[`scripts/release.py`](scripts/release.py) builds `pastelki-v<date>.zip` (pictures + Polish/English catalogue) and the
notes, and the workflow attaches them to a new tag on the Releases page.

```bash
python3 scripts/sync.py           # refresh
python3 scripts/sync.py --check   # only report differences
```

## Gallery

<!-- gallery:start -->

**1000 pictures in 19 categories.** Click a category for every picture with its name and download links.

**[Animals](gallery/zwierzeta.md)** · Zwierzęta · 119

<img src="svg/zwierzeta/alpaka.svg" width="64" alt="Alpaca"> <img src="svg/zwierzeta/bazancica-w-gniezdzie.svg" width="64" alt="Pheasant hen on her nest"> <img src="svg/zwierzeta/bazant.svg" width="64" alt="Pheasant"> <img src="svg/zwierzeta/bear.svg" width="64" alt="Bear"> <img src="svg/zwierzeta/bee.svg" width="64" alt="Bee"> <img src="svg/zwierzeta/bird.svg" width="64" alt="Little bird"> <img src="svg/zwierzeta/bobr.svg" width="64" alt="Beaver"> <img src="svg/zwierzeta/bocian.svg" width="64" alt="Stork">

**[Baby animals](gallery/maluchy.md)** · Zwierzęce maluchy · 51

<img src="svg/maluchy/alpaka-maluch.svg" width="64" alt="Baby alpaca"> <img src="svg/maluchy/chick.svg" width="64" alt="Chick"> <img src="svg/maluchy/chomik.svg" width="64" alt="Hamster"> <img src="svg/maluchy/cielatko.svg" width="64" alt="Little calf"> <img src="svg/maluchy/duckling.svg" width="64" alt="Duckling"> <img src="svg/maluchy/dzik.svg" width="64" alt="Baby wild boar"> <img src="svg/maluchy/foczka.svg" width="64" alt="Little seal"> <img src="svg/maluchy/foka-maluch.svg" width="64" alt="Baby seal">

**[Animal faces](gallery/buzki.md)** · Zwierzęce buźki · 54

<img src="svg/buzki/buzka-borsuka.svg" width="64" alt="Badger face"> <img src="svg/buzki/buzka-chomika.svg" width="64" alt="Hamster face"> <img src="svg/buzki/buzka-dinozaura.svg" width="64" alt="Dinosaur face"> <img src="svg/buzki/buzka-foki.svg" width="64" alt="Seal face"> <img src="svg/buzki/buzka-hipopotama.svg" width="64" alt="Hippo face"> <img src="svg/buzki/buzka-jeza.svg" width="64" alt="Hedgehog face"> <img src="svg/buzki/buzka-kaczki.svg" width="64" alt="Duck face"> <img src="svg/buzki/buzka-kangura.svg" width="64" alt="Kangaroo face">

**[Food](gallery/jedzenie.md)** · Jedzenie · 60

<img src="svg/jedzenie/ananas.svg" width="64" alt="Pineapple"> <img src="svg/jedzenie/ananas-w-okularach.svg" width="64" alt="Pineapple with sunglasses"> <img src="svg/jedzenie/apple.svg" width="64" alt="Apple"> <img src="svg/jedzenie/babeczka-z-truskawka.svg" width="64" alt="Strawberry cupcake"> <img src="svg/jedzenie/bagietka.svg" width="64" alt="Baguette"> <img src="svg/jedzenie/banana.svg" width="64" alt="Banana"> <img src="svg/jedzenie/blueberries.svg" width="64" alt="Blueberries"> <img src="svg/jedzenie/bone.svg" width="64" alt="Bone">

**[Nature & weather](gallery/natura.md)** · Natura i pogoda · 78

<img src="svg/natura/acorn.svg" width="64" alt="Acorn"> <img src="svg/natura/amonit.svg" width="64" alt="Ammonite"> <img src="svg/natura/cebulka-tulipana.svg" width="64" alt="Tulip bulb"> <img src="svg/natura/chaber.svg" width="64" alt="Cornflower"> <img src="svg/natura/cloud.svg" width="64" alt="Cloud"> <img src="svg/natura/dmuchawiec.svg" width="64" alt="Dandelion clock"> <img src="svg/natura/flower.svg" width="64" alt="Flower"> <img src="svg/natura/gajno-wiewiorki.svg" width="64" alt="Squirrel's drey">

**[Houses & places](gallery/domki.md)** · Domki i miejsca · 54

<img src="svg/domki/altanka.svg" width="64" alt="Gazebo"> <img src="svg/domki/bacowka.svg" width="64" alt="Shepherd’s hut"> <img src="svg/domki/barn.svg" width="64" alt="Barn"> <img src="svg/domki/beehive.svg" width="64" alt="Beehive"> <img src="svg/domki/blok.svg" width="64" alt="Block of flats"> <img src="svg/domki/boja.svg" width="64" alt="Buoy"> <img src="svg/domki/doghouse.svg" width="64" alt="Doghouse"> <img src="svg/domki/domek-dla-ptakow.svg" width="64" alt="Birdhouse">

**[Vehicles](gallery/pojazdy.md)** · Pojazdy · 50

<img src="svg/pojazdy/airplane.svg" width="64" alt="Airplane"> <img src="svg/pojazdy/autobus.svg" width="64" alt="Bus"> <img src="svg/pojazdy/balon-na-gorace-powietrze.svg" width="64" alt="Hot air balloon"> <img src="svg/pojazdy/betoniarka.svg" width="64" alt="Cement mixer"> <img src="svg/pojazdy/bicycle.svg" width="64" alt="Bicycle"> <img src="svg/pojazdy/boat.svg" width="64" alt="Boat"> <img src="svg/pojazdy/car.svg" width="64" alt="Car"> <img src="svg/pojazdy/czerwony-autobus-pietrowy.svg" width="64" alt="Double-decker bus">

**[Clothes](gallery/ubrania.md)** · Ubranka · 53

<img src="svg/ubrania/baca.svg" width="64" alt="Shepherd"> <img src="svg/ubrania/bluza-z-kapturem.svg" width="64" alt="Hoodie"> <img src="svg/ubrania/bluzka-w-kwiatki.svg" width="64" alt="Flowered blouse"> <img src="svg/ubrania/boot.svg" width="64" alt="Rain boot"> <img src="svg/ubrania/ciepla-czapka-dla-misia.svg" width="64" alt="Teddy bear's winter hat"> <img src="svg/ubrania/cieply-szalik-w-paski.svg" width="64" alt="Striped scarf"> <img src="svg/ubrania/czapka-z-daszkiem.svg" width="64" alt="Baseball cap"> <img src="svg/ubrania/czapka-z-daszkiem-do-tylu.svg" width="64" alt="Baseball cap">

**[At home](gallery/dom.md)** · W domu · 86

<img src="svg/dom/akwarium-z-rybkami.svg" width="64" alt="Aquarium with fish"> <img src="svg/dom/banka-na-mleko.svg" width="64" alt="Milk churn"> <img src="svg/dom/bed.svg" width="64" alt="Bed"> <img src="svg/dom/book.svg" width="64" alt="Book"> <img src="svg/dom/chusteczka.svg" width="64" alt="Tissue"> <img src="svg/dom/chusteczka-w-pudelku.svg" width="64" alt="Tissue box"> <img src="svg/dom/clock.svg" width="64" alt="Clock"> <img src="svg/dom/crayon.svg" width="64" alt="Crayon">

**[Toys](gallery/zabawki.md)** · Zabawki · 48

<img src="svg/zabawki/autko-wyscigowe.svg" width="64" alt="Toy race car"> <img src="svg/zabawki/baczek.svg" width="64" alt="Spinning top"> <img src="svg/zabawki/ball.svg" width="64" alt="Ball"> <img src="svg/zabawki/balloon.svg" width="64" alt="Balloon"> <img src="svg/zabawki/balon-z-cyfra-trzy.svg" width="64" alt="Number three balloon"> <img src="svg/zabawki/block.svg" width="64" alt="Toy block"> <img src="svg/zabawki/bucket.svg" width="64" alt="Bucket"> <img src="svg/zabawki/ciuchcia-z-klockami.svg" width="64" alt="Toy train with blocks">

**[Sea creatures](gallery/morze.md)** · Morskie stworzenia · 48

<img src="svg/morze/bialucha.svg" width="64" alt="Beluga whale"> <img src="svg/morze/butelka-z-listem.svg" width="64" alt="Message in a bottle"> <img src="svg/morze/delfinek-skaczacy.svg" width="64" alt="Jumping dolphin"> <img src="svg/morze/fala.svg" width="64" alt="Wave"> <img src="svg/morze/gwiazdka-morska-z-usmiechem.svg" width="64" alt="Smiling sea star"> <img src="svg/morze/homar.svg" width="64" alt="Lobster"> <img src="svg/morze/jezowiec.svg" width="64" alt="Sea urchin"> <img src="svg/morze/kalamarnica.svg" width="64" alt="Squid">

**[Bugs & insects](gallery/owady.md)** · Owady i robaczki · 47

<img src="svg/owady/biedronka-na-lisciu.svg" width="64" alt="Ladybug on a leaf"> <img src="svg/owady/biedronka-na-palcu.svg" width="64" alt="Ladybird on a finger"> <img src="svg/owady/bielinek.svg" width="64" alt="Cabbage white butterfly"> <img src="svg/owady/cykada-na-lisciu.svg" width="64" alt="Cicada on a leaf"> <img src="svg/owady/cytrynek.svg" width="64" alt="Brimstone butterfly"> <img src="svg/owady/gasienica.svg" width="64" alt="Caterpillar"> <img src="svg/owady/gasienica-na-galazce.svg" width="64" alt="Caterpillar on a twig"> <img src="svg/owady/gasienica-pawika.svg" width="64" alt="Caterpillar on a leaf">

**[Dinosaurs](gallery/dinozaury.md)** · Dinozaury · 30

<img src="svg/dinozaury/ankylozaur.svg" width="64" alt="Little ankylosaurus"> <img src="svg/dinozaury/ankylozaurek-maluch.svg" width="64" alt="Baby ankylosaurus"> <img src="svg/dinozaury/dimetrodon.svg" width="64" alt="Dimetrodon"> <img src="svg/dinozaury/dinozaur-z-dluga-szyja.svg" width="64" alt="Long-neck dinosaur"> <img src="svg/dinozaury/dinozaurek-w-czapce.svg" width="64" alt="Little dinosaur in a hat"> <img src="svg/dinozaury/dinozaurek-w-skorupce.svg" width="64" alt="Baby dinosaur in an egg"> <img src="svg/dinozaury/dinozaurek-w-szaliku.svg" width="64" alt="Little dinosaur in a scarf"> <img src="svg/dinozaury/dinozaurek-z-balonikiem.svg" width="64" alt="Little dinosaur with a balloon">

**[Space](gallery/kosmos.md)** · Kosmos · 49

<img src="svg/kosmos/astronauta.svg" width="64" alt="Astronaut"> <img src="svg/kosmos/astronauta-mis.svg" width="64" alt="Astronaut teddy bear"> <img src="svg/kosmos/but-astronauty.svg" width="64" alt="Astronaut boot"> <img src="svg/kosmos/galaktyka.svg" width="64" alt="Galaxy"> <img src="svg/kosmos/gwiazda-kosmiczna-z-usmiechem.svg" width="64" alt="Smiling star"> <img src="svg/kosmos/gwiazda-polarna.svg" width="64" alt="Bright star"> <img src="svg/kosmos/gwiazda-spadajaca.svg" width="64" alt="Shooting star"> <img src="svg/kosmos/gwiazda-w-koronie.svg" width="64" alt="Star with a crown">

**[Music](gallery/muzyka.md)** · Muzyka · 48

<img src="svg/muzyka/akordeon.svg" width="64" alt="Accordion"> <img src="svg/muzyka/banjo.svg" width="64" alt="Banjo"> <img src="svg/muzyka/beben-perkusyjny.svg" width="64" alt="Drum"> <img src="svg/muzyka/beben-z-wesolym-slonikiem.svg" width="64" alt="Drum with an elephant"> <img src="svg/muzyka/bebenek-marszowy.svg" width="64" alt="Drum"> <img src="svg/muzyka/bebenek-tamburyn.svg" width="64" alt="Tambourine"> <img src="svg/muzyka/bebenek-z-kokarda.svg" width="64" alt="Drum with a bow"> <img src="svg/muzyka/bebenek-z-paleczkami.svg" width="64" alt="Drum with sticks">

**[Faces & feelings](gallery/emocje.md)** · Buzie i emocje · 16

<img src="svg/emocje/banka.svg" width="64" alt="Soap bubble"> <img src="svg/emocje/buzia-ze-lza-ze-szczescia.svg" width="64" alt="Happy tears face"> <img src="svg/emocje/emotikon-zdziwiona-gwiazdka.svg" width="64" alt="Surprised star"> <img src="svg/emocje/smutna-buzia.svg" width="64" alt="Sad face"> <img src="svg/emocje/smutna-buzia-z-lezka.svg" width="64" alt="Sad face with a tear"> <img src="svg/emocje/smutna-chmurka.svg" width="64" alt="Sad cloud"> <img src="svg/emocje/smutny-deszczowy-obloczek.svg" width="64" alt="Sad little rain cloud"> <img src="svg/emocje/spiaca-buzia.svg" width="64" alt="Sleepy face">

**[Celebrations](gallery/swieta.md)** · Święta i przyjęcia · 53

<img src="svg/swieta/adwentowy-lampion.svg" width="64" alt="Advent lantern"> <img src="svg/swieta/aniolek.svg" width="64" alt="Little angel"> <img src="svg/swieta/balon-z-usmiechem.svg" width="64" alt="Smiling balloon"> <img src="svg/swieta/balony.svg" width="64" alt="Balloons"> <img src="svg/swieta/balwanek-z-miotla.svg" width="64" alt="Snowman with a broom"> <img src="svg/swieta/choinka.svg" width="64" alt="Christmas tree"> <img src="svg/swieta/choinkowa-bombka.svg" width="64" alt="Christmas bauble"> <img src="svg/swieta/ciastko-w-ksztalcie-gwiazdki.svg" width="64" alt="Star cookie">

**[Sports & play](gallery/sport.md)** · Sport i ruch · 53

<img src="svg/sport/balwan-na-lyzwach.svg" width="64" alt="Snowman ice skating"> <img src="svg/sport/banki-mydlane.svg" width="64" alt="Soap bubbles"> <img src="svg/sport/bidon.svg" width="64" alt="Water bottle"> <img src="svg/sport/bramka-pilkarska.svg" width="64" alt="Football goal"> <img src="svg/sport/deska-surfingowa.svg" width="64" alt="Surfboard"> <img src="svg/sport/deskorolka.svg" width="64" alt="Skateboard"> <img src="svg/sport/dmuchane-kolko-do-plywania.svg" width="64" alt="Swim ring"> <img src="svg/sport/drabinka-do-wspinania.svg" width="64" alt="Climbing frame">

**[przedmioty](gallery/przedmioty.md)** · przedmioty · 3

<img src="svg/przedmioty/kamera-filmowa-na-statywie.svg" width="64" alt="Film camera on a tripod"> <img src="svg/przedmioty/klaps-filmowy.svg" width="64" alt="Clapperboard"> <img src="svg/przedmioty/krzeslo-rezysera.svg" width="64" alt="Director's chair">

<!-- gallery:end -->
