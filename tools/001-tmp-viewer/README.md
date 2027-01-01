# Day 001 · tmp-viewer

**See what fills your disk, then look inside.**

| Full-text search lights up the map | One-line JSON, made readable |
|---|---|
| ![Searching 480 files](search.webp) | ![The viewer with a wrapped JSON file](viewer.webp) |

## The problem

My temporary folder kept filling up. Every disk usage tool could tell me *where* the space went, but none could tell me *what* those files were. And when I opened one, it was often a single line with thousands of characters that no editor wanted to show.

## What it does

- shows a folder as a map: every rectangle is a file, its area is the space it uses
- searches all files at once, and lets you watch the threads at work
- makes JSON, XML and HTML readable when it was squeezed into one line
- finds the largest files and real duplicates
- only reads: it cannot delete or change anything, and it has no network access

## What I learned

A search that finishes in 0.02 seconds is over before you notice it. Slowing down only the *lights*, not the search, turned a number into something people want to watch.

Linux, C++ and Qt, AGPL 3.0 or later · [Repository](https://github.com/capwe/tmp-viewer) · [Back to the calendar](../../calendar/01-january.md)
