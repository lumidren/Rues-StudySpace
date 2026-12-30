# Rues Space

Live: https://lumidren.github.io/Rues-StudySpace/

A calm, light-pink study space for the Entrepreneurship & Innovation final.

## What's inside (`entrepreneurship/`)

- **Three topics**: Marketing and Sales Strategies, Financing the Venture, Crafting a Business Plan.
  143 true/false and 143 multiple choice questions that mark themselves. False statements come with
  a one-line correction. Progress is saved in the browser, and mistakes can be retried on their own.
- **Mock exam**: random questions by topic, type and length, marked only when handed in.
- **Case studies**: five scenarios with room to write an answer before opening the suggested one.
- **Night mode**: follows the device, or use the moon button; the choice is remembered.

## Building

The pages are generated from `tools/question_bank/` (Python standard library only):

```
python tools/question_bank/build.py
```

- `bank.json`: questions and answers
- `corrections.py`: why each False statement is false
- `cases.py`: case studies

The build stops if a question has a missing answer, repeated options, or a False statement without
a correction.

Designed & crafted by lumidren.
