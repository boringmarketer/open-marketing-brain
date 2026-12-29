![A pink clay brain in a jar labelled Marketing Brain, sitting in an open file drawer](.github/brain.jpg)

# Open Marketing Brain

An open source folder that any AI can run your marketing from. It has your goal, everything you've tried, and what worked.

Every time you do marketing with an AI, it reads the folder first. It writes down what you did and why. A small piece of code checks if it worked. The next AI starts from there, whether that's Claude, ChatGPT or whatever comes out next month.

[Watch me set one up in 16 minutes](https://www.youtube.com/watch?v=azCr5vISa5Y).

Want the setup sent to you? [Put in your email here](https://boringmarketing.com/brain?utm_source=github&utm_medium=social&utm_campaign=marketing-brain&utm_content=readme).

## Set it up

Send this to your agent, with your own website:

> Set up my marketing brain from this link. github.com/boringmarketer/open-marketing-brain My website is [your website].

Three steps:

1. **Open an empty folder in your AI.** In the Claude app on your computer, that's Code. In the ChatGPT app, that's Codex. Both need a paid plan. You won't write any code.
2. **Send the message.** It puts the files in your folder, reads your website, and tells you what a customer can't find on there. Then it asks for one goal, with a number and a date. You'll click Allow a few times. It should only be making files in the folder you picked.
3. **Connect one tool.** Pick the one that has the number you want to grow. It only needs to read it. Then ask: "What should we do next? Pick one, and tell me why."

Everything else can wait: more tools, your team, or running it as a database.

[T3 Code](https://t3.codes) is a free app that runs Claude and Codex side by side, if you want both on the same folder.

## The five parts

<img src=".github/five-parts.jpg" width="380" align="right" alt="A file cabinet with five drawers: Knowledge, Memory, Goal, Judge and Tools">

**Knowledge** is what's true about your business. What you sell, who buys it and how you talk. It's in `brand/`.

**Memory** is what you tried, why, and what it did. It's in `log.csv` and `brain/lessons.md`.

**Goal** is one number and a date. It's in `goals.csv`.

**Judge** decides what worked. It's a small program, so the AI never grades its own work. It's in `brain/check.py`.

**Tools** go and get your numbers. `CONNECT.md` tells your AI how.

<br clear="right">

## Then just do your marketing

Ask for what you need, the way you normally would:

- Write a short email to my newsletter about our new service.
- Which of our ads are bringing in customers? Write me three more like those.
- What are people searching on Google that we don't have a page for?
- What's going out this week, and why are we doing it?
- What should we do next? Look at our goals, the backlog, and what's worked so far. Pick one, and tell me why.

You don't have to tell it to log anything, or remind it what worked.

## How it works

1. **It reads the brain first.** Your goals, your business, your customers' words, what you've tried and what worked.
2. **It makes the thing.** A second agent tries to find what's wrong with it.
3. **You say yes.** Nothing gets sent, posted or paid for until you do.
4. **It writes it down.** What went out, why, and what should happen.
5. **The judge checks it.** The judge is code, not AI. It asks how often your numbers move that much on their own.
6. **It becomes a lesson.** Once is a maybe. Twice, and you can count on it.

## What's inside

| File | What it's for |
|---|---|
| `goals.csv` | What you're trying to get to, by when, and the number that proves it |
| `log.csv` | Everything you've put out, why, and what it should do |
| `brain/lessons.md` | What worked, what might, and what stopped working |
| `backlog.csv` | Ideas for later |
| `numbers/` | Your ads, searches, posts, and the one number that means you got a customer |
| `brand/` | Your business, your customers' words, how you sound, your rules |
| `jobs/` | How to do ads, Google, posts, emails, and the Monday check |
| `brain/check.py` | The judge. The code that decides if something worked |
| `AGENTS.md` | The rules every AI follows |
| `CONNECT.md` | How the agent gets your numbers by itself |
| `GROW.md` | How to turn this into a database with its own MCP, when a folder isn't enough |
| `everywhere.py` | Turns the brain on for every AI on your computer, and off again |

It's all plain text, so it works with whatever AI you use next.

## Getting your numbers

The agent goes and gets them. It can use [treg](https://treg.to) for ads, Google, competitors and your own connected accounts, [Zernio](https://zernio.com) for social posts, your own tools through their API, or your browser when there's no other way. treg and Zernio are paid past their free amounts. You don't have to use either one.

## Using it with a team

Tell your agent to put your brain in a private GitHub repo. Everybody on the team copies that one, and all of their AIs read and write the same brain, with a name on every change.

## What the judge can and can't do

It compares the days after a change with the days before it, and asks how often an ordinary stretch gets that good by itself. For a 14 day change it needs about 101 days of numbers from before.

- In our tests on made-up shops, it called something real when nothing had happened about 1 time in 20. That's why a lesson has to work twice.
- It misses things. With eight calls a day, it caught a 60% jump more than 9 times in 10, but a 30% jump only about 6 times in 10.
- It can't rule out the weather, a holiday or a news story.
- Bad numbers fool it. A day that's missing has to stay blank. If it turns into a zero, the answers will be wrong.

It needs Python 3 and nothing else.

## Keep out of it

Passwords, keys, and your customers' names, phone numbers and emails.

## License

MIT. Use it, change it, sell what you make with it.
