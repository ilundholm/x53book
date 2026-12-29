# Why It Works: Mathematics for Elementary Teachers

An open, interactive textbook for future elementary teachers, by Ian Lundholm.

**Read it here: https://ilundholm.github.io/x53book/**

The book has 15 chapters and 71 sections. Chapters 1 to 7 cover numbers and operations (MATH 153), and Chapters 8 to 15 cover number theory, algebra, data, chance and geometry (MATH 253). Each section starts with something to play with, then explains why it works, looks at how children think about it, and ends with practice.

A few places to start:

- [Fair or Not?](https://ilundholm.github.io/x53book/sec-fair-or-not.html) (chance)
- [The Rope Trick](https://ilundholm.github.io/x53book/sec-the-rope-trick.html) (adding fractions)
- [Is a Square a Rectangle?](https://ilundholm.github.io/x53book/sec-is-a-square-a-rectangle.html) (shapes)
- [For Instructors](https://ilundholm.github.io/x53book/appendix-instructors.html) (how to launch each section)

## This is a working draft

It hasn't been fully proofread or tried with students yet, so expect mistakes. If you find one, please [open an issue](https://github.com/ilundholm/x53book/issues).

## How AI was used

The author planned the book with Claude, an AI system made by Anthropic, and Claude wrote the first draft of the text, the problems, the pictures and the interactives. Computer programs rechecked the answers wherever that was possible, and a separate AI pass worked every problem without seeing the key. The author is responsible for what's here. [Sources and Thanks](https://ilundholm.github.io/x53book/appendix-sources.html) credits the people and places whose ideas the book builds on.

## License

The plan is to release the book under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Until that's final, please ask before reusing it.

## What's in this repository

- `source/`: the text, in [PreTeXt](https://pretextbook.org)
- `assets/`: the pictures, the interactives and the page styles
- `checks/`: programs that recompute the answers and test every page
- `build.py`: builds the website (`python build.py`); it needs PreTeXt 2.59 and Node, and their locations are set near the top of the file
- The `gh-pages` branch holds the built website.

Praxis is a registered trademark of ETS. This book is not endorsed or approved by ETS, and its practice questions are original.
