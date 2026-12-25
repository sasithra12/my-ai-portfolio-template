# Prompt 03: Summarizing Study Notes

**Task:** How can AI help students summarize their study materials?

## Weak prompt (before)

```text
Summarise this.
```

## Improved prompt (after)
```text
ROLE: Act as a study assistant.

TASK: Summarize the given study material into five clear bullet points.

CONTEXT: College students often need to revise lengthy notes quickly before exams. They need short summaries that cover the important information.

INSTRUCTIONS / CONSTRAINTS:
1. Read the given text carefully.
2. Identify the five most important points.
3. Write exactly five bullet points.
4. Keep each bullet point under 15 words.
5. Do not change the original meaning.
6. Avoid adding information that is not present in the given text.

FORMAT / AUDIENCE / TONE:
Use simple English.
Make the summary suitable for college students.
Use clear and easy-to-understand bullet points.
Add one key takeaway at the end.

TEXT:
[Paste the study material here]
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---:|---:|---:|---:|
| ChatGPT | before | 3 | 3 | 3 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 3 | 3 | 3 | 3 |
| Gemini | after | 5 | 5 | 5 | 4 |
| Claude | before | 3 | 3 | 4 | 3 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 3 | 4 | 3 | 3 |
| Copilot | after | 5 | 5 | 5 | 5 |

## Failure observed

The weak prompt does not specify how long the summary should be.

It does not identify the target audience.

It does not explain how the important information should be presented.

## Change made

Added a study assistant role.

Specified exactly five bullet points.

Set a word limit for each point.

Added instructions to preserve the original meaning and include a key takeaway.

## Result after change

**Improved**

## Honest conclusion

The improved prompt gives clear instructions for summarizing study materials. It can help students revise important points in a shorter and more organized format.
