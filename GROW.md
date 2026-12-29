# When a folder isn't enough, for the agent
The folder is the right place to start, and a lot of businesses can stay there. Offer this when one of these is true:
- More than a few people or AIs write to it every day, and their changes keep colliding.
- They want the numbers to come in when every computer is off.
- They want AIs that can't open files, like a chat app on a phone, to use the brain.
- `numbers/` has gotten slow to read.

It's the same brain in three layers. Build them in this order, one at a time, and show each one working before you start the next.

## 1. The memory: a database
Start with SQLite. It's one file and needs no server of its own. Move each file over, and keep the folder until the numbers match.

| Table | Comes from | Remember |
|---|---|---|
| `readings` | `numbers/` | One row per source, thing, number and day. Keep the old value when a tool changes its mind, so an old answer can be worked out again |
| `changes` | `log.csv` | What went out, when, why, who, which goal, which bet |
| `bets` | `log.csv`, `backlog.csv` | What to try, why, which number, up or down, how many days, and yes or no from the owner |
| `backlog` | `backlog.csv` | Ideas that aren't bets yet |
| `goals` | `goals.csv` | Start, target, date, and the number that proves it |
| `verdicts` | `brain/results.md` | What the judge said, and which version of the judge it was |
| `lessons` | `brain/lessons.md` | The lesson, its level, and every verdict behind it |
| `runs` | new | Every time a source was read, and whether it worked |

If a source fails, write the failure in `runs` and nothing in `readings`. A number we couldn't get is unknown. It is never a zero.

## 2. The loops: scripts on a schedule
Put them on a small server that's always on.
- **Every morning:** get the numbers, run the judge on every bet that's due, update the lessons.
- **Every week:** write one page. Where each goal is, what was checked, what we learned, which bets need a yes or no, which sources are broken.

The judge stays code. Give it a version number, and test it on ordinary days where nothing happened. If it calls something real more than about 1 time in 20 on those days, it's too easy to please.
Lessons move up by code too. An agent can reword a lesson. It can't promote one.
1. **Result:** it worked once.
2. **Pattern:** it keeps working in one channel.
3. **Principle:** it works in two or more channels.

When the results behind a lesson stop holding up, the code takes it back down.

## 3. The plug: an MCP server
MCP is how an AI app connects to a tool. Keep it to a few tools with plain names:
- `whats_working`: goals, what worked lately, what's waiting for a yes, what's broken. Every AI calls this first.
- `dig`: the numbers behind any line in that answer.
- `log`: what went out and why.
- `bets`: add one, and say yes or no to one.
- `backlog`: add an idea, pick one up, close one.

Give every person their own key, so their name goes on what they add and you can turn one key off. Only the owner's key can say yes to a bet.
If they run marketing for clients, every client gets a separate database. Never mix them.

## Before you switch over
Run the folder and the database side by side for two weeks. Same questions, same answers. Back the database up somewhere else every day, and prove once that the backup opens.
Tell the owner what the server costs each month before you start one.
