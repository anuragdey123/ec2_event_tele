import os
import time
import psutil
import platform
from datetime import datetime
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError

# Load environment variables
load_dotenv()

# Configuration
CHECK_INTERVAL = 300  # 5 minutes in seconds
CPU_THRESHOLD = int(os.getenv('CPU_THRESHOLD', 80))
MEMORY_THRESHOLD = int(os.getenv('MEMORY_THRESHOLD', 80))
DISK_THRESHOLD = int(os.getenv('DISK_THRESHOLD', 90))
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# Initialize Telegram bot
bot = Bot(token=TELEGRAM_BOT_TOKEN)

def get_system_info():
    """Get system resource usage information."""
    # CPU usage
    cpu_percent = psutil.cpu_percent(interval=1)
    
    # Memory usage
    memory = psutil.virtual_memory()
    memory_percent = memory.percent
    
    # Disk usage (root partition)
    disk = psutil.disk_usage('/')
    disk_percent = disk.percent
    
    # System info
    boot_time = datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
    uptime = datetime.now() - datetime.fromtimestamp(psutil.boot_time())
    
    return {
        'cpu_percent': cpu_percent,
        'memory_percent': memory_percent,
        'memory_used_gb': memory.used / (1024**3),
        'memory_total_gb': memory.total / (1024**3),
        'disk_percent': disk_percent,
        'disk_used_gb': disk.used / (1024**3),
        'disk_total_gb': disk.total / (1024**3),
        'boot_time': boot_time,
        'uptime': str(uptime).split('.')[0],  # Remove microseconds
        'hostname': platform.node()
    }

def check_thresholds(info):
    """Check if any thresholds are breached."""
    alerts = []
    
    if info['cpu_percent'] > CPU_THRESHOLD:
        alerts.append(f"🚨 High CPU usage: {info['cpu_percent']}% (Threshold: {CPU_THRESHOLD}%)")
    
    if info['memory_percent'] > MEMORY_THRESHOLD:
        alerts.append(f"🚨 High memory usage: {info['memory_percent']}% (Threshold: {MEMORY_THRESHOLD}%)")
    
    if info['disk_percent'] > DISK_THRESHOLD:
        alerts.append(f"🚨 High disk usage: {info['disk_percent']}% (Threshold: {DISK_THRESHOLD}%)")
    
    return alerts

def send_telegram_message(message):
    """Send message to Telegram."""
    try:
        bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
        return True
    except TelegramError as e:
        print(f"Error sending Telegram message: {e}")
        return False

def format_status_message(info, alerts):
    """Format system status message."""
    message = [
        f"🖥️ *System Status Update* 🖥️",
        f"*Host*: {info['hostname']}",
        f"*Uptime*: {info['uptime']}",
        f"*Last Boot*: {info['boot_time']}",
        "",
        "*Resource Usage:*",
        f"• CPU: {info['cpu_percent']:.1f}%",
        f"• Memory: {info['memory_percent']:.1f}% ({info['memory_used_gb']:.1f} GB / {info['memory_total_gb']:.1f} GB)",
        f"• Disk: {info['disk_percent']:.1f}% ({info['disk_used_gb']:.1f} GB / {info['disk_total_gb']:.1f} GB)",
    ]
    
    if alerts:
        message.extend(["", "*⚠️ Alerts:*"] + alerts)
    
    return "\n".join(message)

def main():
    print("Starting system monitor...")
    print(f"Checking system every {CHECK_INTERVAL} seconds")
    print(f"CPU threshold: {CPU_THRESHOLD}% | Memory threshold: {MEMORY_THRESHOLD}% | Disk threshold: {DISK_THRESHOLD}%")
    
    # Initial test message
    send_telegram_message("✅ System monitor started successfully!")
    
    try:
        while True:
            info = get_system_info()
            alerts = check_thresholds(info)
            
            # Only send message if there are alerts or it's been more than 1 hour since last message
            if alerts:
                message = format_status_message(info, alerts)
                send_telegram_message(message)
            
            time.sleep(CHECK_INTERVAL)
            
    except KeyboardInterrupt:
        print("\nStopping system monitor...")
        send_telegram_message("🛑 System monitor stopped.")
    except Exception as e:
        error_msg = f"❌ Error in system monitor: {str(e)}"
        print(error_msg)
        send_telegram_message(error_msg)

if __name__ == "__main__":
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Error: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set in .env file")
    else:
        main()
