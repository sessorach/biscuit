Now build them. You've got the rulebook in front of you, so use it: `07-making-a-character.md` has the steps, and the Aspects, Knacks, Skills and Items pages have the details. You're still the player you said you were, so build the way they would. You don't have to follow the quick version.

When you're happy, write two files.

1. `FOLDER/characters/NAME-sheet.md`: the sheet you'd want in front of you, with what each thing cost.
2. `FOLDER/characters/NAME.json`, in exactly this shape, so the table can read it:

```
{"name": "Browndog", "pronoun": "she",
 "about": "Two or three sentences: who they are, what they want, what bothers them.",
 "skills": {"Strength": 5, "Grit": 3},
 "aspects": {"Heroism": 2, "Flourish": 1},
 "aspect_notes": {"Heroism": "anything you chose for it, one thing that counts and one that doesn't"},
 "knacks": {"Signature Move": "anything you chose for it"},
 "items": ["A very long rope: what it does for you"]}
```

Use the rulebook's own names for Skills, Aspects and Knacks. Use `cat > file <<'END'` to write them.

Then your last message is a short review, under 200 words:

1. What you built and what you'd buy next.
2. What you liked about making them, and what you didn't.
3. Every rule you weren't sure about, which page it's on, and what you decided it meant.
4. Anything you wanted and couldn't have.
5. Questions for the GM.
