"""
پلتفرم رایگان اجاره همسفر/همراه
نقطه ورود اصلی
"""
import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bot.bot import main


if __name__ == "__main__":
    print("=" * 50)
    print("  💕 پلتفرم اجاره همسفر/همراه")
    print("  نسخه 1.0.0")
    print("=" * 50)
    print()
    print("📌 لطفاً BOT_TOKEN را در متغیر محیطی تنظیم کنید.")
    print("   export BOT_TOKEN='your_token_here'")
    print()
    print("🚀 در حال شروع...")
    print()
    
    asyncio.run(main())
