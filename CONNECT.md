# Get the numbers yourself
You go and get the numbers. Don't ask the owner to download a spreadsheet unless everything below has failed.

Try these in order for each tool:
1. **treg.** One sign-in, and you can reach the owner's own accounts and thousands of paid data tools. Run `treg` to check it's signed in, `treg tool ls` for the tools this team added itself, `treg connections ls` for connected accounts, and `treg catalog search "what you need"` for everything else. If it isn't set up, follow https://treg.to/llms.txt with the owner.
2. **Zernio** for social posts, texts and email. It can read how every post did, and it can publish. It may already be in treg as a custom tool. If not, follow https://docs.zernio.com/mcp/setup.md
3. **A custom tool.** If the owner's tool has an API, add it to treg with `treg tool add`, so everybody on the team can use it without seeing the key. The owner types the key in. Never ask for it in chat.
4. **The browser.** If there's no connection at all, open the tool in the browser while the owner is signed in, and read the numbers off the screen.

| Job | What to get | Where it usually comes from |
|---|---|---|
| Ads | Spend and calls, orders or signups for each ad, by week | treg: Meta Ads and Google Ads |
| Ads | What competitors are running, and for how long | treg: Meta Ad Library |
| Google | What people searched, how often we showed up, and clicks | treg: Search Console |
| Google | How many people search for something every month | treg: keyword data |
| Posts | Views and clicks for each post | Zernio |
| The one number | Calls, orders or signups per day | The phone system, the store or the newsletter tool, as a custom tool or in the browser |

## Rules
- Read only. Don't change, send, publish or spend anything while you're getting numbers.
- Only use the accounts the owner named. Leave every other account alone, and don't list them.
- Save what you get in `numbers/`, and write where it came from in `numbers/sources.md`, so next time you can do it without being asked.
- If a day or a whole channel is missing, leave it blank and say so. Never write a zero for something you didn't get.
- Say the price before any treg call that costs more than a penny, and prefer the free ones.
