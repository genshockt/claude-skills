---
name: "project-plan"
description: "Plan a new tool, calculator, app, or website on one page before any code gets written, and keep that page current so work can be picked up on any computer. Use when the user wants to build, start, or make something new that runs on code, or add a big feature to something that exists, even if they don't ask for a plan or they want it quick and dirty. It first asks if it's just for them or for other people, and skips most of this when it's just for them. Also use when they say plan this out, what should we build first, or draw the flow, and when they come back to a project and ask where we left off or why something was done a certain way. Covers the problem, goals, what's left out, a simple flow, hand-worked answers to check the math against, build order, and decisions. Skip it for bug fixes, wording, and small changes. Use tool-design for how it looks and app-builder for data, cost, and launch."
---

# Project plan

Changing a plan takes a minute. Changing finished code can take a day. This skill gets the important decisions onto one page that the user approves before any code is written. The same page then says where things stand, so anyone can pick the work back up on another computer.

The plan is there to save time. If it's slowing down a small job, it's too long.

## 1. Ask who it's for

Before anything else on something new, ask this one question. Skip it if they already said.

> Is this a quick one just for you, or will other people use it?

**Just for them.** Build the quick version.
- No `PLAN.md`, no approval, and no list of questions. Say in a line or two what you're building and what you're assuming, then build it.
- Make it plain and readable. Skip the color picking, logo, drawing, dark switch, print view, phone check, version number, and launch checks, unless they ask for one.
- If it does math, still work one ordinary case by hand and one that should have no answer, and try both in the finished tool. Put the formula on the screen. They'll trust the number either way.
- Use only "Keep it small" and "Don't hide errors" from clean-code.
- Keys stay out of the code, and anything that costs money still gets a cap.
- Keep it on their computer or behind a login. Put "Quick version, not checked for others to use" at the top of the screen, so nobody mistakes it for a finished tool later.

**Other people.** Run the whole thing, starting with the size below. That means anyone besides them, like coworkers, service guys, customers, or the public, even if it's only one person. It also counts if it's just for them but the answer goes into a quote, a design, or anything a customer relies on. For that one, do the math steps in full and keep the rest quick.

**If a quick one gets shared later,** stop before it goes out and run the whole thing on it. Plan it from what's already there, prove the math, and then take the quick version label off. Watch for this when they ask to send it, put it online, or add a login.

## 2. Pick the size

This is for tools other people will use.

- **A fix or a small change.** No plan. If the project already has a `PLAN.md`, update the version and anything on it that's no longer true.
- **A tool with one screen.** A short page with where we left off, the problem, goals, what's left out, known answers if it does math, and the build order. Add the risky part if there is one. Later and Decisions go on when there's something to put in them.
- **More than one screen, or it has logins, saved data, or payments.** Fill in the full page. If it's really several projects, say so and plan the first one.

If you aren't sure, start with the short page.

## 3. Find out what's needed

Look through the project, files, and past work first. Then ask only what would change what gets built. Keep it to five questions at a time, each with the answer you'd pick and why, so the user can just say yes. Don't wait for the answers to write the page. Fill it in with your picks, mark each one as a guess, and send the questions with it.

**Get to the problem behind the request.** "We need a calculator" is an answer, not a problem. "Installers call us to size a pump because the chart is hard to read" is a problem. It might turn out that a better chart fixes it. Do a quick search for one that already exists, in the user's own files and online. If that or something simpler would do the job, say so before planning a build.

These change what gets built, so know them before the page is done.
- Which people use it, where they are, and what device they have. Ask if it has to work with no signal.
- How people get it, like a link, a file, or a page on the company website.
- Whose name and colors go on it.

## 4. Write the page

Copy `assets/PLAN.md` to the top folder of the project and fill it in. Keep it to about one page, not counting the known answer tables. Write it in plain words and short sentences.

- **Goals** are things you can check. "Easy to use" can't be checked. "An installer can size a pump in under a minute on a phone" can.
- **Left out** matters as much as the goals. It stops the project from growing without anyone deciding it should. Also say what the tool doesn't check that could hurt someone, break something, or cost money.
- **The flow** is the name of each screen, what people can do there, and where it takes them. Draw one when there's more than one screen or the path splits. Skip it for one screen. Walk through it with a real job before moving on, because missing steps show up there. Plain text and arrows are enough.
- **The risky part** is whatever could sink the project, like a formula nobody has confirmed or a service that might not connect. Try that first with quick code you'll throw away.
- **The way we're doing it** names the choice and what it beat, in a line or two. Skip it if there was only one sensible way.

