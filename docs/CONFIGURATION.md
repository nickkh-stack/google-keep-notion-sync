# Configuration Guide

Advanced configuration options for customizing your Google Keep to Notion sync.

## Configuration Files

### `config/settings.yaml`

Main configuration file with sync settings:

```yaml
google_keep:
  email: "YOUR_GOOGLE_EMAIL"
  password: "YOUR_GOOGLE_APP_PASSWORD"

notion:
  api_key: "YOUR_NOTION_API_KEY"
  database_id: "YOUR_NOTION_DATABASE_ID"

sync:
  label: "ToNotion"  # Optional: Only sync notes with this label
  exclude_archived: true  # Skip archived notes
  max_notes_per_run: 50  # Limit notes processed per sync
```

### `config/logging.yaml`

Logging configuration:

```yaml
version: 1
disable_existing_loggers: false

formatters:
  standard:
    format: '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

handlers:
  console:
    class: logging.StreamHandler
    level: INFO
    formatter: standard

loggers:
  '':
    level: DEBUG
    handlers: [console]
```

## GitHub Actions Configuration

### `.github/workflows/sync.yml`

Workflow configuration options:

#### Sync Frequency

**Every 15 minutes** (default):
```yaml
on:
  schedule:
    - cron: '*/15 * * * *'
```

**Hourly**:
```yaml
on:
  schedule:
    - cron: '0 * * * *'
```

**Daily at 9 AM**:
```yaml
on:
  schedule:
    - cron: '0 9 * * *'
```

**Multiple times per day**:
```yaml
on:
  schedule:
    - cron: '0 9,13,17 * * *'  # 9 AM, 1 PM, 5 PM
```

#### Environment Variables

Add custom environment variables:

```yaml
env:
  SYNC_TIMEOUT: '300'  # 5 minutes
  MAX_RETRIES: '3'
  DEBUG_MODE: 'false'
```

## Notion Database Configuration

### Required Properties

Your Notion database must have these properties:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| **Name** | Title | ✅ | Note title |
| **Content** | Text | ✅ | Note body text |
| **Tags** | Multi-select | ❌ | Google Keep labels |
| **Created** | Created time | ❌ | Sync timestamp |
| **Source** | Select | ❌ | Always "Google Keep" |

### Optional Properties

Add these for enhanced functionality:

#### **Priority** (Select)
Track note importance:
- Options: High, Medium, Low
- Auto-set based on Google Keep colors or labels

#### **Status** (Select)
Track processing status:
- Options: New, In Progress, Done, Archived
- Useful for task management

#### **Original URL** (URL)
Link back to Google Keep:
- Auto-populated with Keep note URL (if available)

#### **Word Count** (Number)
Track note length:
- Auto-calculated from content

### Database Template

Create a new database with this structure:

```
┌─────────────┬──────────────┬─────────────┬──────────────┬─────────────┐
│ Name        │ Content      │ Tags        │ Created      │ Status      │
│ (Title)     │ (Text)       │ (Multi-sel) │ (Created)    │ (Select)    │
├─────────────┼──────────────┼─────────────┼──────────────┼─────────────┤
│ Meeting     │ Discuss Q4   │ Work, Todo  │ Oct 4, 2025  │ New         │
│ Notes       │ goals and... │             │ 2:30 PM      │             │
└─────────────┴──────────────┴─────────────┴──────────────┴─────────────┘
```

## Advanced Sync Options

### Selective Sync by Label

**Sync specific labels only**:
```yaml
sync:
  labels:
    - "ToNotion"
    - "Important"
    - "Work"
```

**Exclude certain labels**:
```yaml
sync:
  exclude_labels:
    - "Personal"
    - "Archive"
```

### Content Filtering

**Skip empty notes**:
```yaml
sync:
  skip_empty_content: true
```

**Minimum content length**:
```yaml
sync:
  min_content_length: 10  # Skip notes shorter than 10 characters
```

**Maximum content length**:
```yaml
sync:
  max_content_length: 5000  # Truncate long notes
```

### Duplicate Handling

**Skip already synced notes** (default):
```yaml
sync:
  skip_synced: true
  sync_label: "synced-to-notion"
```

