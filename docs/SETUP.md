# Setup Guide

This guide will walk you through setting up the Google Keep to Notion sync automation using GitHub Actions.

## Prerequisites

Before starting, ensure you have:

- **Google Account** with Google Keep access
- **Notion Account** with workspace admin permissions
- **GitHub Account** for hosting the automation

## Step 1: Fork the Repository

1. **Fork this repository** to your GitHub account
2. **Clone your fork** to your local machine (optional, for testing)

```bash
git clone https://github.com/YOUR_USERNAME/google-keep-notion-sync.git
cd google-keep-notion-sync
```

## Step 2: Set Up Google Keep Access

Since Google Keep doesn't have an official API, we use the unofficial `gkeepapi` library which requires your Google credentials.

### Enable 2-Factor Authentication (Required)

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. **Enable 2-Step Verification** if not already enabled
3. This is required to generate App Passwords

### Generate App Password

1. Visit [Google App Passwords](https://myaccount.google.com/apppasswords)
2. **Select app**: Choose "Other (Custom name)"
3. **Enter name**: "Google Keep Notion Sync"
4. **Generate** and copy the 16-character password
5. **Save this password** - you'll need it for GitHub secrets

## Step 3: Set Up Notion Integration

### Create Notion Integration

1. Go to [Notion Developers](https://www.notion.so/my-integrations)
2. **Click "New integration"**
3. **Name**: "Google Keep Sync"
4. **Associated workspace**: Select your workspace
5. **Click "Submit"**
6. **Copy the Internal Integration Token** (starts with `secret_`)

### Create Notion Database

1. **Open Notion** and navigate to your desired workspace
2. **Create a new page** called "Google Keep Notes" (or any name you prefer)
3. **Add a database** to this page:
   - Type `/database` and select "Table - Full page"
   - **Name the database**: "Keep Notes"

### Configure Database Properties

Your database should have these properties:

| Property Name | Property Type | Description |
|---------------|---------------|-------------|
| **Name** | Title | Note title (auto-created) |
| **Tags** | Multi-select | Google Keep labels |
| **Created** | Created time | When synced (auto-created) |
| **Content** | Text | Note content (add manually) |

To add the **Content** property:
1. **Click the "+" button** in your database header
2. **Select "Text"** as the property type
3. **Name it "Content"**

### Share Database with Integration

1. **Click "Share"** in the top-right of your database page
2. **Click "Invite"**
3. **Select your integration** ("Google Keep Sync")
4. **Copy the database URL** - you'll need the database ID from it

The database ID is the 32-character string in the URL:
```
https://www.notion.so/DATABASE_ID?v=...
```

## Step 4: Configure GitHub Secrets

In your forked repository, set up the following secrets:

1. **Go to your repository** on GitHub
2. **Click Settings** → **Secrets and variables** → **Actions**
3. **Click "New repository secret"** for each of the following:

### Required Secrets

| Secret Name | Value | Description |
|-------------|-------|-------------|
| `GOOGLE_EMAIL` | your-email@gmail.com | Your Google account email |
| `GOOGLE_APP_PASSWORD` | xxxx xxxx xxxx xxxx | 16-character app password from Step 2 |
| `NOTION_API_KEY` | secret_... | Integration token from Step 3 |
| `NOTION_DATABASE_ID` | 32-character ID | Database ID from Step 3 |
| `SYNC_LABEL` | ToNotion | (Optional) Only sync notes with this label |

### Setting Up Secrets

For each secret:
1. **Click "New repository secret"**
2. **Enter the Name** (exactly as shown above)
3. **Enter the Value**
4. **Click "Add secret"**

## Step 5: Configure Sync Settings (Optional)

If you want to customize the sync behavior:

1. **Edit `config/settings.yaml`** in your repository
2. **Modify the sync label** or other settings as needed
3. **Commit and push** your changes

## Step 6: Enable GitHub Actions

1. **Go to the "Actions" tab** in your repository
2. **Click "I understand my workflows, enable them"**
3. The sync will now run **every 15 minutes** automatically

### Manual Trigger

To run the sync immediately:
1. **Go to Actions** → **Google Keep to Notion Sync**
2. **Click "Run workflow"** → **Run workflow**

## Step 7: Test the Setup

### Create a Test Note

1. **Open Google Keep**
2. **Create a new note** with title "Test Sync"
3. **Add content**: "This is a test note for Notion sync"
4. **Add label**: "ToNotion" (or whatever you set as SYNC_LABEL)

### Wait for Sync

- **Automatic**: Wait up to 15 minutes for the next scheduled run
- **Manual**: Trigger the workflow manually from GitHub Actions

### Verify in Notion

1. **Check your Notion database**
2. **Look for the new page** titled "Test Sync"
3. **Verify the content** and tags are correct

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| **Login failed** | Check Google email and app password |
| **Notion API error** | Verify API key and database ID |
| **No notes syncing** | Check the sync label matches your notes |
| **Workflow not running** | Ensure GitHub Actions are enabled |

### Check Logs

1. **Go to Actions** in your repository
2. **Click on a workflow run**
3. **Expand the "Run sync" step** to see detailed logs
4. **Look for error messages** and compare with troubleshooting guide

### Test Locally (Optional)

If you want to test locally before committing:

```bash
# Install dependencies
pip install -r requirements.txt

# Create local config (don't commit this!)
cp config/settings.yaml config/settings.local.yaml
# Edit settings.local.yaml with your actual credentials

# Run sync
python main.py
```

## Security Notes

- **Never commit credentials** to your repository
- **Use GitHub secrets** for all sensitive information
- **App passwords are safer** than your main Google password
- **Notion integration tokens** have limited scope

## Next Steps

Once setup is complete:

1. **Create notes in Google Keep** with your sync label
2. **Watch them appear in Notion** automatically
3. **Customize the sync logic** if needed (see [Configuration Guide](CONFIGURATION.md))

---

**Need help?** Check the [Troubleshooting Guide](TROUBLESHOOTING.md) or create an issue in the repository.
