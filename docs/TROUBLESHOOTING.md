# Troubleshooting Guide

Common issues and solutions for the Google Keep to Notion sync automation.

## Authentication Issues

### Google Keep Login Failed

**Error**: `Failed to log in to Google Keep: LoginException`

**Causes & Solutions**:

| Cause | Solution |
|-------|----------|
| **Wrong email/password** | Verify `GOOGLE_EMAIL` and `GOOGLE_APP_PASSWORD` secrets |
| **2FA not enabled** | Enable 2-Step Verification in Google Account |
| **Using main password** | Generate and use App Password instead |
| **App password expired** | Generate new App Password |

**Steps to fix**:
1. Go to [Google App Passwords](https://myaccount.google.com/apppasswords)
2. Delete old "Google Keep Notion Sync" password
3. Generate new App Password
4. Update `GOOGLE_APP_PASSWORD` secret in GitHub

### Notion API Authentication Failed

**Error**: `Failed to create Notion page: Unauthorized`

**Causes & Solutions**:

| Cause | Solution |
|-------|----------|
| **Invalid API key** | Verify `NOTION_API_KEY` secret |
| **Integration not shared** | Share database with your Notion integration |
| **Wrong database ID** | Check `NOTION_DATABASE_ID` secret |

**Steps to fix**:
1. Go to [Notion Integrations](https://www.notion.so/my-integrations)
2. Copy the correct Internal Integration Token
3. Update `NOTION_API_KEY` secret in GitHub
4. Ensure database is shared with integration

## Sync Issues

### No Notes Being Synced

**Possible causes**:

1. **No notes with sync label**
   - Check if your notes have the correct label (e.g., "ToNotion")
   - Verify `SYNC_LABEL` secret matches your label name

2. **All notes already synced**
   - Notes with "synced-to-notion" label are skipped
   - Remove this label to re-sync a note

3. **Workflow not running**
   - Check if GitHub Actions are enabled
   - Look for failed workflow runs in Actions tab

### Duplicate Pages Created

**Cause**: The "synced-to-notion" label system failed

**Solutions**:
1. **Manual cleanup**: Delete duplicate pages in Notion
2. **Check Google Keep**: Ensure "synced-to-notion" labels are applied
3. **Reset sync state**: Remove all "synced-to-notion" labels to start fresh

### Partial Content Synced

**Issue**: Only title synced, content missing

**Causes & Solutions**:

| Cause | Solution |
|-------|----------|
| **Database missing Content property** | Add "Text" property named "Content" to database |
| **Empty note content** | Check if Google Keep note has body text |
| **Formatting issues** | Content with special characters may need escaping |

## GitHub Actions Issues

### Workflow Not Running

**Check these items**:

1. **Actions enabled**: Go to Settings → Actions → Allow all actions
2. **Workflow file syntax**: Validate YAML syntax in `.github/workflows/sync.yml`
3. **Secrets configured**: All required secrets must be set

### Workflow Failing

**Common error patterns**:

#### Import Errors
```
ModuleNotFoundError: No module named 'gkeepapi'
```
**Solution**: Check `requirements.txt` and ensure all dependencies are listed

#### Configuration Errors
```
Error loading configuration: [Errno 2] No such file or directory: 'config/settings.yaml'
```
**Solution**: Ensure config file exists and secrets are properly injected

#### Permission Errors
```
PermissionError: [Errno 13] Permission denied: 'logs/sync.log'
```
**Solution**: Check if logs directory exists and is writable

### Secrets Not Working

**Symptoms**: Configuration shows literal `${{ secrets.SECRET_NAME }}`

**Solutions**:
1. **Check secret names**: Must match exactly (case-sensitive)
2. **Verify secret values**: No extra spaces or characters
3. **Repository access**: Secrets only work in the repository where they're defined

## Performance Issues

### Sync Taking Too Long

**Causes & Solutions**:

| Cause | Solution |
|-------|----------|
| **Too many notes** | Use sync labels to limit scope |
| **Large note content** | Consider content size limits |
| **API rate limits** | Reduce sync frequency |

### GitHub Actions Timeout

**Error**: `The job running on runner GitHub Actions X has exceeded the maximum execution time of 6 hours`

**Solutions**:
1. **Reduce note count**: Use more specific sync labels
2. **Optimize code**: Add pagination for large note sets
3. **Split sync**: Run multiple smaller syncs

## Data Issues

### Formatting Problems

**Issue**: Note formatting lost in Notion

**Current limitations**:
- Only plain text is supported
- Rich formatting (bold, italic) is not preserved
- Lists are converted to plain text

**Workarounds**:
- Use Markdown syntax in Google Keep
- Manual formatting in Notion after sync

### Missing Labels/Tags

**Issue**: Google Keep labels not appearing as Notion tags

**Checks**:
1. **Database property**: Ensure "Tags" property exists and is Multi-select type
2. **Label names**: Check for special characters or spaces
3. **Case sensitivity**: Labels are case-sensitive

### Character Encoding Issues

**Issue**: Special characters appear as `?` or `�`

**Solutions**:
1. **UTF-8 encoding**: Ensure all files use UTF-8
2. **Character limits**: Some characters may not be supported
3. **Content cleaning**: Add text preprocessing if needed

## Debugging Steps

### 1. Check Workflow Logs

1. Go to **Actions** tab in your repository
2. Click on the **latest workflow run**
3. Expand **"Run sync"** step
4. Look for **error messages** and stack traces

### 2. Test Individual Components

**Test Google Keep connection**:
```python
from src.keep_client import KeepClient
client = KeepClient("your-email", "your-app-password")
client.login()
print(f"Login successful: {client.logged_in}")
```

**Test Notion connection**:
```python
from src.notion_client import NotionClient
client = NotionClient("your-api-key", "your-database-id")
result = client.create_page("Test", "Test content")
print(f"Page created: {result}")
```

### 3. Enable Debug Logging

Modify `config/logging.yaml`:
```yaml
loggers:
  '':
    level: DEBUG  # Change from INFO to DEBUG
```

### 4. Manual Sync Run

For detailed debugging, run sync manually:
```bash
python main.py
```

## Getting Help

### Before Creating an Issue

1. **Check this troubleshooting guide**
2. **Review workflow logs** for specific error messages
3. **Test with a simple note** to isolate the problem
4. **Verify all setup steps** were completed correctly

### Creating an Issue

Include this information:
- **Error message** (full stack trace)
- **Workflow logs** (relevant sections)
- **Configuration** (without sensitive data)
- **Steps to reproduce** the issue
- **Expected vs actual behavior**

### Community Support

- **GitHub Discussions**: For general questions
- **Issues**: For bugs and feature requests
- **Wiki**: For additional documentation and tips

---

**Still having issues?** Create a detailed issue report with logs and we'll help you troubleshoot!
