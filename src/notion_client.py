'''
Client for interacting with the Notion API.
'''

import notion_client
try:
    from .utils import get_logger
except ImportError:
    from utils import get_logger

logger = get_logger(__name__)

class NotionClient:
    def __init__(self, api_key, database_id):
        self.client = notion_client.Client(auth=api_key)
        self.database_id = database_id

    def create_page(self, title, content, labels=None):
        '''Creates a new page in the Notion database.'''
        parent = {"database_id": self.database_id}
        properties = {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": title
                        }
                    }
                ]
            }
        }

        if labels:
            properties["Tags"] = {
                "multi_select": [{"name": label} for label in labels]
            }

        children = []
        for block in content.split('\n'):
            if block.strip():
                children.append(
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": block
                                    }
                                }
                            ]
                        }
                    }
                )

        try:
            self.client.pages.create(
                parent=parent,
                properties=properties,
                children=children
            )
            logger.info(f"Successfully created Notion page: {title}")
            return True
        except Exception as e:
            logger.error(f"Failed to create Notion page: {e}")
            return False

