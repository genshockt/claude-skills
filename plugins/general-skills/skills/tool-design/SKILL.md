---
name: "tool-design"
description: "Design rules for any tool, calculator, configurator, dashboard, form, or web app built for the user, so it looks simple, clean, modern, and a little futuristic, and doesn't look or read like AI made it. Use before writing the first screen of a new tool, and whenever changing how an existing one looks or works, even if the user only asks for a feature that adds a screen, panel, form, chart, or button, or changes a formula. Covers picking brand colors and fonts, or settling a color scheme first when there's no brand, and proving the math is right. To plan a new tool before coding, use project-plan first. For logins, data, payments, hosting, or launch, use app-builder with it. Load clean-code with it whenever the code changes. Not for spec sheets, Office documents, or slides."
---

# Tool design

The user wants tools that are simple, intuitive, clean, modern, and futuristic. Nobody should be able to tell AI helped make them. The people using them are engineers, installers, and shop staff with a job to finish.

AI-made screens look alike because every choice was a default. So make each choice for a reason that comes from this tool. If the same screen would work for a budgeting app after changing the words, it isn't designed yet.

**Borrow the idea, not the whole page.** When the user shares a design they like, work out why it looks good and use only the parts that help this tool. Look at what it left out too, like extra colors, boxes, or pictures, and why, because that's often what makes it work. Every big word, picture, and effect has to tell people something. If it's only there because the example had one, leave it out.

**Load clean-code too, before changing any code.** That goes for a new panel, a button, or a formula, not just a new tool. This skill covers what people see and whether the math is right. That one covers the code.

**Quick one just for the user.** When project-plan settles on the quick version, use only the plain words, clear errors, and labeled fields from this skill. Its own steps cover the math. Everything below is for tools other people will use.

## 1. Settle the colors first

Do this before building any real screen. Changing colors late means redoing the charts, states, and print views.

1. **Existing project.** Use the colors and fonts it already has.
2. **Known brand.** Look for a logo, website, or past document. Take the colors from it and show the user before going on. Write them into the project as a light block and a dark block with the same names, laid out like `assets/brands.css`, and use the names everywhere. Use the real logo file, never a redrawn one, and follow any brand rules that come with it.
3. **No brand.** Stop and pick with the user. The two sample schemes in `assets/brands.css` are a place to start. Make one small screen of the actual tool and show it in three schemes side by side that are clearly different from each other. Give a recommendation and the reason. Wait for the pick, then save it as named colors in the project so every later screen uses it.

Any scheme needs a background, surface, line, text, quiet text, one accent, and colors for good, warning, and bad. Keep the grays in one color family, all a little warm or all a little cool. Text needs a contrast of at least 4.5 to 1. Never use color alone to show a problem.

## 2. Plan the screen around the job

Answer these before any layout.
- What question did the person open this to answer? That answer is the biggest thing on the screen.
- What do they have in hand when they start? Ask for those things first, in the order they'd know them.
- What will they do with the result? Print it, copy it, send it, or change one number and look again.

Then keep it simple.
- **Open on the tool.** No welcome screen, intro banner, or tour.
- **One screen if it fits.** Inputs and results stay visible together, so people can see what a change does.
- **Start with working values.** Fill in sensible starting numbers so it shows a real result right away. People tend to leave what's already there, so mark each one as an example until they change it or say it's right. If any are left, say which ones before printing, copying, or sending, and mark the printout too.
- **The tool does the hard part.** It converts units, looks up values, and works out what it can from what it already has. Show what it worked out so people can check it.
- **Fill in what's already known.** Job name, customer, and units carry over, and nobody types the same thing twice. Show where the value came from, and let them change it.
- **Pick, don't remember.** Choose a model or size from a list that can be searched. Keep earlier choices in view when a later step depends on them.
- **Take what people naturally type.** "1,200", "1200", and "4 in" should all work. Show how it was read. If it could mean two things, ask. A phone's number keypad has no letters, so give feet and inches their own boxes, and make sure an example value left in one can't add to what they typed in the other.
- **Update as they type.** A Calculate button is only for slow work.
- **Show what's needed and tuck the rest away.** Rare settings go behind one plainly named control, one level down. When a hidden setting has been changed, say so on the main screen, since it still affects the answer.
- **Plain controls.** Use normal fields, lists, and buttons that look like what they are. Units sit next to the number. Every field has a label that stays visible. Text in a typing box is at least 16px, because an iPhone zooms the whole page on anything smaller.
- **Nothing hides until you hover.** A phone can't hover, so buttons like Edit and Delete always show.
- **Things that look alike work alike.** If one blue word is a link, they all are. Something people can type in never looks like a result.
- **Say what's wrong and how to fix it,** next to the field. "This is over the 6 GPM rating. Lower the flow." Wait until they leave the field, so nobody gets an error halfway through typing a number. Take it away as soon as it's fixed.
- **Confirm on the button itself.** After a save, the Save button changes to "Saved" with one small pulse. Only say it once the save really worked, and change it back when they edit something. If it failed, say so next to the button. A fast double click saves or sends it once.
- **Put the next button close by.** It sits near where they're already working, and it's big enough for a thumb. Keep Delete away from Save, and never make Delete the brightest button.
- **Undo beats "Are you sure?"** People click through warnings without reading them. If something can be brought back, do it right away and offer Undo. Ask first only when it's gone for good. Dim the rest of the screen for that question, and name the action on the button, like "Delete job" and not "Yes."
- **Nothing jumps.** Leave room for notes, errors, and loading results before they show up, so the screen doesn't move while someone is typing or about to tap.
- **Blank screens explain themselves.** Say whether nothing has been added yet, nothing matched, they don't have access, or it failed to load. Then give the next step.
- **Don't lose their work.** Save longer jobs as they go and reopen where they left off. If a job takes several steps, show what's left, like "2 of 4."
- **Printouts stand on their own.** Include the job name, the date, page numbers, and every number that went in, so someone can check it a year later.
- **End well.** The last step leaves a clear result they can print, save, or send. Find the most annoying step in the job and fix that one first.

