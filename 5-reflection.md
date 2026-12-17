# Reflection: What AI Did Well and Where It Failed

**Name:** Sasithra A
**Course:** T.I.M.E. Generative AI Module

## What AI did well
- **Faster first drafts.** AI gave me working starting points quickly: an invoice extraction app, an email draft, a slide deck and the first version of my Messy Data Cleaning Assistant. I spent my time reviewing and improving instead of starting from a blank page.
- **Structured output.** When I asked for JSON, Groq returned cleaning rules, a city name mapping and a plain-language report that the app could use directly.
- **Understanding messy input.** AI correctly read different invoice and payment-email formats, and it mapped city variants such as Bombay to Mumbai and Bangalore to Bengaluru.
- **Clear explanations.** A clear role, context and format in the prompt gave well-organised answers, for example in my time management prompt test.

## Where AI failed
- **Good prompts did not always give better results.** In my score sheet, my improved prompt raised ChatGPT's relevance score from 4 to 5, but it lowered Gemini's from 5 to 3 and Claude's from 4 to 2. The same prompt behaves differently on each tool, so I have to test it.
- **Missing fields.** In the invoice app, the AI sometimes left out the client name or the payment amount. Code that expected every field to exist could crash.
- **Generic suggestions.** In my mini project, the first version of `rules.txt` produced some generic cleaning rules that were not backed by the data profile.
- **Cannot be trusted to edit data.** If the AI rewrites rows directly, it can guess or invent values. Values such as phone `12345` or an email without `@` cannot be fixed without guessing.

## What I changed because of it
- Used `.get()` and a `Not provided` default, so a missing value is recorded instead of crashing the app (2-ai-coding).
- Changed `prompts/rules.txt` so the AI suggests rules only for problems found in the pandas profile and never invents missing values. After the re-test the suggested rules matched the data (4-mini-project).
- Let pandas do all counting and cleaning. The AI only suggests, the user approves every rule, and every change is logged.
- Sent only small column samples to the AI, never the full file, and kept the API key out of GitHub.
- Tested edge cases (empty file, wrong columns, headers only, no approval) and recorded the results in `test-log.md`.

## My honest conclusion
AI is a very good assistant for drafting, explaining and suggesting, but it is not a reliable final authority. It can be wrong, incomplete or inconsistent across tools. The most important lesson from this module is: **AI suggests, I verify, and code or a human makes the final decision.** I now check names, dates, numbers and missing values in AI output before I use or submit it.