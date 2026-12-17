# Launch check

Twenty-two checks, then a short section on getting found for anything the public has to find. Go in order. For each one, prove it, fix it, and write down what you saw.

## Privacy and legal

**1. Privacy policy matches the code**
Search the code, packages, and network traffic for every outside service. List what each one gets, why, and how long it's kept. Write the policy from that list and name every service, including the companies behind them. Link it where people sign up. It needs real contact details, so ask for them. Never copy another site's policy.

**2. Delete account really deletes**
Make a test account, add data and a file, and delete it from inside the app. Then look in every table, file storage, the login list, the device, and outside services. Nothing should be left except what the law says to keep, and the policy has to say what that is. Check that uploaded files are gone, not just the rows that point to them. App stores have their own deletion rules, so look up the current ones.

**3. Nobody can read someone else's data**
Log out and use only the public key from the app. Try to read, add, change, and delete in every table, file bucket, and function. Then make two test accounts and try to reach one from the other, including by changing an ID in the address or request. With Supabase, list every table in exposed schemas with row level security off, and every rule that is always true. Views can skip the rules, so check those too. Any hole blocks launch.

**4. No unused data**
List every field and permission, then find the screen or feature that uses each one. Remove the ones with no use from the form, the database, logs, and backups you control. Deleting live data can't be undone, so ask first.

**5. Children under 13**
If a child could use it, treat it like they do. No ads, no tracking, and no outside service collecting data for its own use. A parent gives real permission before anything about the child is saved, and can see and delete it later. The US law is COPPA. Look up which parent checks the FTC accepts now, since a simple emailed code only covers some uses. Have a lawyer review it.

**6. Cancelling is as easy as subscribing**
Subscribe with a test card, then cancel. It should be one click from the account page, with no call, email, or chat. Check in the payment provider that the subscription stopped and no later charge is scheduled. The price and renewal date show before they pay.

**7. No trackers before yes**
Open the site in a clean browser with the network panel open. Before any choice, nothing should go to Meta, Google Analytics, or another tracker, and no tracking cookies should be set. Check again after No and after Yes. Look inside packages too, since some report usage on their own.

**8. The name is free to use**
Do this before buying a domain. Search the USPTO register, plus the registers for other countries where it'll be sold. Try different spellings and names that sound alike, in related kinds of goods. Check app stores and a web search too. A clear search isn't a guarantee, so suggest a trademark lawyer before money goes into the name.

**9. No secret keys in the app, and AI spending is capped**
Build the real version and search the output files for keys, not just the source. Look at which folder gets published too, so database files, settings, and server code don't go online with the site. Search the code history as well. Move each secret to the server and have the user replace any that got out. Then set a hard cap at every AI provider, and limit use per person on the server.

If people use AI in the app, ask it something it can't know and check that it says so. Give it two questions it can't handle and see that it offers a person. Start something that costs money and see that it shows the price and waits.

**10. Licenses**
List every package, font, picture, icon, song, and pasted piece of code with its license. Look for ones that don't allow business use, need credit, or make you share your own code. Replace leftover template logos and icons. Check the license on the user's own code too, because an open one lets anyone reuse it.

## Cost and access

**11. A flood of traffic can't run up the hosting bill**
Even a plain landing page can cost a fortune if the host bills by the gigabyte and someone attacks it. Read the host's current billing page. Find out what happens at the limit, whether the site pauses or keeps charging, and whether automatic top-up is on. Choose pausing or a set cap unless the user wants it otherwise. Pausing can take down every site on the account, so keep important sites separate. Turn on attack protection, cache files, and shrink large pictures and videos.

**12. People with disabilities can use it**
Do the main job with only the keyboard. Run an accessibility checker such as axe on every page. Check alt text, labels, contrast, headings, and zoom at 200 percent. Try the main job with a screen reader if you can, and say so if you couldn't. Small companies get sued over this too. Don't add an overlay widget that claims to fix it, because it doesn't.

