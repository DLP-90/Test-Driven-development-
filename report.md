# My view on clean code: *Test driven development*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Darius Perescu*
- **Email:** *darius.perescu0096@stud.hkr.se*
- **Education program:** *Datasystemutvecklingsprogrammet - TGDU4*
- **Group in Assignment 2:** *Group 4, https://github.com/mimoza844/Yatzy-assignment-2?utm_source=chatgpt.com*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I think naming is an important part of clean code because it makes the code easier to read and understand. Readability can also be improved by using features such as lambda expressions. However, lambdas are still a relatively new concept to me. As I become more comfortable using them, I believe they will help me write more readable code.

Another important aspect of clean code, besides readability, is testability. Code should be structured in a way that makes it easy to test. This makes it easier to identify bugs and reduces the risk of errors going unnoticed.


## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did

During the first exercises, I became familiar with several tools used in the project. I used `uv` to manage the Python environment and dependencies, and `poe` to run predefined project tasks such as testing, checking code quality and measuring complexity.

I also used `pytest` to run tests, `ruff` to check code style and formatting, and `git` to manage changes and synchronize my work with the remote repository.

In addition, I practised writing Markdown documentation and creating diagrams using Mermaid in VS Code.
### An open question
How can I improve the readability and testability of my code, and what programming practices can help me achieve this?

### What I think now

I think testability can be improved through functional programming. Pure functions always produce the same output when given the same input, which makes them easier to test and more predictable.

I also believe functional programming can improve readability because it tends to result in shorter and more structured code. Lambda expressions can contribute to this as well, since they allow certain operations to be written with less code. I expect them to become an important part of how I write readable code as I gain more experience with them.

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
A super fun and educational exercise. I tried to solve all the tests by myself before checking the solutions, and in many cases I was actually able to solve them or at least come very close.

However, the tests in point 11 were quite challenging, and without the actual solutions, I probably would not have been able to solve some of them on my own.

I learned a lot, both about how to write tests and about how to structure them properly. The goal when writing tests should be to test one specific behaviour at a time and to structure tests according to Arrange, Act and Assert. Tests should also be easy to read and understand.

I also learned how fixtures and parametrization can make testing more efficient by reducing repetitive code. Fixtures allow us to reuse common setup code, while parametrization makes it possible to test several scenarios using the same test function.

However, I realised that these techniques should be used with consideration. Sometimes combining several test scenarios makes the code shorter, but it can also make individual tests harder to understand. Readability should always be a priority.


### An open question

How should I approach constructing tests in order to identify as many potential bugs as possible?

### What I think now
I think that in order to construct relevant tests, one must first have a good understanding of what the program is actually supposed to do and how it is constructed.

I have struggled a little with this since I am not used to object-oriented programming in Python. However, as my skills continue to develop, it becomes easier to understand how programs are structured, which in turn makes it easier to spot irregularities directly in the code.

I definitely see the benefits of testing, but I also see the danger of relying solely on tests. Not all bugs are necessarily caught by tests, as this exercise clearly demonstrated when it comes to code coverage. Even 100% coverage does not guarantee that all possible bugs have been identified. Some behaviours are difficult to identify without testing very specific conditions.

In other words, even when a program appears to be bug-free, there might still be hidden issues hiding beneath the surface. This is something we should always keep in mind during the testing phase to avoid problems further down the line.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
After completing this exercise, I have a better understanding of what TDD is and how it works in practice. It is definitely a different way of programming compared to what I am used to.

One of the biggest challenges was working with an existing codebase. In the previous exercise, we were also given an existing implementation of the Pig game, but the main focus was writing tests for functionality that was already there. This time, I also had to add new functionality to make the tests pass. This meant that I first had to understand the existing code and then figure out how my new code should fit into it.

I am not sure if TDD is something I will use in the future, but I can definitely see its benefits. I particularly liked how organised the process was and how it encouraged me to focus on one thing at a time. Writing the tests first also gave me a clear idea of what the code needed to accomplish.

However, I am not completely convinced that this method always leads to the best possible code. Just because the code passes the tests does not necessarily mean that it is the best solution.

Another thing I found interesting was the commit process. Committing after each Red, Green and Refactor step resulted in a very detailed history. On one hand, this makes it easier to follow the development process and see exactly what changed at each stage. On the other hand, having 30 commits from one developer and another 30 from someone else could make the history unnecessarily time-consuming to go through.

If I were to use TDD in my everyday work, I would probably follow the same Red, Green and Refactor steps but make fewer commits by grouping some of the smaller changes together.

I am also a big fan of docstrings, type hints and comments in general. One should never underestimate the importance of readability, since good documentation can make even complicated code much easier to understand.

### An open question
Is it more advantageous to commit after every small change during TDD, or is it better to group several related changes into fewer commits?

### What I think now
I think TDD is an interesting approach that I might use in the future. I particularly like the Red, Green and Refactor process and would definitely keep following those steps. However, I would most likely not commit after every small step, but instead group related changes into fewer commits. I think this would make the commit history easier to follow and less time-consuming to review, especially when several developers are working on the same project.

### Which Strategy is best?

At the end of the exercise, I was asked to investigate which strategy worked best for the computer player. I experimented with multiple limits, both above and below 20 and 25, and found that 25 performed better than all the other limits I tested.

To investigate this further, I ran 100 tournaments with 1,000 games each, comparing limits 20 and 25. In these tests, 25 won every time.

My conclusion is that a limit of 25 was the better strategy in my experiments, especially when playing a larger number of games. However, the outcome could be quite different when playing fewer games due to randomness, so that does not necessarily mean 25 will always be the better choice.


## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
