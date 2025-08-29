# Telegram-Integrated System Monitor for AWS EC2

A Python-based system monitoring tool that sends resource usage metrics and alerts to Telegram. Perfect for monitoring AWS EC2 instances.

## Features

- 📊 Monitors CPU, memory, and disk usage
- 🚨 Sends alerts when thresholds are breached
- ⏰ Configurable check intervals
- 🤖 Easy setup with Telegram bot integration
- 🔄 Runs in the background
- 📈 Track system uptime and resource history

## Prerequisites

- Python 3.6+
- AWS EC2 instance (or any Linux server)
- Telegram Bot Token (get from [@BotFather](https://t.me/botfather))
- Your Telegram Chat ID

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/telegram_monitor_ec2.git
   cd telegram_monitor_ec2
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy the example environment file and update with your details:
   ```bash
   cp .env.example .env
   nano .env  # Edit with your credentials
   ```

## Configuration

Edit the `.env` file with your configuration:

```ini
# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here

# Thresholds (in percentage)
CPU_THRESHOLD=80
MEMORY_THRESHOLD=80
DISK_THRESHOLD=90
```

## Usage

### Run Manually

```bash
python monitor.py
```

### Run in Background

```bash
nohup python monitor.py > monitor.log 2>&1 &
```

### Run at Startup (Systemd)

1. Create a systemd service file:
   ```bash
   sudo nano /etc/systemd/system/telegram-monitor.service
   ```

2. Add the following configuration (update paths as needed):
   ```ini
   [Unit]
   Description=Telegram System Monitor
   After=network.target

   [Service]
   User=ubuntu
   WorkingDirectory=/home/ubuntu/telegram_monitor_ec2
   ExecStart=/usr/bin/python3 /home/ubuntu/telegram_monitor_ec2/monitor.py
   Restart=always
   Environment="PATH=/home/ubuntu/telegram_monitor_ec2/venv/bin"

   [Install]
   WantedBy=multi-user.target
   ```

3. Enable and start the service:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable telegram-monitor
   sudo systemctl start telegram-monitor
   ```

## Security Considerations

- Keep your `.env` file secure and never commit it to version control
- Use a dedicated Telegram bot for this purpose
- Consider restricting the bot's access to specific chat IDs
- Run the monitor with minimal required permissions

## License

MIT

## Contributing

Feel free to submit issues and enhancement requests.

## Support

If you find this project useful, consider giving it a ⭐ on GitHub!
