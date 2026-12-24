---
description: Browse MangaDex as shelves, download volumes or chapters, and sync your reading to your MangaDex account.
---

# MangaDex

[MangaDex](https://mangadex.org) is a volunteer-run manga site without ads. Bookshelf can show its lists as shelves: what's popular, what's new this season, a tag, a search, or, once you sign in, the titles you follow and your reading lists. A volume or chapter you open downloads to the device and reads like any other book.

Bookshelf isn't affiliated with MangaDex and hosts nothing itself. Chapters are translated by fan groups (scanlation groups), credited on every chapter. What you read and download is your responsibility, under the copyright law where you live.

## Turn it on

**Bookshelf > Online tools > MangaDex > MangaDex shelves**. The first time, a short note explains where the manga comes from; tap **Turn on**. Bookshelf then offers to add a shelf of popular manga straight away.

<div class="walk" markdown>

<div markdown>

## Add a MangaDex shelf

Make a new shelf and choose **MangaDex** as its source. The page groups what you can show:

- **Browse**: **Popular**, **Popular this month**, **Latest updates**, **Recently added**, **Top rated**
- **Picked by MangaDex**: **Seasonal**, **Staff picks**, **Featured by supporters**
- **Find**: **Search ›**, **By tag ›** (tags to include and tags to leave out) and **A MangaDex list ›** (paste a list's link)
- **On this device**: **Downloaded**
- **Your MangaDex**, once you're signed in: **New for you**, **Followed**, and each reading status: **Reading**, **Plan to read**, **Completed**, **On hold**, **Re-reading**, **Dropped**

A new MangaDex shelf stands every title face out at one height, each title as a series box. Change any of that in the shelf editor like any other shelf.

</div>

!shot:device mangadex-add-shelf | A new shelf's MangaDex source.

</div>

<div class="walk flip" markdown>

!shot:device mangadex-shelf | A Seasonal manga shelf on Spines.

<div markdown>

## Browsing

Titles not on your device yet carry a cloud on their cover. A shelf of a long list keeps loading more as you go. **Tap a title** to open it: its volumes stand as books, and chapters that aren't in a volume yet stand on their own.

The magnifier on a MangaDex shelf searches MangaDex, or your own library. On any other shelf, the search offers **Search MangaDex** beside **Search my library**, and the results open on the shelf you're on.

**Long-press a title** for its details: the description, what it's tagged with, **Reading status…** and **Follow / unfollow** when you're signed in, and buttons for **More like this**, its related titles and its authors, each opening that list on the shelf.

**Long-press a volume or chapter** for Bookshelf's book popup: its description, tags, reading status and download buttons. Tap a tag there to open MangaDex's list for that tag.

</div>

</div>

<div class="shots" markdown>

!shot:device mangadex-volumes | A title opened: its volumes.

!shot:device mangadex-title | A title's details.

</div>

## Reading and downloading

**Tap a volume or chapter** that isn't on the device yet and Bookshelf asks: **Download and open**, **Download in the background**, or **Cancel**. While it downloads and opens, tap the progress window to stop it or to let it carry on in the background. Downloads are CBZ files, kept in a **MangaDex** folder in your home folder.

!shot:device mangadex-download | Download and open, in progress.

Manga in Japanese reading order are mirrored on the shelf (the spine on the right, facing out the other way) and open from the right. Manga translated to read left to right open as usual.

Once a chapter or volume is downloaded it stays on the device and works offline. A downloaded MangaDex book keeps a **MangaDex** tab in its book popup, next to **Edit**, with its title's details and downloads.

## Signing in

Signing in adds shelves of the titles you follow and your reading lists, and marks chapters read on MangaDex as you finish them. MangaDex lets apps sign in through a personal API client, made for your own account:

1. On mangadex.org, sign in and open **Settings > API Clients**.
2. Create a personal client (any name).
3. Copy its client id, and its secret (**Get Secret**).

Then **Bookshelf > Online tools > MangaDex > Sign in…** asks for the client id, the secret, your username and your password. If MangaDex refuses the sign-in, Bookshelf says why: MangaDex didn't accept your details, or the reason MangaDex gave.

!!! tip "Typing all that on an e-reader is slow"
    From a computer, put it in a text file called `mangadex.txt` in Bookshelf's settings folder (`koreader/settings/bookshelf/`), one per line:

    ```
    client_id = …
    client_secret = …
    username = …
    password = …
    ```

    The sign-in fills in from it, and those lines are taken out of the file once you're signed in.

The details are kept on the device so Bookshelf can sign in again by itself when MangaDex asks. **Sign out** forgets them.

With **Sync reading to MangaDex** on (the default), a title you download is added to your MangaDex library as Plan to read, and one you start reading as Reading, unless you gave it another status there; it's followed too. Changes made offline or before you signed in are sent later.

## Settings

**Bookshelf > Online tools > MangaDex**:

!shot:side mangadex-settings | Bookshelf > Online tools > MangaDex

**MangaDex shelves**
:   Turns MangaDex on or off. Default: off.

**Language: *language***
:   The language chapters are shown in. Default: English.

**Content: *level***
:   **Safe only**, **Safe and suggestive**, **Up to erotica (18+)** or **Everything, including mature (18+)**. The two 18+ levels ask you to type 18+. Default: Safe only.

**Show long-strip (webtoon) titles**
:   Long-strip titles are made for scrolling on a phone, so on an e-reader their pages come out tall and narrow. Default: off.

**Hide titles with nothing to read**
:   Many licensed titles on MangaDex only link to the publisher's site. Default: on.

**Hide titles that start part-way**
:   Leaves off titles whose early chapters were taken down, so what's left starts at chapter 74, say. Default: on.

**Whole volumes as one book**
:   Numbered volumes download as one book each, with their chapters in the table of contents. Off: every chapter is its own book. Default: on.

**Data saver (smaller pages)**
:   MangaDex's more compressed pages, about half the size, with little difference on e-ink. Default: on.

**Cover in the downloaded file**
:   Each whole volume you download gets its cover as its first page, so the file keeps its cover in other apps and after **Reset book data…**. A volume that already opens on its cover may show it twice. Applies to new downloads; single chapters are left as they are. Default: on.

**Download ahead: *N***
:   When you open a downloaded volume or chapter, also download the next ones in the background, so they're ready without Wi-Fi. Default: off.

**Download folder: *folder***
:   Where downloads go. Default: a **MangaDex** folder in your home folder.

**Sign in…** / **Signed in as *name***, **Sync reading to MangaDex**, **Clear MangaDex cache** (forgets fetched lists and covers; downloads stay) and **About MangaDex shelves**.

### For parents

A line `content = safe` in `mangadex.txt` (see [Signing in](#signing-in)) locks what every MangaDex shelf may show, and the **Content** row disappears from the menu. It also takes `suggestive`, `erotica` or `mature`. Bookshelf never changes that line, and it takes effect within a few seconds, without a restart.

## Start menu modules

Five [micro-modules](../customise/micro-modules.md#the-modules) bring MangaDex to the start menu or top panel: **Continue reading**, **New chapters**, **Downloads**, **Reading list** and **Discover**.
