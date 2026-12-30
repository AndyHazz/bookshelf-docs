---
description: Set KOReader's home folder to the one with your books in it, and stray text files stay off your shelf. How to check it and change it.
---

# Your home folder

Bookshelf doesn't keep a separate library. It shows the books in KOReader's **home folder**, and everything in the folders inside it.

**It's best set to a folder with only your books in it.** It takes a minute, and it's worth doing before anything else.

## Random text files among your books? { #text-files }

If your shelf is full of things called README, LICENSE, CHANGELOG or OFL, your home folder is probably the top of the device, so Bookshelf is looking through everything on it.

!shot stray-text-files | Home folder at the top of the drive: other apps' text files sit among the books

They're real files, left there by other apps, plugins, fonts and jailbreak tools. KOReader can open text files, web pages and PDFs as books, so Bookshelf shows them like any other book. There's no need to delete them, and some may be needed where they are. [Set your home folder](#set-it) to the folder your books are in, and they go from the shelf.

You may not have chosen the top of the device yourself. It's where Bookshelf looks if you've never set a home folder:

| Device | Where Bookshelf looks until you set one |
|--------|-----------------------|
| Kindle | the whole USB drive (`/mnt/us`) |
| Kobo | the whole USB drive (`/mnt/onboard`) |
| PocketBook | the whole USB drive (`/mnt/ext1`) |
| Android | your device's main storage |

## Keep your books in one folder

Any folder will do, as long as it isn't the top of the device. On a Kindle, `documents` is the usual place; elsewhere, make one called `Books`.

If your books are loose at the top of the drive, move them into a folder first:

- **On the device**, [select them on the shelf](../use/book-menu.md#many-books-at-once) and use **Move to folder…**, or move them in KOReader's file browser. Your progress and highlights go with them.
- **From a computer**, move the `.sdr` folder beside each book along with it. That's where KOReader normally keeps your progress and highlights.

!!! tip "Still a stray file or two?"
    A Kindle keeps its own `My Clippings.txt` in `documents`. To avoid it, put your books in a folder inside `documents` and set that one instead. Or filter it out: long-press the shelf's tab, then **Filters > Format**, and tick only the formats your books use. A filter applies to that one shelf.

Setting a home folder also lets you download from online catalogues: an [OPDS catalogue](../organise/opds.md) needs one that you've set yourself.

## How to set it { #set-it }

<div class="walk" markdown>

<div markdown>

### From an empty shelf

When a Home shelf finds no books, it says **No books here yet** and offers a **Set home folder** button. Tap it, pick the folder that holds your books, and they appear.

!shot empty-shelf-home-folder | An empty Home shelf

### From KOReader's file browser

1. Close the shelf: tap the top of the screen and choose **Bookshelf > Close Bookshelf**.
2. In the file browser, go to the folder that holds your books.
3. Long-press the folder and choose **Set as HOME folder**.
4. Open your shelf again with **Bookshelf > Open Bookshelf**.

!shot fb-set-home-folder | Long-press a folder in the file browser

The same setting is in the file browser's menu too, under the first tab (the filing cabinet): **Settings > Home folder settings > Set home folder**.

</div>

!clip home-folder | Setting KOReader's home folder, then back to the shelf.

</div>

!!! note "Books bought from Amazon or Kobo"
    Books from the Kindle or Kobo store are kept by the device's own library, not as ordinary files, and KOReader can't open most of them by itself. Bookshelf can show them on a shelf of their own with the help of another plugin: see [Calibre, Kindle and Kobo libraries](../organise/other-libraries.md). Books you add yourself (EPUB, PDF, MOBI, CBZ and so on, copied over USB or downloaded) appear straight away.

!!! tip "Folders inside folders"
    Bookshelf looks inside every folder below the home folder, so `Books/Fantasy/Terry Pratchett/...` is fine. On the Home shelf, each folder shows as its own section or tile, and [grouped shelves](../organise/groups.md) like Series and Authors gather books from all of them.

## New books

Bookshelf notices new books on its own while it's open. To check straight away, **swipe down** on the shelf: a **Refreshing library** notice shows while it looks.

If covers or titles look wrong for books you've just added, see [Troubleshooting](../reference/troubleshooting.md).

[Next: open on startup :octicons-arrow-right-24:](startup.md){ .md-button .md-button--primary }
