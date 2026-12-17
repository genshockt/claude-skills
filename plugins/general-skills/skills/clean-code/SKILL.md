---
name: "clean-code"
description: "How to write code that runs fast, stays small, and can still be understood a year later. Use whenever writing or changing code in any project, like a tool, calculator, website, app, spreadsheet macro, or script, even for a small feature. Also use when the user says it's slow, laggy, freezing, bloated, or messy, asks to clean up, simplify, or speed up code, asks whether to add a library, or wants to know if the code or its tests are any good. Covers building only what's needed, reusing what's there, outside libraries and page size, loops, lists, and screen updates, timing before fixing, errors that get hidden, folders, file names, what goes in git, tests, names, comments, and a cleanup pass before it's called done. Use project-plan first for something new, tool-design for looks, and app-builder for databases, people's data, and launch. Not for finding what's wrong in a document or a drawing."
---

# Clean code

Fast, smooth, and lean mostly come from doing less work. When a clever way and a plain way both do the job, use the plain one. You already know most of how to write good code, so this covers only what gets skipped and what this user has decided.

**Quick one just for the user.** When project-plan settles on the quick version, use only "Don't hide errors" and "Keep it small." Everything else is for tools other people will use. If you're changing code that already exists and nobody has said which it is, treat it as one other people use.

## Keep it small

- **Build what's needed today.** No settings nobody asked for, and no code for a job that might come up later.
- **Outside code comes last.** Check its size, when it was last updated, and its license, then say why it's worth it. A big chart library can be 1,300 KB to download when a drawn chart takes a few. If one function is all you need, write it.
- **Formulas, prices, and unit conversions never get a second copy.** Find the one the project has and use it.
- **Give fixed numbers a name,** with the units and where they came from.
- **Mark a shortcut.** When the simple way only works up to a point, leave a comment with the limit and when to replace it, like "fine up to 500 rows, use a lookup table past that."

## Keep the screen smooth

The person should see something change within 200 ms of a tap or a key, on a phone and not just on this computer.

- Update the number they're looking at first. Saving and history come after.
- Build a whole list or drawing, then put it in once. Past a few thousand rows, show only the ones people can see.
- Lists, history, and saved copies get a maximum, or they slow down a little every month.

## Don't hide errors

- **Don't fill in a missing number.** A blank flow rate isn't zero, and a total with a piece missing isn't a total. Show that there's no answer and say which piece is missing.
- **Old code that already hides an error** gets reported before it gets changed, if fixing it would change a result. Say what it hides and what it could cost, like a quote that drops a part it can't find. Then ask.

## Keep the files in order

- **Fit the folders to the size.** A tool with one screen can be one file. A small tool groups files by type, like `js/`, `css/`, and `tests/`. Once it has several separate parts, give each part its own folder with its code and tests together. Don't make folders before there's something to put in them.
- **Keep code near where it's used.** A helper that one file uses stays in that file. No catch-all `utils` file.
- **Split a file when it does more than one job,** not at a line count. Past about 500 lines, check whether it does. The math stays in its own file, apart from the screen.
- **Name new files in lowercase with dashes,** like `pipe-velocity.js`, with no spaces, so the name says what's inside. In a project that already has its own style, like `PumpCurve.js`, match that instead. Files from somewhere else, like fonts, keep their own names.
- **Write the `.gitignore` when the project starts.** Keys, files a program makes, settings for one computer, files over about 50 MB, and files that can't be shared, like vendor PDFs, stay out. Check `git status` before each commit for anything that slipped in.
- **Experiments go outside the project,** or in a folder git ignores.
- **Leave existing projects laid out the way they are.** Moving or renaming files can break links and the live site, so only do it when the user asks.

## Leave a check behind

Before cleaning up or speeding up code that has no tests, record what it gives for a range of inputs, including the odd ones. Make sure it gives the same after. **Save that check in the project as a test** so the next change can use it. A check you ran once and threw away doesn't help anybody next time.

- Known answers for math come from section 5 of project-plan. Tool-design's `scripts/check_tool.py` checks the screen.
- Break the code on purpose in a few places and make sure a test fails each time. Do it on a copy, or with `check_tool.py --break`, so the bug can't get left in.
- When a test fails, find out which side is wrong before changing either one.

## Before it's done

1. Read every changed line and take out what isn't used.
2. Keep cleanup in its own commit, apart from changes to what it does. When the job is to speed something up and add to it, do the speed first, prove the answers match, and then add the new part.
3. Don't clean up parts nobody asked about. Point them out instead.
4. Try it with the most data it would really see, then open it and use it.

## Tell the user

Keep it to a few lines in plain words. Say what changed, how you know it still gives the same answers, the before and after times if speed was the point, and anything left that worries you. Never call something faster without timing it.
