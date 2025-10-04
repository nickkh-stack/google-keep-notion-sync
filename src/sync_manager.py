'''
Manages the synchronization process from Google Keep to Notion.
'''

try:
    from .keep_client import KeepClient
    from .notion_client import NotionClient
    from .utils import get_logger
except ImportError:
    from keep_client import KeepClient
    from notion_client import NotionClient
    from utils import get_logger

logger = get_logger(__name__)

class SyncManager:
    def __init__(self, keep_email, keep_password, notion_api_key, notion_database_id, sync_label=None):
        self.keep_client = KeepClient(keep_email, keep_password)
        self.notion_client = NotionClient(notion_api_key, notion_database_id)
        self.sync_label = sync_label

    def run_sync(self):
        '''Runs the full synchronization process.'''
        logger.info("Starting Google Keep to Notion sync...")
        self.keep_client.login()

        if not self.keep_client.logged_in:
            logger.error("Sync failed: Could not log in to Google Keep.")
            return

        if self.sync_label:
            notes_to_sync = self.keep_client.get_notes_by_label(self.sync_label)
        else:
            notes_to_sync = self.keep_client.get_all_notes()

        if not notes_to_sync:
            logger.info("No new notes to sync.")
            return

        synced_count = 0
        for note in notes_to_sync:
            # Simple check to avoid re-syncing, a more robust solution would use a local database
            if "synced-to-notion" in [l.name for l in note.labels.all()]:
                logger.info(f"Skipping already synced note: {note.title}")
                continue

            title = note.title or "Untitled Note"
            content = note.text
            labels = [l.name for l in note.labels.all()]

            if self.notion_client.create_page(title, content, labels):
                # Add a label to the note to mark it as synced
                synced_label = self.keep_client.keep.findLabel("synced-to-notion")
                if not synced_label:
                    synced_label = self.keep_client.keep.createLabel("synced-to-notion")
                note.labels.add(synced_label)
                self.keep_client.keep.sync()
                synced_count += 1

        logger.info(f"Sync complete. Synced {synced_count} new notes to Notion.")

