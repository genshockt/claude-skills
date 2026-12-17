---
name: "document-checker"
description: "Check any document (Word, Excel, PDF) for missing sections, blank fields, mismatched numbers, dates or revisions, conflicts with related documents, formatting errors, and AI-sounding writing. Fix obvious issues and list the rest. Use when asked to check, review, proof or QC a document. For a full audit that reports before changing anything, use the audit skill."
---

# Document checker

The user wants a document checked the way a careful coworker would before it goes out or gets signed. Fix what is clearly wrong. Anything that needs the user's judgment goes on a short list instead of being guessed at. A wrong "fix" in a controlled document (a part number, a spec, a rating) is worse than leaving it flagged, so only fix what has one obvious right answer.

## Step 1. Read the document and anything it relates to

- If the file is open in Word, Excel, or PowerPoint, ask the user to save and close it first, or make the fixes in the open program as tracked changes in Word. Never write over a file that's open.
- Otherwise work on a copy. Never change the user's original file.
- Read the whole document, including headers, footers, title block, revision history, tables and every sheet in a workbook.
- For .docx and .xlsx, load the docx or xlsx skill before reading or editing. For PDF, load the pdf skill.
- If the document refers to related documents (a PFMEA and its control plan, a process flow, an SOP and its work instruction, a drawing, a form) and the user gave them, read those too. If a related document is mentioned but not provided, note that on the list rather than asking up front.
- Figure out what kind of document it is and what a complete one of that kind contains. If the company has a template for it, like an SOP template, compare its sections against that.

## Step 2. Run the checks

### Missing or blank
- Required sections that are missing or empty for this kind of document.
- Blank fields, unfilled placeholders ([Name], TBD, XXX, INSERT), empty table cells that should have values.
- Missing approvals, signatures, effective date, owner, or revision entry.

### Numbers, dates and revisions agree
- Document number, revision level and date are the same everywhere they appear (title block, header, footer, revision history, file name).
- The latest revision history entry matches the current revision.
- Part numbers, drawing numbers, quantities, specs, tolerances and units are consistent everywhere they appear. Units are used consistently.
- Step and item numbering is in order with no gaps or duplicates.
- Math is correct. In PFMEAs, RPN = S x O x D, or the action priority matches the ratings. In spreadsheets, check that formulas point at the right cells and totals add up.
- Dates make sense (effective date not before the approval date, no future dates in history).

### Matches related documents
- PFMEA process steps match the process flow and the control plan, in the same order and with the same names.
- Every high-severity or special characteristic in the PFMEA has a control in the control plan.
- Control plan specs, gages, sample sizes and reaction plans match the SOP or work instruction.
- Cross-referenced document numbers and revisions are the current ones.

### Formatting
Make the document consistent with its own main style. Find what most of the document uses (the common body font and size, the usual heading style, the usual spacing) and bring the odd ones out in line with it. Don't restyle the whole document or apply a new look.
- **Fonts and sizes.** Body text, headings, table text, headers and footers each use one font, size and color throughout. Fix stray bold, italics, underline, highlight or color that isn't used on purpose, like text pasted in from another document.
- **Spacing and alignment.** Even spacing before and after paragraphs and between lines. Consistent indents and alignment. Remove double spaces, extra blank lines, manual line breaks or tabs used for spacing, and leftover blank pages.
- **Headings, numbering and lists.** Heading levels used in the right order and with the same style at each level. Section and step numbers in sequence with no gaps or repeats. One bullet and numbering style per list level. Lists that restart or continue numbering where they should.
- **Tables.** Same font, size, borders, shading and alignment across tables of the same kind. Header rows repeat across pages. Rows don't split across pages where that hurts reading. Columns wide enough that text isn't cut off or wrapped badly.
- **Page layout.** Same margins, orientation and headers and footers throughout. Page numbers correct and in sequence. No awkward page breaks, like a heading alone at the bottom of a page or a table split for no reason.
- **Excel.** Consistent fonts, number formats (decimals, dates, percent), column widths and alignment. Text not cut off in cells. Merged cells and borders consistent. Print area, page setup and repeat title rows set so it prints cleanly.

Formatting fixes count as obvious fixes. Put one on the list only when it's unclear which style is the intended one, for example when two styles are used about equally.

Fix one-off differences too, like one paragraph with slightly different spacing, one cell aligned a little differently, or one phrase half a point smaller.

### Writing
- Read the prose for AI-sounding writing. Remove stock AI phrases, dashes, semicolons and colons used as punctuation, filler and inflated wording. Labels, times and part numbers are fine.
- Fix typos, misspellings, wrong words, doubled words, grammar, and punctuation, including small slips like a missing comma, apostrophe, or period, or an extra space.
- Keep the user's technical terms and the document's existing style.

## Step 3. Fix the obvious, list the rest

Fix it yourself when there is one clear right answer. Examples include typos, a revision letter that disagrees with the revision history, RPN math, step numbering, a doc number typed wrong in one spot when it's right everywhere else, formatting that doesn't match the rest of the document, and AI-sounding wording.

Put it on the list when it needs the user. Examples include missing technical content, two values that disagree with no way to tell which is right, a rating that looks wrong but is a judgment call, a missing related document, or anything about specs, tolerances, safety or customer requirements.

How to make the fixes in each format.
- **Word.** Make text fixes as tracked changes so the user can accept or reject each one. Make formatting fixes with formatting tracking on too, so they show up in the review pane.
- **Excel.** Make the fix and add a cell comment saying what changed. Highlight cells you changed.
- **PDF.** PDFs can't be edited cleanly. Don't change the PDF. Put every issue on the list, including formatting problems, with the exact corrected wording, and offer to make a corrected Word version if the user wants one.

After fixing, look at the result the way the user will see it (render the pages or the print preview) to confirm the fixes look right and nothing shifted.

## Step 4. Report back

Send the corrected copy, then reply with two short parts.

**Fixed.** A brief list of what you changed, grouped if there are many of the same kind ("Fixed 6 typos", "Corrected RPN on rows 4, 9 and 12", "Matched 14 paragraphs to the body font and size").

**Needs your input.** A numbered list. For each item say where it is (section, step, row or page), what the problem is, and if possible the options or your best guess. Put the most important items first, meaning anything affecting specs, safety, customer requirements or approval.

If nothing needs input, say so plainly. Keep the whole reply short.