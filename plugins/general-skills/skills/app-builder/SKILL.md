---
name: "app-builder"
description: "Rules for building apps and websites so they don't leak people's data, run up a surprise bill, or get the owner sued. Use when starting, building, or adding features to any website, landing page, web app, or phone app, above all one with logins, a database, user data, payments, ads, tracking, texts or emails, an AI feature, or hosting. Also use before launching, publishing, deploying, or submitting to an app store, when fixing a bug or putting out a new version of something people already use, and when the user asks if an app is safe, legal, or ready, or says they don't want to get sued or hacked. Covers privacy policy, account deletion, database access, kids, cancelling, trackers, trademarks, keys, spending caps, licenses, hosting bills, accessibility, text consent, runaway code, terms, bots, speed, broken links, getting found in search and app stores, version numbers, and going back to an old version. Plan new projects with project-plan first. Use tool-design with it for how the screens look."
---

# App builder

An app can get its owner sued or handed a huge bill before it has any users. Most of that comes from a few skipped steps that nobody notices, because the app looks finished without them. This skill puts those steps in while building and proves them before launch.

Use project-plan before starting something new, clean-code while writing the code, and tool-design for how screens look. Write every word people read in plain, short sentences.

**Quick one just for the user.** When project-plan settles on the quick version, only the keys and spending rules apply, plus a login if it goes online. Run the rest before anyone else gets it.

## 1. Find out what applies

Read the project first. Then ask the user only what the code can't answer.
- Who uses it, where are they, and could a child under 13 use it?
- What does it need to know about people, and who should be able to see it?
- Does it take money, send texts or emails, show ads, or track visits?
- Does it use a paid service, like hosting, a database, maps, or an AI provider?

Match the work to the answers. A calculator with no login and no tracking mostly needs accessibility, hosting, licenses, speed, and working links. Tell the user in a line or two which checks apply and which don't, then build.

## 2. Build it in from the start

These are much cheaper now than after launch.

**People's data**
- Collect only what a feature uses today. If nothing reads a field, don't add it. Be strictest with ID photos, selfies, location, birthdays, and anything about a child.
- Ask for a phone permission only when a feature needs it, at the moment it needs it.
- Build account deletion along with sign-up. It has to reach every table, uploaded file, login, and outside service.

**Database**
- Lock every table when it's created, in the same file that creates it. With Supabase that means turning on row level security and writing the rules, even if you think the project does it for you.
- Locked isn't enough if the rule lets everyone in. Each rule should say whose rows these are. Do the same for file storage, views, and database functions.
- Check permission on the server. Hiding a button doesn't protect anything.

**Keys**
- Anything sent to a browser or phone can be read by anyone. Secret keys stay on the server, and the app calls your server.
- Some keys are meant to be public, like the Supabase publishable or anon key. They're only safe when the database rules are right.
- Keep secrets out of the code and its history. If one was ever committed or shipped, it has to be replaced. Deleting it isn't enough.

**Spending**
- Every paid service gets a hard cap that stops it. An alert only sends an email while the bill keeps growing.
- Put a limit on every paid action, per user and per day, on the server.
- Code that calls itself, retries, follows links, or is set off by its own changes needs a fixed stopping point. Set a maximum depth, count, and time before running it once.
- Test paid loops with a tiny limit first.

**AI in the app**
- Say it's AI, and show where each answer came from so people can check it.
- When it isn't sure, it says so. It never guesses at a number, a rating, or a price.
- After it misses twice, offer a real person and pass along what was already said.
- Before it runs something that costs real money or can't be undone, show the price and what it will do, then wait for a yes. Trying again needs another yes.

