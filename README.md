# Discord Bot

A Discord bot written in Python with [discord.py](https://discordpy.readthedocs.io/). It shows information about the server and its members, posts the server rules, rolls dice, and has a help command that replies with a tidy embed.

It's a rebuild of an earlier now lost bot of mine called Elibot, with more commands, input checking, friendly error messages and logging.

## What it does

All commands start with `!`.

| Command | What it does |
| --- | --- |
| `!help` | Lists every command, grouped by category |
| `!help <command>` | Shows how to use one command, like `!help roll` |
| `!ping` | Replies with `pong` and the bot's response time |
| `!info` | Shows an embed with details about the bot (latency, uptime, version) and the server (owner, members, channels, creation date) |
| `!userinfo [member]` | Shows details about a member: username, top role, when they joined and when their account was made. Leave the member out to see yourself |
| `!avatar [member]` | Shows a member's avatar. Leave the member out to see yours |
| `!rules` | Shows all the server rules in one embed, with a banner picture |
| `!rule <number>` | Shows a single rule, like `!rule 2` |
| `!roll [dice]` | Rolls dice and shows each one with the total. Rolls 2 by default, up to 10, like `!roll 3`. It adds a bonus line when every die matches |

`!info` and `!userinfo` only work inside a server. If a command is used wrongly, the bot replies with a message pointing to `!help` instead of failing silently.

### Logging

The bot writes a log to the terminal. Each line has the time, the level and where it came from:

```text
2026-11-05 06:11:34 INFO bot: !userinfo used by cursedarch in Bot testing space
```

| Level | What gets logged |
| --- | --- |
| `INFO` | The bot starting up, and every command that is used (who, which command, which server) |
| `ERROR` | A command that failed in an unexpected way, with the full traceback |

Mistakes by the user, like `!rule abc`, get a friendly reply in Discord but are not logged as errors. discord.py's own messages use the same format, because the bot turns off discord.py's separate log setup (`log_handler=None`) and uses one shared setup instead.

On start-up you may see two `WARNING` lines about `PyNaCl` and `davey`. They only mean voice is not supported. This bot has no voice commands, so they are safe to ignore.

### Screenshots

![The help command](screenshots/help.png)
![Server and bot info](screenshots/info.png)
![The server rules](screenshots/rules.png)
![A dice roll](screenshots/roll.png)

### Customising it

| What to change | Where |
| --- | --- |
| The server rules, their title and the intro line | `rules.py` |
| The banner picture shown with `!rules` | `assets/rules_banner.webp` (if the file is missing, the rules are sent without a picture) |
| The embed colour, the bot description, the most dice `!roll` allows | The settings at the top of `bot.py` |
| Which commands appear under which heading in `!help` | `HELP_CATEGORIES` in `bot.py` |
| How much is logged, and the shape of each log line | `logging.basicConfig` in `bot.py` |

A new command that isn't listed in `HELP_CATEGORIES` still appears in `!help`, under "Other".

### Project layout

```
discord-bot/
├── bot.py            # the bot and all of its commands
├── rules.py          # the rules text
├── assets/           # the banner picture for !rules
├── screenshots/      # screenshots of the bot working, for this README
├── .env.example      # shows what goes in your .env file
├── LICENSE           # MIT licence
└── requirements.txt  # the packages to install
```

## How to run

You need Python 3 and a Discord account.

### 1. Create the bot on Discord

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. Open the **Bot** tab, click **Reset Token**, and copy the token somewhere safe. It's only shown once.
3. On the same tab, under **Privileged Gateway Intents**, switch on **Message Content Intent**. The bot can't read commands without it.
4. Open **OAuth2 > URL Generator**. Tick the **bot** scope, then tick the permissions **View Channels**, **Send Messages**, **Embed Links** and **Attach Files**.
5. Open the generated link and add the bot to a server you manage. A private test server is a good place to start.

### 2. Run it

```bash
git clone git@github.com:playfu1-d0ubt/discord-bot.git
cd discord-bot
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and replace `your-token-here` with your bot's token. Then start the bot:

```bash
python bot.py
```

The terminal prints a log line ending in `Logged in as <bot name>` and the bot appears online. Type `!help` in a channel it can see. Every command you use adds a line to the log. Stop it with `Ctrl+C`. The bot only responds while the script is running.

**Keep the token private.** `.env` is listed in `.gitignore` so it isn't uploaded. If the token ever leaks, reset it on the Bot tab and the old one stops working.

## Limitations

- The bot runs on your own computer, so it's only online while `bot.py` is running.
- It uses `!` commands, which need the Message Content intent. Discord's newer slash commands (`/help`) aren't added yet.
- Everything is held in the code and files. There's no database, so nothing is remembered between runs.
- The log only goes to the terminal. It is not saved to a file, so it is gone when the terminal closes.
- The log says a command was used, not that it worked. A command with a bad argument is still logged as used.
- No automated tests.

## What I learned

**What I practised:** `async` and `await`, building a bot with discord.py, making embeds, keeping a secret token out of Git with a `.env` file, writing friendly error messages, and logging.

**Rebuilding Elibot:** my old bot was lost with a wiped account, so I rebuilt it from scratch and added more commands, input checking and a help command.

**Logging:** I replaced `print` with the `logging` module. Each line now has a time and a level, so I can tell normal events (`INFO`) from real problems (`ERROR`). Every start-up line showed twice at first, because discord.py has its own log setup and mine ran as well. Passing `log_handler=None` to `bot.run` fixed it. I also learned that `exc_info` puts the whole traceback in the log, where `print` gave only one short line.

**Ideas for later:**

- Slash commands as well as `!` commands
- Hosting it so it stays online all the time
- Splitting the commands into cogs
- Saving the log to a file
- More commands, like a poll or a reminder