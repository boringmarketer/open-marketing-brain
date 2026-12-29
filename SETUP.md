# Setup, for the agent
The owner sent you a link to this repo and asked you to set up their marketing brain. Do the work yourself. Keep what you say short and plain. Never send them off to download or open files. Go in this order, and finish one step before you start the next.

Before you start, tell them in one line: "You'll see a few Allow boxes. Each one should be about making files in this folder."

## 1. Copy it
- If the folder you're working in is empty, put the brain there: `git clone https://github.com/boringmarketer/open-marketing-brain .` If it isn't empty, use `~/marketing-brain`. If a brain is already there, stop and ask before you touch it.
- No git on this computer? Get https://github.com/boringmarketer/open-marketing-brain/archive/refs/heads/main.zip, unpack it into the folder, and skip the next line.
- Run `git remote rename origin updates`, so this copy is theirs and nothing of theirs can be pushed to the public repo.
- Run `python3 --version`. The judge needs it. If it's missing, say so in one line and help them install it. On a Mac, `xcode-select --install` brings both git and Python.
- Read `AGENTS.md`. Those are the rules from here on.

## 2. Read their website
- Read the main pages, not only the home page. If they didn't give you a website, ask for it.
- Tell them in a few short lines what they sell, who buys it, and why people pick them. Then say plainly what a buyer would look for and can't find. That's the first thing to go fix, before anything is connected.
- Fill in `brand/`. That's the knowledge base. If something isn't known, write "not known yet".

## 3. Ask a few questions, and one goal
- Ask what the website can't tell you, one question at a time, five at most: what makes the most money, what customers say in their own words, what the business should never say or promise, what they already tried and how it went.
- Then ask for one goal, with a number and a date. "More customers" isn't a goal yet. "30 booked calls a month by the end of March" is. Put it in `goals.csv`. If they don't know where they are today, step 4 gets it.

## 4. Connect one tool
- Pick the one that has the number in their goal. Booked calls are in the calendar. Subscribers are in the email platform. Orders are in the store.
- In the Claude app, it's the plus sign next to where they type, then Connectors. In any other app, look up that app's current steps first. Don't guess. If their tool isn't listed, follow `CONNECT.md`.
- Only ask for permission to read. It never needs to send or change anything.
- Get that number for every day of the past year, and save it in `numbers/daily.csv`. The judge learns from it what an ordinary month looks like. It needs about four months at the least.
- Read one number back to them and ask if it matches what the tool shows.

## 5. Answer the first real question
- Answer "What should we do next? Pick one, and tell me why" by the steps in `AGENTS.md`. Look for the best stretch in their year of numbers. If you can't tell why it happened, say so, and ask what they did those days.
- When they say yes to something, write it in `log.csv` before you make it.

## 6. Every Monday
- Offer to do this every Monday at 8: check the numbers, say what worked, and say what to do next. The steps are in `jobs/monday.md`. Use this app's own schedule.
- Tell them two things: the computer has to be awake with the app open, and they should run it once now and allow what it asks for, so it doesn't sit there waiting on Monday.

## Later, when they ask for more
Say what a tool costs before they sign up for it. They can skip any of this.
- **More numbers:** treg gives you Google searches, competitors' ads and most marketing data with one sign in. Follow https://treg.to/llms.txt. Zernio posts for them, and brings back how every post did. Follow https://docs.zernio.com/mcp/setup.md, or add it to treg as a custom tool.
- **The brain in every folder:** `python3 everywhere.py --business "NAME" --check` shows which files it would change so that every AI on this computer reads the brain first. Tell the owner in one line, and run it without `--check` once they say yes. `--remove` takes it back out.
- **A team:** ask first. Then put the brain in a new **private** repo: `gh repo create NAME --private --source . --push`. Everybody clones that one.
- **A database with its own MCP:** follow `GROW.md`. Nobody needs it in the first month.
