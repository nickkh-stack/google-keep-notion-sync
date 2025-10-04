"""
Unit tests for the Google Keep to Notion sync functionality.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from keep_client import KeepClient
from notion_client import NotionClient
from sync_manager import SyncManager


class TestKeepClient(unittest.TestCase):
    """Test cases for KeepClient."""

    def setUp(self):
        self.client = KeepClient("test@example.com", "test_password")

    @patch('keep_client.gkeepapi.Keep')
    def test_login_success(self, mock_keep_class):
        """Test successful login to Google Keep."""
        mock_keep = Mock()
        mock_keep_class.return_value = mock_keep
        
        self.client.keep = mock_keep
        self.client.login()
        
        mock_keep.login.assert_called_once_with("test@example.com", "test_password")
        self.assertTrue(self.client.logged_in)

    @patch('keep_client.gkeepapi.Keep')
    def test_login_failure(self, mock_keep_class):
        """Test failed login to Google Keep."""
        mock_keep = Mock()
        mock_keep_class.return_value = mock_keep
        mock_keep.login.side_effect = Exception("Login failed")
        
        self.client.keep = mock_keep
        self.client.login()
        
        self.assertFalse(self.client.logged_in)

    def test_get_notes_not_logged_in(self):
        """Test getting notes when not logged in."""
        self.client.logged_in = False
        notes = self.client.get_notes_by_label("test_label")
        
        self.assertEqual(notes, [])

    @patch('keep_client.gkeepapi.Keep')
    def test_get_notes_by_label(self, mock_keep_class):
        """Test getting notes by label."""
        mock_keep = Mock()
        mock_label = Mock()
        mock_notes = [Mock(), Mock()]
        
        mock_keep.findLabel.return_value = mock_label
        mock_keep.find.return_value = mock_notes
        
        self.client.keep = mock_keep
        self.client.logged_in = True
        
        result = self.client.get_notes_by_label("test_label")
        
        mock_keep.findLabel.assert_called_once_with("test_label")
        mock_keep.find.assert_called_once_with(labels=[mock_label])


class TestNotionClient(unittest.TestCase):
    """Test cases for NotionClient."""

    def setUp(self):
        with patch('notion_client.notion_client'):
            self.client = NotionClient("test_api_key", "test_database_id")

    @patch('notion_client.notion_client')
    def test_create_page_success(self, mock_notion_module):
        """Test successful page creation in Notion."""
        mock_client = Mock()
        mock_notion_module.Client.return_value = mock_client
        mock_client.pages.create.return_value = {"id": "test_page_id"}
        
        self.client.client = mock_client
        
        result = self.client.create_page("Test Title", "Test Content", ["tag1", "tag2"])
        
        self.assertTrue(result)
        mock_client.pages.create.assert_called_once()

    @patch('notion_client.notion_client')
    def test_create_page_failure(self, mock_notion_module):
        """Test failed page creation in Notion."""
        mock_client = Mock()
        mock_notion_module.Client.return_value = mock_client
        mock_client.pages.create.side_effect = Exception("API Error")
        
        self.client.client = mock_client
        
        result = self.client.create_page("Test Title", "Test Content")
        
        self.assertFalse(result)


class TestSyncManager(unittest.TestCase):
    """Test cases for SyncManager."""

    def setUp(self):
        with patch('sync_manager.KeepClient'), patch('sync_manager.NotionClient'):
            self.sync_manager = SyncManager(
                "test@example.com", 
                "test_password", 
                "test_api_key", 
                "test_database_id",
                "test_label"
            )

    @patch('sync_manager.KeepClient')
    @patch('sync_manager.NotionClient')
    def test_run_sync_login_failure(self, mock_notion_client, mock_keep_client):
        """Test sync when Google Keep login fails."""
        mock_keep = Mock()
        mock_keep.logged_in = False
        mock_keep_client.return_value = mock_keep
        
        self.sync_manager.keep_client = mock_keep
        self.sync_manager.run_sync()
        
        mock_keep.login.assert_called_once()

    @patch('sync_manager.KeepClient')
    @patch('sync_manager.NotionClient')
    def test_run_sync_no_notes(self, mock_notion_client, mock_keep_client):
        """Test sync when no notes are found."""
        mock_keep = Mock()
        mock_keep.logged_in = True
        mock_keep.get_notes_by_label.return_value = []
        mock_keep_client.return_value = mock_keep
        
        self.sync_manager.keep_client = mock_keep
        self.sync_manager.run_sync()
        
        mock_keep.get_notes_by_label.assert_called_once_with("test_label")

    @patch('sync_manager.KeepClient')
    @patch('sync_manager.NotionClient')
    def test_run_sync_with_notes(self, mock_notion_client, mock_keep_client):
        """Test sync with notes to process."""
        # Mock Keep client
        mock_keep = Mock()
        mock_keep.logged_in = True
        
        # Mock note
        mock_note = Mock()
        mock_note.title = "Test Note"
        mock_note.text = "Test content"
        mock_note.labels.all.return_value = []
        
        mock_keep.get_notes_by_label.return_value = [mock_note]
        mock_keep.findLabel.return_value = None
        mock_keep.createLabel.return_value = Mock()
        
        # Mock Notion client
        mock_notion = Mock()
        mock_notion.create_page.return_value = True
        
        self.sync_manager.keep_client = mock_keep
        self.sync_manager.notion_client = mock_notion
        
        self.sync_manager.run_sync()
        
        mock_notion.create_page.assert_called_once_with("Test Note", "Test content", [])


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete sync process."""

    @patch('sync_manager.KeepClient')
    @patch('sync_manager.NotionClient')
    def test_full_sync_workflow(self, mock_notion_client, mock_keep_client):
        """Test the complete sync workflow."""
        # Setup mocks
        mock_keep = Mock()
        mock_keep.logged_in = True
        
        # Create mock notes
        mock_notes = []
        for i in range(3):
            note = Mock()
            note.title = f"Note {i}"
            note.text = f"Content {i}"
            note.labels.all.return_value = [Mock(name=f"label{i}")]
            mock_notes.append(note)
        
        mock_keep.get_notes_by_label.return_value = mock_notes
        mock_keep.findLabel.return_value = None
        mock_keep.createLabel.return_value = Mock()
        
        mock_notion = Mock()
        mock_notion.create_page.return_value = True
        
        # Setup sync manager
        sync_manager = SyncManager(
            "test@example.com", 
            "test_password", 
            "test_api_key", 
            "test_database_id",
            "test_label"
        )
        sync_manager.keep_client = mock_keep
        sync_manager.notion_client = mock_notion
        
        # Run sync
        sync_manager.run_sync()
        
        # Verify all notes were processed
        self.assertEqual(mock_notion.create_page.call_count, 3)


if __name__ == '__main__':
    # Create logs directory if it doesn't exist
    os.makedirs('logs', exist_ok=True)
    
    # Run tests
    unittest.main()
