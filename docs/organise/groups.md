---
description: Series, author and genre shelves, series boxes, author name formatting and author photos.
---

# Series, authors and genres

Grouped shelves show one stack per series, author, genre, collection, format, rating, language or decade. Tap a stack to open it. These come from each book's own metadata, or from Calibre's if you use [Calibre metadata](other-libraries.md#calibre).

Comics (CBZ, CBR and CB7) that carry a **ComicInfo.xml** use it: their own title, writers, series and issue or volume number, summary and genres, in place of the file name. Bookshelf reads them in the background, so a comic you've just added may show its file name for a moment.

A book with several authors, genres or collections appears under each of them. To show it only once, turn on **Bookshelf > Settings > Library & search > Show each book in one group only**: it stays under its first author or genre, or the collection highest in KOReader's collection list. Search and filters still find it under all of them.

<div class="walk" markdown>

<div markdown>

## Series

The **Series** shelf shows each series as a **Collage** of its covers, most recently read first. Open a series and its books are in order.

Elsewhere, the **#3** badge on a cover says where a book sits in its series. Choose when it shows under **Bookshelf > Settings > Cover display > Show series #**: **Always**, **Within series folder** or **Never**. **Show on books facing out**, on the same page, adds it to face-out books on spines shelves.

### Series boxes

On a spines shelf, set **View mode > Series boxes** and each series stands as an **open slipcase** holding its books, with a count of how many you've read, like "2 / 8". Pick the front: **Cover** (the first cover as a sticker), **Plain** (just the series name) or **Spines** (the books spine-out, with the first cover printed across them; every spine in a box shows its title, or, if one is too narrow, none do). Tap a box to open the series, its books face out in order.

**Lay flat** has no box: the series' books lie in loose stacks, side by side when one stack would be too tall, with the series' name and how many books it has on the edge of the shelf. Tap or long-press any book in a stack as you would its spine; tap the name to open the series.

!shot series-lay-flat | Series boxes: Lay flat

Once you've finished every book in a box (its count reads 8 / 8, say), it fades as a finished book does, when **Bookshelf > Settings > Cover display > Fade finished books > Show on spine shelves** is on.

!shot series-boxes | Series boxes on a spines shelf, with read counts

To hide the counts, turn off **Bookshelf > Settings > Cover display > Show count on series boxes**. That covers the number after a laid-flat series' name too.

On a Covers or List shelf, **View mode > Series boxes** is **On** or **Off**: each series gets one tile, on a shelf of books and inside an author or other group.

A series with only one book on the shelf stays an ordinary book.

A series can keep its own look on every shelf: **long-press its box** and choose **Box style** (**Same as shelf**, **Cover**, **Plain**, **Spines** or **Lay flat**), or **Box colors…** for its own background and name colour.

### Series within a series

Some worlds span several series: Robin Hobb's Realm of the Elderlings holds the Farseer, Liveship Traders and Tawny Man trilogies, among others. Name each one after the world, a dot, then its own name, such as "Realm of the Elderlings.Farseer", the way [Calibre names sub-groups](https://manual.calibre-ebook.com/sub_groups.html), and turn on **Bookshelf > Settings > Library & search > Nested series**.

It has to be a dot, with no space after it. A colon is just part of the name, so "Discworld: Witches" and "Discworld: Unseen University" stay separate; rename them to "Discworld.Witches" and "Discworld.Unseen University" in Calibre and send the books to your device again.

The **Series** shelf then shows one "Realm of the Elderlings" stack. Open it and each series inside is a box of its own, named "Farseer" and so on, on Covers, List and spines shelves alike. Tap a box for its books in order.

A world needs at least two series inside it to be gathered; a name with a single dotted part stays as it is. Names that only look dotted, like "Mr. Monk" or "Book 1.5", are never split.

In Calibre, choose the Series column under **Preferences > Look & feel > Tag browser > Hierarchy and searching** and the same names show as a tree there too.

</div>

!clip series | The Series shelf, and a series opened.

</div>

## Authors

Add an **Authors** shelf for a stack per author, or **Author ›** (under **Just one**) for one author's books.

!shot:wide authors-shelf | An Authors shelf

**The same author two ways?** Some books store "Osman, Richard", others "Richard Osman". **Bookshelf > Settings > Library & search > Author name formatting** sets **First Last** or **Last, First** for every book, and merges the variants either way. Surname sorting understands particles, so *de Maupassant* sorts under M.

### Author photos

**Bookshelf > Online tools > Find author images online…** looks up a photo for each author without one, from Open Library, or Wikipedia when Open Library has none. Progress shows in the top panel's status line, with **Stop**. Nothing is downloaded until you ask. Each photo is cropped to a book cover's shape, so author stacks line up with the covers around them.

!shot:side author-menu | Long-press an author's stack

For one author, long-press their stack and choose **Find author image online**. A wrong person? Long-press again for **Clear author image**.

## Genres

!shot:wide genres-shelf | The Genres shelf, as ribbons

The **Genres** shelf shows the biggest genres first. Genres come from the book's own tags (or Calibre's tags, or [Hardcover](hardcover.md)'s genres for linked books).

To change a book's genres, long-press it, open the **Tags** tab and tap **Edit**: the cross on a genre removes it, and **+ Add** adds one, or a **New tag**. Long-press a genre pill to **Rename** it, or **Pin to shelf menu** to make it a shelf. These edits are for that one book, and aren't sent back to Calibre.

**Hide single-book series and genres**, under **Settings > Library & search**, tidies grouped shelves in a library where lots of books have a genre of their own.

## Pictures for stacks

Any series, author, genre or collection stack can have a picture of your own. Long-press it and choose **Set … image…**, or drop images into the **image library**: see [Folders](folders.md#pictures-for-folders-and-stacks).

## How stacks look

Stacks follow the shelf's **Folder tiles** style on a covers shelf (**View mode > Folder tiles**): **Divider card**, **Ribbon**, **Book stack**, **Collage**, **Text** or **None**. A count badge on each stack says how many books it holds; change it under **Settings > Cover display > Stack count badge**.

<div class="shots" markdown>

!shot tile-divider | Divider card

!shot tile-ribbon | Ribbon

!shot tile-book-stack | Book stack

</div>

<div class="shots" markdown>

!shot tile-collage | Collage

!shot tile-text | Text

!shot tile-none | None

</div>
