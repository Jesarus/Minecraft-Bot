# Mine Bot

This project is a simple Discord bot built using the `discord.py` library. The bot responds to a slash command `/hello` with a greeting that mentions the user.

## Features

- Connects to Discord and responds to commands.
- Implements a simple greeting command.

## Requirements

To run this bot, you need to have Python installed along with the required libraries. You can install the necessary dependencies using the `requirements.txt` file.

## Setup Instructions

1. Clone the repository or download the project files.
2. Navigate to the project directory.
3. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

4. Set up your Discord bot token. You can either set it as an environment variable named `DISCORD_TOKEN` or directly replace the placeholder in `bot.py`.

5. Run the bot:

   ```
   python bot.py
   ```

## Usage

Once the bot is running, you can use the `/hello` command in any channel where the bot has access. The bot will respond with a greeting.

## License

This project is open-source and available for modification and distribution.