**Always sync (allow duplicates)**:
```yaml
sync:
  skip_synced: false
```

**Update existing pages**:
```yaml
sync:
  update_existing: true
  match_by: "title"  # or "content_hash"
```

## Custom Sync Logic

### Modify `src/sync_manager.py`

Add custom filtering logic:

```python
def should_sync_note(self, note):
    """Custom logic to determine if a note should be synced."""
    
    # Skip archived notes
    if note.archived:
        return False
    
    # Skip notes older than 30 days
    if (datetime.now() - note.timestamps.created).days > 30:
        return False
    
    # Only sync notes with specific colors
    allowed_colors = ['yellow', 'red', 'blue']
    if note.color.name not in allowed_colors:
        return False
    
    return True
```

### Custom Content Processing

Transform content before syncing:

```python
def process_content(self, content):
    """Process note content before syncing to Notion."""
    
    # Convert bullet points to Notion format
    content = re.sub(r'^- ', '• ', content, flags=re.MULTILINE)
    
    # Add timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    content = f"*Synced from Google Keep on {timestamp}*\n\n{content}"
    
    # Limit length
    if len(content) > 2000:
        content = content[:2000] + "... (truncated)"
    
    return content
```

## Error Handling Configuration

### Retry Logic

```yaml
sync:
  max_retries: 3
  retry_delay: 5  # seconds
  exponential_backoff: true
```

### Error Notifications

**Slack notifications** (add to workflow):
```yaml
- name: Notify on failure
  if: failure()
  uses: 8398a7/action-slack@v3
  with:
    status: failure
    webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

**Email notifications** (GitHub settings):
1. Go to repository Settings
2. Notifications → Email notifications
3. Enable "Send notifications for failed workflows"

## Performance Optimization

### Batch Processing

```yaml
sync:
  batch_size: 10  # Process notes in batches
  batch_delay: 2  # Seconds between batches
```

### Caching

```yaml
sync:
  cache_enabled: true
  cache_duration: 3600  # 1 hour in seconds
```

### Rate Limiting

```yaml
sync:
  rate_limit:
    requests_per_minute: 60
    notion_requests_per_minute: 30
```

## Security Configuration

### Secrets Management

**Required secrets**:
- `GOOGLE_EMAIL`
- `GOOGLE_APP_PASSWORD`
- `NOTION_API_KEY`
- `NOTION_DATABASE_ID`

**Optional secrets**:
- `SYNC_LABEL`
- `SLACK_WEBHOOK`
- `ENCRYPTION_KEY`

### Access Control

**Limit Notion integration permissions**:
1. Go to Notion integration settings
2. Set "Content Capabilities" to minimum required
3. Only share specific databases, not entire workspace

**Repository security**:
1. Enable branch protection
2. Require pull request reviews
3. Enable security alerts

## Monitoring and Logging

### Log Levels

| Level | When to Use |
|-------|-------------|
| `DEBUG` | Development and troubleshooting |
| `INFO` | Normal operation (default) |
| `WARNING` | Potential issues |
| `ERROR` | Sync failures |

### Custom Metrics

Track sync performance:

```python
def log_sync_metrics(self, synced_count, failed_count, duration):
    """Log sync performance metrics."""
    logger.info(f"Sync completed: {synced_count} synced, {failed_count} failed, {duration:.2f}s")
    
    # Optional: Send to monitoring service
    if os.getenv('MONITORING_ENABLED'):
        self.send_metrics({
            'synced_count': synced_count,
            'failed_count': failed_count,
            'duration': duration
        })
```

## Testing Configuration

### Local Testing

Create `config/settings.test.yaml`:
```yaml
google_keep:
  email: "test@example.com"
  password: "test_password"

notion:
  api_key: "test_api_key"
  database_id: "test_database_id"

sync:
  label: "Test"
  max_notes_per_run: 5
```

### Mock Mode

For development without API calls:
```yaml
sync:
  mock_mode: true
  mock_data_file: "tests/mock_notes.json"
```

---

**Need more customization?** Check the source code in `src/` directory or create a feature request!
