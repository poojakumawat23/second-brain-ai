import os
import logging
from typing import Optional
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode
from app.services.auth_service import auth_service
from app.schemas.auth import QRCodeVerifyRequest

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class TelegramBot:
    def __init__(self, token: str):
        self.token = token
        self.application = Application.builder().token(token).build()
        self._setup_handlers()

    def _setup_handlers(self):
        """Setup bot command handlers"""
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(CommandHandler("help", self.help_command))
        self.application.add_handler(CallbackQueryHandler(self.button_callback))

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        welcome_message = (
            f"👋 Welcome {user.first_name}!\n\n"
            "I'm the Second Brain AI authentication bot.\n\n"
            "To authenticate with the web app:\n"
            "1. Scan the QR code displayed on the web app\n"
            "2. Click the authentication button here\n"
            "3. You'll be logged in automatically\n\n"
            "Use /help to see available commands."
        )
        await update.message.reply_text(welcome_message)

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = (
            "📚 Available Commands:\n\n"
            "/start - Start the bot and see welcome message\n"
            "/help - Show this help message\n\n"
            "🔐 Authentication:\n"
            "When you see a QR code on the web app:\n"
            "1. Scan it with any QR scanner\n"
            "2. You'll receive an authentication link\n"
            "3. Click the link to authenticate"
        )
        await update.message.reply_text(help_text)

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle button callbacks for QR code authentication"""
        query = update.callback_query
        await query.answer()
        
        # Parse callback data: format is "auth:session_id"
        callback_data = query.data
        if not callback_data or not callback_data.startswith("auth:"):
            await query.edit_message_text("❌ Invalid authentication request.")
            return
        
        session_id = callback_data.split(":", 1)[1]
        
        # Verify the QR code session
        user = update.effective_user
        verify_request = QRCodeVerifyRequest(
            session_id=session_id,
            telegram_user_id=user.id,
            telegram_username=user.username or user.first_name,
        )
        
        auth_token = auth_service.verify_qr_code(verify_request)
        
        if not auth_token:
            await query.edit_message_text(
                "❌ Authentication failed.\n"
                "The session may have expired or is invalid.\n"
                "Please try scanning the QR code again."
            )
            return
        
        # Success message
        success_message = (
            f"✅ Authentication Successful!\n\n"
            f"Welcome, {user.first_name}!\n"
            f"Username: @{user.username or 'N/A'}\n\n"
            f"Your access token:\n"
            f"`{auth_token.access_token}`\n\n"
            f"You can now use the Second Brain AI web app.\n"
            f"Keep this token safe for future use."
        )
        
        await query.edit_message_text(success_message, parse_mode=ParseMode.MARKDOWN)

    async def send_auth_request(self, user_id: int, session_id: str, qr_data: str):
        """Send authentication request to user"""
        try:
            # Create inline keyboard with authentication button
            keyboard = [
                [InlineKeyboardButton("🔐 Authenticate", callback_data=f"auth:{session_id}")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            message = (
                "🔐 *Authentication Request*\n\n"
                "You are trying to log in to Second Brain AI.\n"
                "Click the button below to authenticate.\n\n"
                f"Session ID: `{session_id[:8]}...`"
            )
            
            await self.application.bot.send_message(
                chat_id=user_id,
                text=message,
                reply_markup=reply_markup,
                parse_mode=ParseMode.MARKDOWN,
            )
            return True
        except Exception as e:
            logger.error(f"Failed to send auth request: {e}")
            return False

    def run(self):
        """Start the bot"""
        logger.info("Starting Telegram bot...")
        self.application.run_polling(allowed_updates=Update.ALL_TYPES)

    def stop(self):
        """Stop the bot"""
        logger.info("Stopping Telegram bot...")
        self.application.stop()


# Global bot instance
telegram_bot: Optional[TelegramBot] = None


def init_telegram_bot():
    """Initialize the Telegram bot"""
    global telegram_bot
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.warning("TELEGRAM_BOT_TOKEN not set. Telegram bot not initialized.")
        return None
    
    telegram_bot = TelegramBot(token)
    return telegram_bot


def get_telegram_bot() -> Optional[TelegramBot]:
    """Get the global Telegram bot instance"""
    return telegram_bot