**No tricks.** Don't push people into anything. That means no fake progress, fake deadlines, or fake low stock, no boxes already checked for consent or extra charges, and no button that makes saying no feel bad.

## 3. The starting look

New tools start from `assets/starting-look.html`. Open it before designing. This look was picked on purpose, so copy how it's put together and not its words or numbers. Its code is laid out the way clean-code asks, with the math, typing, drawing, and saving in their own parts, so keep it that way. An existing tool keeps the look it has unless the user asks to change it.
- **Near-black background,** tinted toward the brand. The brand color is the light, on the main answer and the live line.
- **The answer is the biggest thing.** No giant title or decoration competes with it.
- **Two sides.** A short heading and the inputs go on the left in about a third of the width. The answer goes on the right with its chart or drawing under it. Line everything up on 12 columns, with thin lines and open space in place of boxes.
- **One accent color,** only on the point that matters, like where the line meets the answer. A main button can use it too.
- **Two fonts.** The wide font (`--font-wide`) is for the answer and other key numbers. The brand's own font does everything else. No thin lettering at small sizes, because it disappears outside and on older screens.
- **Fonts come with the tool.** Copy the `assets/fonts` folder into the project and link its `fonts.css`, so they show up with no signal. If the tool gets sent as one file, make the copy to send with `scripts/embed_fonts.py`. Don't link to Google Fonts. To add a font, read the README in that folder first.
- **Part, model, and serial numbers use `--font-code`,** so nobody mixes up 0 and O. The brand fonts can't put a slash or dot in a zero, even with the browser setting for it. Measurements stay in the normal fonts.
- **Glow only on the main answer and the live line,** and only on the dark version. It's soft, and the number is easy to read without it.
- **Dark or light depends on where it's used.** Start on dark for a desk and on light for outside or a bright shop, and ask if you don't know. Always have the switch, and remember which one they picked. Always print dark text on white.
- **The Save button shows how to confirm.** Copy how it behaves if the tool saves anything, and leave it out if it doesn't.
- **On a phone,** the order is heading, answer, chart, then inputs. Only the answer stays in view. The chart scrolls away, so there's room to type with the keyboard open.

**Websites** use the same colors, lines, and fonts. Read `references/websites.md` before writing or designing one. It covers the facts, the headline, and product pictures.

## 4. What futuristic means here

Think of a good modern instrument. The futuristic feel comes from how fast the tool responds and how exact it is. Decoration doesn't add to it.
- **It responds right away.** Results, drawings, and charts move with the input. If something takes longer than about 400 ms, show right away that it's working.
- **It shows the real thing.** Draw the tank, pipe, pump curve, or layout to scale, and let it change with the numbers. This does the most to make a tool look like it belongs to one product.
- **The answer reads like a gauge.** Large number, small unit, and digits that don't shift as they change (`font-variant-numeric: tabular-nums`).
- **Thin, exact lines.** Fine rules, tick marks, and dimension lines, like a clean drawing.
- **Motion only explains a change.** About 150 to 250 ms, like a marker sliding to its new spot. Nothing moves on its own, and it respects the reduced motion setting.
- **The more often it's used, the less it moves.** An animation that's nice once gets annoying the 50th time that day. Typing and everyday clicks get none.
- **Open things in place.** When they tap a row for details, that row grows, so they don't lose their spot.

## 5. What gives AI away

Leave these out unless the brand already uses them on purpose.
- Purple or blue to purple gradients, gradient text, glows anywhere section 3 doesn't allow, blurred glass panels, background blobs
- Everything in a rounded card, cards inside cards, the same soft shadow on every box
- A row of three or four boxes with an icon, a big number, and a label
- A colored stripe down the left side of a box
- Small uppercase labels above headings, pill badges, "New" or "Powered by" tags
- Emoji or sparkle icons, an icon beside every heading, icons with no meaning
- Everything centered, everything the same size, big empty bands
- Dark mode with several neon colors. Near-black with one bright color is a common AI look too, and that's close to our starting look. What sets ours apart is a real drawing or chart of the job, so never leave that out.
- Giant words that don't say anything, and pictures that only fill space
- Headlines that sell, like "Streamline your workflow," or a subtitle that repeats the title
- Fake data, fake users, fake charts, or buttons that do nothing
- Things fading in on scroll, cards that lift on hover when they aren't clickable

