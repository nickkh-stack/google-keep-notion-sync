# Google Keep to Notion Sync

Automated synchronization between Google Keep notes and Notion pages using Python and GitHub Actions.

## Features

- 🔄 **Automatic Sync**: Runs every 15 minutes via GitHub Actions
- 📝 **Smart Processing**: Handles text, lists, and basic formatting
- 🏷️ **Label Support**: Google Keep labels become Notion tags
- 🔒 **Secure**: Uses encrypted GitHub secrets for API keys
- 📊 **Logging**: Comprehensive sync logs and error handling
- 🎯 **Selective Sync**: Only syncs notes with specific labels (configurable)

## How It Works

1. **Google Keep Integration**: Uses unofficial Google Keep API to fetch notes
2. **Content Processing**: Converts Keep notes to Notion-compatible format
3. **Notion Integration**: Creates new pages in your designated Notion database
4. **Automated Execution**: GitHub Actions runs the sync every 15 minutes
5. **Duplicate Prevention**: Tracks synced notes to avoid duplicates

## Quick Start

1. **Fork this repository**
2. **Set up API credentials** (see [Setup Guide](docs/SETUP.md))
3. **Configure your settings** in `config/settings.yaml`
4. **Enable GitHub Actions** in your forked repository
5. **Start syncing!** 🎉

## Project Structure

```
google-keep-notion-sync/
├── src/
│   ├── keep_client.py      # Google Keep API client
│   ├── notion_client.py    # Notion API client
│   ├── sync_manager.py     # Main sync logic
│   └── utils.py           # Utility functions
├── config/
│   ├── settings.yaml      # Configuration file
│   └── logging.yaml       # Logging configuration
├── .github/
│   └── workflows/
│       └── sync.yml       # GitHub Actions workflow
├── docs/
│   ├── SETUP.md          # Detailed setup instructions
│   └── TROUBLESHOOTING.md # Common issues and solutions
├── tests/
│   └── test_sync.py      # Unit tests
├── requirements.txt       # Python dependencies
└── main.py               # Entry point
```

## Requirements

- Python 3.9+
- Google Account with Keep access
- Notion account with API access
- GitHub account (for hosting and automation)

## Documentation

- [📋 Setup Guide](docs/SETUP.md) - Complete setup instructions
- [🔧 Configuration](docs/CONFIGURATION.md) - Customization options
- [🚨 Troubleshooting](docs/TROUBLESHOOTING.md) - Common issues and solutions

## Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This project uses unofficial Google Keep APIs. Use at your own risk and ensure compliance with Google's Terms of Service.

---

**Made with ❤️ for productivity enthusiasts**
