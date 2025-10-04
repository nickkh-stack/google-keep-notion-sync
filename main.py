import yaml
from src.sync_manager import SyncManager
from src.utils import setup_logging, get_logger

# Set up logging
setup_logging()
logger = get_logger(__name__)

def main():
    """Main function to run the sync process."""
    try:
        with open("config/settings.yaml", "r") as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        logger.error("Configuration file not found. Please create config/settings.yaml")
        return
    except Exception as e:
        logger.error(f"Error loading configuration: {e}")
        return

    keep_email = config.get("google_keep", {}).get("email")
    keep_password = config.get("google_keep", {}).get("password")
    notion_api_key = config.get("notion", {}).get("api_key")
    notion_database_id = config.get("notion", {}).get("database_id")
    sync_label = config.get("sync", {}).get("label")

    if not all([keep_email, keep_password, notion_api_key, notion_database_id]):
        logger.error("Missing required configuration. Please check your settings.yaml file.")
        return

    sync_manager = SyncManager(
        keep_email=keep_email,
        keep_password=keep_password,
        notion_api_key=notion_api_key,
        notion_database_id=notion_database_id,
        sync_label=sync_label
    )

    sync_manager.run_sync()

if __name__ == "__main__":
    main()

