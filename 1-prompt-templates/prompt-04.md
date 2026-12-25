# Prompt 04: Explaining Code

**Task:** How can AI help beginners understand programming code?

## Weak prompt (before)

```text
Explain this code.
```

## Improved prompt (after) 

```text
ROLE: Act as a beginner-friendly Python programming teacher.

TASK: Explain the given Python code line by line.

CONTEXT: Beginners often find it difficult to understand programming syntax, variables, conditions, and loops. They need simple explanations to understand how a program works.

INSTRUCTIONS / CONSTRAINTS:
1. Explain each line of code in the correct order.
2. Describe the purpose of important keywords and variables.
3. Use simple English.
4. Give a small example wherever necessary.
5. Identify two possible bugs in the code, if present.
6. Explain how to fix the identified bugs.
7. Do not assume that the learner has advanced programming knowledge.

FORMAT / AUDIENCE / TONE:
Use simple English.
Explain the code step by step.
Use bullet points for important explanations.
Make it suitable for college students who are new to programming.
Use a supportive teaching tone.

CODE:
[Paste the Python code here]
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

The weak prompt does not specify the programming language or the learner's experience level.

It does not request a line-by-line explanation.

It does not ask for possible bugs or solutions.

## Change made

Added a Python teacher role.

Specified a beginner-level explanation.

Requested line-by-line descriptions and examples.

Added instructions to identify and explain possible bugs.

## Result after change

**Improved**

## Honest conclusion

The improved prompt provides a structured way to understand Python code. It can help beginners learn programming concepts and identify possible coding mistakes.
