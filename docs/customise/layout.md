---
description: Columns and rows, cover badges and captions, text sizes, fonts and the page-turn animations.
---

# Layout, fonts and animations

## Columns and rows

!shot:side adjust-size | Adjust shelf/top panel size.

**Bookshelf > Adjust shelf/top panel size…** sets how many covers fit across (**Columns**, 2 to 6) and how many rows of them the shelf gets (**Rows**). The top panel fills the rest. It works in portrait and landscape alike. Pinching the shelf does the same, quicker.

List and spine shelves have their own row counts, in each shelf's **View mode**.

## On every cover

**Bookshelf > Settings > Cover display** decides what's drawn on and around covers:

<img class="shelfrow" src="../../assets/ui/cover-row-0-light.webp#only-light" alt="A row of covers with a favourite heart, series numbers and finished marks" style="max-width:640px;margin:1.4rem auto"><img class="shelfrow" src="../../assets/ui/cover-row-0-dark.webp#only-dark" alt="A row of covers with a favourite heart, series numbers and finished marks" style="max-width:640px;margin:1.4rem auto">

<div class="shots" markdown>

!shot badge-heart-series | A favourite heart and series #1.

!shot badge-finished | Completed book badge: Bookmark style.

!shot badge-progress | Progress bar and reading bookmark.

</div>

<div class="shots" markdown>

!shot cover-display-menu | Settings > Cover display, page 1.

!shot cover-display-2 | Page 2.

</div>

| Setting | What it does |
|---------|--------------|
| **Cover captions** | The line under each cover: **Title**, **Author**, **Series**, **Custom…** or **None**. |
| **Show author below series** | The author under each series stack. |
| **True cover aspect ratio** | Each cover at its real shape, rather than all the same. **Tallest cover shape** caps how tall. |
| **Square cover corners**, **No cover drop shadow** | Flatter covers. |
| **Default folder style** | How folders and groups look, on any shelf that hasn't chosen. |
| **Progress bars** | A thin bar on books you're reading. |
| **Reading bookmarks** | A bookmark on books you're reading. |
| **Page badge** | **Pages**, **Percent read**, both, or **Off**. |
| **Completed book badge** | **Bookmark style**, **Small tick box** or **None** on finished books. |
| **Fade finished books** | Finished books drawn faded and see-through, so the wallpaper shows a little. On spine shelves a series box fades too, once every book in it is finished. |
| **On-hold display** | A pause badge, a faded cover, both or neither. |
| **Show series #** | The **#3** badge: **Always**, **Within series folder** or **Never**. |
| **Favorite icon or star rating** | A **Heart** or **Star** on favourites, or **Stars (rating)**: your star rating on every rated book. |
| **Stack count badge** | How many books a stack holds. |
| **Show count on series boxes** | The "2/8" on a series box on a Spines shelf, and the number after the name of a series laid flat. |
| **Cover opening effect** | The cover flexes open as a book launches. |

Each mark, from **Progress bars** to **Favorite icon or star rating**, has two switches at the top of its submenu: **Show on covers** (the cover grid, and anywhere else a cover is drawn) and **Show on spine shelves** (a face-out cover there, and the small mark on a spine). **Progress bars**, **Reading bookmarks** and **Fade finished books** have nothing else to choose, so their rows say where they show: **Covers and spine shelves**, **Covers only**, **Spine shelves only** or **Off**. On spine shelves, progress bars and the page badge start off and the series number on; the rest follow covers until you change them.

## Text sizes

!shot:side text-size-menu | Settings > Text size.

**Bookshelf > Settings > Text size** scales each part on its own: **Cover captions**, **Cover badges**, **Stack & folder labels**, **Spine text**, **Shelf menu**, **List text**, **Top panel**, **Modules**, **Start menu** and **Modal tabs** (the tabs in a book's menu).

Each opens a slim page at the bottom of the screen, so the shelf behind shows the change as you make it. Its title gives the size (**Shelf menu font scale: 118%**, say).

!shot size-slider | A size page: the slider, its steps, and Default.

 Drag the slider or tap the steps either side of it, then **Done** to keep it, **Default** to go back to 100%, or **Cancel** to leave it as it was. A tap outside the page keeps it too. Swipe left or right on the shelf behind to see the change on other pages.

## Fonts

Bookshelf comes with three fonts: **Roboto Condensed** for its interface, **Inter ExtraBold** for the top panel's title and **Caveat** for the handwritten author line.

!shot:side ui-font-picker | Bookshelf UI font.

- **Bookshelf > Settings > Bookshelf UI font** sets the interface font, or **Follow KOReader**.
- Each top panel and list line has its own font, in its [line editor](top-panel.md#edit-a-line).

## Image contrast

**Bookshelf > Settings > Image contrast** gives pictures more punch on a screen with few greys:

- **Covers and ornaments contrast boost** deepens the darks and lifts the lights of covers, spines and ornaments. Each picture keeps its own middle grey, so a dark ornament stays dark and a pale cover stays pale.
- **Wallpaper contrast** and **Wallpaper brightness** adjust the wallpaper on its own.

All three start at 0%, the pictures as they are. Each opens a slider page like the text sizes; swipe left or right on the shelf behind it to see the change on other pages before you tap **Done**.

## Animations

On e-ink, Bookshelf can wipe across the screen as it changes, so a change reads as movement rather than a flash. Under **Bookshelf > Settings > Behavior**:

- **Page turn animation**: shelf page turns, and paging the shelf menu.
- **Start menu animation**: the start menu opening and closing.
- **Full screen animation**: a shelf going full screen and back, wiping up over the top panel's space and back down.

Each can be **Off**, **Fast**, **Normal** or **Smooth**. Page turns and the start menu start on **Fast**, full screen on **Normal**. They only show on e-ink screens.

<div class="shots" markdown>

!shot behavior-menu | Settings > Behavior.

!shot page-turn-animation | Page turn animation.

</div>

## Spine text

**Bookshelf > Settings > Library & search > Spine text direction**: **Top to bottom**, as British and American books are printed, or **Bottom to top**, as in much of Europe.