Never put passwords, keys, or private customer information on the page. Do list each key and account the project needs under Where we left off, with what it's for and which site it comes from, so it can be set up on another computer. Write "None" if it needs none. If the project folder gets published as a website, make sure the page isn't published with it.

## 5. Work out the known answers first

Do this for anything that calculates, before writing the formula in code. A wrong answer looks just as good on the screen as a right one.

1. Write down each formula, where it came from, and the range it's good for. Do the same for every assumption and fixed number.
2. Work at least three cases, with one for every path through the math and every unit people can enter. Include an ordinary job, one at the edge of the range, and one where the right answer is that there isn't one, like a pump that can't keep up. Show the steps with units.
3. Get at least one from outside, like a past job, a published example, or a manufacturer's chart. Your own work isn't a second opinion on your own formula. If a couple of searches don't turn one up, ask the user for one.
4. Mark the math as one of these.
   - **Not confirmed** means no outside answer matches yet, or part of the math hasn't been covered by one.
   - **Formulas confirmed** means published answers match every part of the math.
   - **Confirmed on a real job** means it matched something that was measured.
5. Match your own answers to every digit the tool shows. Being off by a little still means something is wrong, like a typo in a formula. Outside answers can be off by about 1 percent, because charts are rounded. If one is off by more, find out why before going on. It's often a different pipe diameter or constant than the one the tool uses.
6. Write two or three rules that always have to hold, like twice the pipe is twice the friction, or zero flow has no friction. They work on any input, even where nobody knows the answer.

When the tool and a known answer don't match, find out which one is wrong. Never change the known answer just to make them agree.

## 6. Get a yes

Keep the message short. Give the questions and guesses first, then the goals, what's left out, the flow if there is one, and the build order. Link the page for the rest, and point out anything on it that worries you. Save and commit it as a draft if the project uses git. Don't write code until the user says yes. Quick throwaway code to test the risky part is fine before that.

After the yes, move each guess they accepted into Decisions.

If they say to just build it, fill in the short page with your best guesses, mark them as guesses, and start.

## 7. Build in this order

1. **The known answers as tests.** They should fail, because nothing is built yet. Keep the cases and rules in one file. For a web page, use the format in tool-design's `assets/starting-look.cases.json`, so its `check_tool.py` can type them into the real screen. Ones for later pieces can keep failing, as long as Where we left off says which.
2. **One piece that works start to finish.** Take the main job from input to answer. It needs the right colors, plain wording, clear errors, a version number, and the sources and status of any math. The drawing, dark and light switch, print view, and polish can wait for step 4. Then stop and let the user try it, unless they said to keep going.
3. **The rest, one small piece at a time.** Each piece works, gets the cleanup pass in clean-code, and gets its own commit before the next one starts.
4. **The looks.** Finish everything else in tool-design, and don't call the tool done until its check is done.

**Plan once, then adjust as you go.** Once the page is approved, build from it. Don't start the planning over for each piece, and don't let another skill do it either. Things nobody knew about will come up while building and testing, and the plan is supposed to change when they do. Reopen only the part that's affected.
- **A small surprise that doesn't change what the user gets.** Handle it, add a line to Decisions, and keep going.
- **Something that changes a goal, what's left out, a known answer or formula, the cost, or how long it'll take.** Stop that piece and tell the user what came up, what you'd do, and what it affects. After they pick, fix those lines on the page, add it to Decisions, and go on. Work that isn't affected can keep moving.
- **A good idea that can wait.** Put it under Later.
- **Something that means the whole approach won't work.** Say so right away, and plan again from what was learned.

## 8. Keep the page current

- **Starting work.** Read `PLAN.md` first, then check it against the code and recent commits. If they disagree, believe the code and fix the page. When the user asks where we left off, tell them what works, what's next, what you need from them, and whether it's all pushed.
- **Making a choice.** Add the date, what was picked, and why. If it gets reversed later, add a new line and leave the old one.
- **Stopping.** Rewrite Where we left off with how to open it, how to run the checks, the keys and accounts it needs, what works, what's half done, anything waiting on the user, and the very next step. Don't call something done if it hasn't been tested. Commit it with the work. If it hasn't been pushed, tell the user, because their other computers won't have it.

## With other skills

- **tool-design** for how screens look, and for checking the math after every change.
- **clean-code** while writing the code.
- **app-builder** for people's data, cost, launch, and new versions.
- **superpowers**, if it's installed. `PLAN.md` takes the place of its design document, so don't write both or ask for approval twice. On a big job, hand the approved page to its writing-plans skill for the detailed coding steps.