Use spacing, alignment, and thin lines to group things before reaching for a box. Pick one corner radius, small, and keep it.

## 6. Words

Read every word the person can see before showing the user a screen, samples included. That means labels, help text, error messages, chart titles, and buttons. Use plain, literal words, short sentences, and no stock AI phrases or dashes used as punctuation.

Short help text is where AI wording slips in, because it gets clipped down to a label. Write it as a full sentence someone in the shop would say out loud.
- Clipped: "4 in pipe, less the lamp sleeve."
- Better: "This is the area inside the 4 in pipe minus the lamp sleeve."

Buttons say what happens, so use "Print report" instead of "Submit." Keep that text on one line, and shorten it if it doesn't fit. Use the same name for a thing everywhere. Leave out help text that only repeats the label.

## If it does math

A wrong answer looks just as good on the screen as a right one, so the math gets proven on its own.
- **Show the work.** Each formula, assumption, and fixed number has its source where it's used, one tap from the answer and on the printout.
- **Say what it's good for.** When an input goes outside the range the formula covers, say so next to the answer. Never show a normal-looking number for it. When a small change to an input would swing the answer a lot, like a pump barely keeping ahead of the water coming in, show the answer along with what it would be if the shakiest input were 10 percent worse.
- **Keep the formulas in one place,** apart from the screen code, with the units in the names, like `flow_gpm`. Each conversion is written once.
- **Check the known answers after every change to the code,** even one that only looks like layout. Section 5 of project-plan says how to work them out, how close they have to be, and what to do when one doesn't match. Do that first on an older tool that has none. `scripts/check_tool.py` tries them on the real screen with the internet off, along with blocked saving and damaged saves. Put the answers in a cases file like `assets/starting-look.cases.json` and keep it with the project.
- **Tell the user if a fix changes a result** people may have already used.
- **Round only what's shown.** The math keeps the full number. The numbers in the shown work still have to multiply out to the answer shown, so give them enough digits.
- **Say if it isn't confirmed.** Until outside answers match every part of the math, the tool and its printout say the results haven't been confirmed.

## 7. Check it by using it

Open it in a browser. Reading the code doesn't count.
1. Do the main job start to finish, then change one input and watch the result. If it does math, run `scripts/check_tool.py` to put each known answer in through the screen, because the formula can be right and the screen wrong. It fills in the boxes with code, so still type a few in yourself.
2. Use ugly, real information. Try the longest customer name you can believe, a missing one, an empty list, one item, and hundreds of rows. Numbers are never cut off, and shortened part numbers still show the part that's different.
3. Try an empty field, zero, a huge number, a wrong entry, and a number typed with a comma or a unit. Then print with a sample value still in place and see that it warns you. If it saves work, double click Save and make sure there's only one copy, then close it halfway and open it again. Then block the save and make sure it doesn't say "Saved."
4. Look at it at desktop size, at phone width (about 390), and zoomed in to 200%. The answer stays in view while inputs change, nothing is cut off or scrolls sideways, and chart text is still readable. Buttons are big enough for a thumb. Then have the user try it on a real phone, since a small window on a computer doesn't show the keyboard. The number keypad should come up, and typing shouldn't make the page zoom.
5. Go through it as three people. One is an installer in a hurry with one hand free, one is a new hire who doesn't know the terms, and one is an engineer who uses it all day.
6. Go through it with only the keyboard. The spot you're on is always easy to see.
7. Look at the dark and light versions, and the print view if people print it.
8. Go down the list in section 5 against a screenshot, and fix what's there. Then search the code for colors that aren't in the brand set.
9. Read every word on the screen out loud, including the error messages. Rewrite anything a person wouldn't say.
10. Hide the logo. Could you still tell what this tool is for, and that it belongs with the brand's other tools?

Then show the user a screenshot of the real screen and ask about anything you weren't sure of. Before other people get the tool, suggest a tryout. Someone who hasn't seen it gets a real job, like "size a pump for this house," and the user watches without helping. Wherever they get stuck is what to fix.

## 8. Learn from corrections

When the user changes or turns down something about a design, in any project, fix it there first. Then, if it would come up again on a different tool, suggest a rule in a sentence or two with the reason they gave. If they didn't give one, ask. Don't guess it.

Add it only after they say yes. Change an existing rule when one already covers it, so this file doesn't just get longer. If the skill is kept in a git repo, commit the change there. Skip anything that only fits one screen.

## On an existing tool

Don't restyle parts you weren't asked to touch. Point out what you'd change and let the user decide.