**13. No texts without written consent**
Find every place that sends a text. Check that each person agreed in writing to marketing texts first, and that the record is saved. Replies of STOP work right away. In the US the law is the TCPA, and it allows $500 for each text, or up to three times that if it was on purpose. Emails need a working unsubscribe link and a mailing address.

**14. Nothing can run forever**
Search for functions that call themselves, retries, scheduled jobs, webhooks, and database triggers. Follow each one and ask what stops it. Look for loops across services, like a function that saves a row that starts the same function. Every one needs a maximum count and time. Prove it by running a test with a limit of 2 or 3 and watching it stop.

**15. Caps stop the spending**
List every service with a card on file. For each one, write down the cap, whether it stops service or only sends an alert, and how late the numbers can be. Some providers offer real caps now and some only send alerts, so look it up each time. Where there's no real cap, use prepaid credit, a low quota, or a switch that turns the service off. Set an alert below the cap as well, so the first warning isn't an outage.

## Working right

**16. Terms page**
Needed when there are accounts, payments, or anything people post. It says what the service is, who can use it, what gets an account closed, how refunds work, and who to contact. Write it from what the app really does and never copy another site's. Link it at sign-up and at checkout. Have a lawyer read it before the app takes money.

**17. Everything is encrypted on the way**
Open the site with http in front and check that it moves to https by itself, on every domain and subdomain. Look for pages that load pictures or scripts over http. For a phone app, check that nothing is sent over plain http and that no setting allows it.

**18. The server checks what it's sent**
Skip the screen and send bad data straight to the server. Try empty fields, the wrong type, very long text, negative amounts, a changed price, and code in a text box. The server should refuse each one with a plain message that gives away nothing about how it works. Text people typed should show up as text and never run.

**19. Bots can't flood it**
Try sign-up, login, password reset, and the contact form many times in a row, against a test copy if there is one. Each should slow down or stop. Check that this happens on the server. Use a hidden field or a quiet bot check before a puzzle, since puzzles drive people away and can shut out people with disabilities.

**20. It loads fast**
Time it on a phone setting with a slow connection, not on the office network. For a website, run Lighthouse and look at the largest picture, the total size, and anything that jumps around while it loads. The main content should show in about 2.5 seconds. Size pictures to the space they fill and use a smaller file type like WebP. For a phone app, time it from tap to usable on an older phone.

If it has a database, fill a test copy with made-up records, as many as it could hold in a few years. A few thousand is a good start. Open the longest lists, search, and sort. Count the database calls for each screen. If the count goes up with the number of rows, fix that first.

**21. No dead ends**
Follow every link and press every button. Run a link checker on a website. Open an address that doesn't exist and check that it shows a page in the site's own style with a way back, and that it returns a real 404. In an app, turn the connection off and open each screen. It should say what's wrong and let them try again.

**22. Messages really arrive**
Send one through every contact form, quote form, sign-up, password reset, and receipt, using the live setup. Open the real inbox and see that it landed, and check the spam folder too. Use an address outside the company, since company mail can get through when others don't. A "thanks, we got it" screen isn't proof. Ask the user to confirm if you can't see the inbox, and mark it Needs you until they do.

## Getting found

Only for things the public has to find. Skip it for in-house tools, and keep those out of search. A private tool still needs a login, because hiding it from search doesn't lock it.

**Public website**
- Every page has its own title and description that say what's on that page.
- A shared link shows the right picture, title, and description. Test it with a link preview tool, not by reading the tags.
- The site has its own icon in the browser tab, not the one the template came with. In-house web apps should have this too.
- There's a sitemap that lists the real pages, and a robots.txt that points to it. Check that neither one, nor a leftover noindex tag from testing, is blocking the live site.
- Each page has one main thing for the visitor to do, and it's easy to spot.

**App store**
- The name, icon, description, and screenshots match what the app does today. Screenshots come from the real app.
- The privacy answers in the store match the privacy policy and check 1.
- There's a working support link, and a test login for the reviewer if the app needs one.
- Look up the store's current rules before submitting, because they change often.

**Analytics is a choice**
Don't add it just to finish the list. Ask whether the user will look at the numbers. If yes, check 7 applies.
