'''
Client for interacting with the unofficial Google Keep API.
'''

import gkeepapi
try:
    from .utils import get_logger
except ImportError:
    from utils import get_logger

logger = get_logger(__name__)

class KeepClient:
    def __init__(self, email, password):
        self.keep = gkeepapi.Keep()
        self.email = email
        self.password = password
        self.logged_in = False

    def login(self):
        '''Logs in to Google Keep.'''
        try:
            self.keep.login(self.email, self.password)
            self.logged_in = True
            logger.info("Successfully logged in to Google Keep.")
        except gkeepapi.exceptions.LoginException as e:
            logger.error(f"Failed to log in to Google Keep: {e}")
            self.logged_in = False

    def get_notes_by_label(self, label_name):
        '''Fetches notes with a specific label.'''
        if not self.logged_in:
            logger.warning("Not logged in to Google Keep. Cannot fetch notes.")
            return []

        try:
            label = self.keep.findLabel(label_name)
            if not label:
                logger.warning(f"Label '{label_name}' not found in Google Keep.")
                return []
            
            notes = self.keep.find(labels=[label])
            logger.info(f"Found {len(list(notes))} notes with label '{label_name}'.")
            return notes
        except Exception as e:
            logger.error(f"An error occurred while fetching notes: {e}")
            return []

    def get_all_notes(self):
        '''Fetches all notes.'''
        if not self.logged_in:
            logger.warning("Not logged in to Google Keep. Cannot fetch notes.")
            return []

        try:
            notes = self.keep.all()
            logger.info(f"Found {len(list(notes))} total notes.")
            return notes
        except Exception as e:
            logger.error(f"An error occurred while fetching notes: {e}")
            return []