**Speed**
- Get a list and its details in one trip to the database, or a few. Going back once for every row feels fine with 5 test jobs and crawls with 500. Load long lists a page at a time.
- Index the columns people search and sort by, the ones that link tables together, and the ones the access rules check. Leave the rest alone, because every index slows down saving a little.
- Keep a copy of things that rarely change, like menus and settings, and replace it when they do change. Never put one person's private information in a copy other people can get, and never show an old price.
- Pictures further down the page load as the person scrolls. The main picture at the top loads right away.
- A small change that's easy to undo, like a star or a checkbox, can show before the server answers. If it fails, switch it back and say so. Anything saved, sent, or paid waits for the server, because "Saved" has to mean it saved.
- If something is slow, time it first and fix the slowest part. Don't add any of this to a simple tool that's already quick.

**Everyone can use it**
- Everything works with only a keyboard, and the spot you're on is easy to see.
- Pictures that mean something have alt text that says what they show. Decorative ones have empty alt text.
- Real buttons, links, labels, and headings. Text contrast of at least 4.5 to 1. Aim for WCAG 2.2 level AA.

**Forms and traffic**
- The server checks everything it's sent, even if the screen already did. People can skip the screen and send whatever they want.
- Sign-up, login, password reset, and contact forms each get a limit on tries and some protection from bots.
- Everything goes over HTTPS, including what a phone app sends.

**Asking first**
- No Meta pixel, Google Analytics, or other tracker runs until the person says yes. Saying no is as easy as saying yes, and the app still works.
- No marketing texts without written consent. Use an unchecked box that names the company, says they'll get marketing texts, and isn't required to buy or sign up. Save the wording, time, and number. A phone number on a waitlist is not consent.
- Cancelling takes the same number of steps as subscribing, in the same place.

## 3. Prove it before launch

Read `references/launch-check.md` and go through all 22 checks before the app goes public, goes to a store, or gets its first outside user. If strangers need to find it, do the getting found section at the end too. Run it again after any change to data, payments, tracking, or paid services.

Reading the code isn't proof. Try to break in, press the delete button, send the form, and watch the network traffic.

Only test the user's own app. Use test accounts you made, and stop as soon as you've shown a hole exists. Never copy or show real people's data.

## 4. After people are using it

**New versions**
- Give each one, starting with the first and including small fixes, a number and date that people can see in the tool and on its printouts. When someone calls about a wrong number, that tells you which version made it.
- Once someone else has it, keep a short list of what changed, in words the people using it would understand. Put anything that changes a result at the top.
- Before it goes out, know how to put the old version back, and try it once. If the change touches saved data, make a backup and prove it restores. Old code may not be able to read new data.
- After it goes out, open the live one and do the main job.

**Bugs**
- Make it happen again before changing anything. A fix for a problem you haven't seen is a guess.
- Add a test that fails because of the bug, then fix it and watch the test pass. Keep the test so the bug can't come back quietly.
- Look for the same mistake in other places.
- If it gave out wrong results, find out since when and who might have used them. Tell the user right away, because someone may have to be called.

**Keeping an eye on it**
- The owner should find out it's broken before a customer calls. If it has a server, set up an alert for when it's down or throwing errors, and leave people's private information out of the error logs.
- Update the outside code it uses when there's a security fix, and run the tests after.

A small tool with no server only needs the version number, the list of changes, a way back, and the bug steps.

## 5. Who does what

Fix things in the code yourself, with a backup or commit first. Ask before anything that changes a live database, deletes data, spends money, publishes, or emails people. If it costs money, give the price when you ask.

The user has to do these. Give one step at a time, with the exact page and button.
- Set spending caps and billing settings
- Replace keys
- Give the contact details for the privacy policy
- Buy a domain or file a trademark

You aren't a lawyer, and the laws here change and vary by state and country. Look up the current rule before quoting one. Say when a lawyer should look, which always includes apps for children, health or money data, and anything that already went wrong.

## 6. Report

Give one table with all 22 checks, plus getting found if it applies. Use these results.
- **Pass** and how you proved it
- **Fixed** and what changed
- **Fails** and what's wrong, when the user asked for a check only
- **Needs you** and the one thing to do
- **Not tested** and why
- **Doesn't apply** and why

Put anything that blocks launch at the top, in plain words. Never mark Pass from reading the code alone when it could have been tried. If a check only ran against a pretend service, say so.
