'''
Utility functions for the Google Keep to Notion sync application.
'''

import logging
import logging.config
import yaml

def setup_logging(default_path='config/logging.yaml', default_level=logging.INFO):
    """Set up logging configuration."""
    path = default_path
    try:
        with open(path, 'rt') as f:
            config = yaml.safe_load(f.read())
        logging.config.dictConfig(config)
    except FileNotFoundError:
        logging.basicConfig(level=default_level)
        logging.warning(f"Logging configuration file not found at {path}. Using basic configuration.")
    except Exception as e:
        logging.basicConfig(level=default_level)
        logging.warning(f"Error loading logging configuration: {e}. Using basic configuration.")


def get_logger(name):
    """Get a logger instance."""
    return logging.getLogger(name)

