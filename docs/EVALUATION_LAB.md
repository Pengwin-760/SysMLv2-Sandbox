# SysML v2 Evaluation Lab

## Overview

The Evaluation Lab is a companion layer built on top of the SysML v2 Sandbox that helps you measure learning progress, track modeling experiments, document patterns, and build a reusable snippet library.

## Features

### 1. Session Metrics

Track your modeling activity in real-time:
- **Files Opened/Saved/Created** - Monitor your file operations
- **Parse Attempts** - How many times you've validated models
- **Diagnostics Count** - Errors and warnings encountered
- **Clean Parse Ratio** - Success rate of your model validations

### 2. Workspace Summary

Get an overview of your workspace content:
- Total `.sysml` and `.kerml` files
- Packages, parts, requirements, connections, actions found
- Approximate complexity score
- Note: Uses lightweight parser, not full semantic validation

### 3. Pattern Notebook

Document SysML v2 patterns you discover:
- **Title & Category** - Name and classify your patterns
- **Purpose** - What problem does this pattern solve?
- **Cameo Equivalent** - How would you do this in Cameo/SysML v1?
- **What Worked** - Success notes
- **What Was Confusing** - Pain points and unclear syntax
- **Questions for Team** - Things to discuss with colleagues
- **Reusable Snippet** - Save the pattern as a template

Categories include: package, part, requirement, interface, connection, action, behavior, verification, parametric

### 4. Experiment Tracker

Track modeling experiments and their outcomes:
- **Title & Goal** - What are you trying to accomplish?
- **Status** - planned, in_progress, successful, partially_successful, failed, unclear
- **What Worked** - Successful approaches
- **Issues Found** - Problems encountered
- **Questions for Team** - Discussion topics
- **Next Steps** - Follow-up actions

### 5. Snippet Library

Reusable SysML v2 code templates with placeholders:
- **Categories** - package, import, part_definition, part_usage, requirement, action, documentation, interface, mission
- **Placeholders** - Use `{{variableName}}` syntax for customization
- **Sources** - official (from SysML-v2-Release), user (custom), experimental, work-pattern

Example snippet:
```sysml
package {{packageName}} {
    import ScalarValues::*;

    part def {{partDefName}} {
        attribute {{attributeName}};
    }
}
```

### 6. Event Logging

The lab automatically logs key events:
- file_opened, file_saved, file_created
- translate_requested, diagnostics_returned
- snippet_rendered, pattern_created, experiment_created

This enables session metrics and analytics.

## How It Works

### Backend
- **SQLite Database** - All lab data stored locally in `sysmlv2_lab.db`
- **FastAPI Endpoints** - REST API at `/api/lab/*`
- **Services** - EventService, PatternService, ExperimentService, SnippetService, WorkspaceAnalysisService

### Frontend
- **React Components** - Integrated into main App.tsx
- **Toggle Button** - Switch between Editor and Evaluation Lab views
- **Tabs** - Metrics, Patterns, Experiments, Snippets

### Database Tables
- `events` - User action log
- `diagnostics_history` - Parse result history
- `patterns` - Pattern notebook entries
- `experiments` - Experiment tracker entries
- `snippets` - Template library

## Usage

### Accessing the Lab

1. Start the application (backend + frontend)
2. Click the **"Evaluation Lab"** button in the header
3. Switch between tabs: Metrics, Patterns, Experiments, Snippets

### Creating a Pattern

1. Go to the **Patterns** tab
2. Click **"New Pattern"** (future: add create button)
3. Fill in:
   - Title (e.g., "Basic Part with Attribute")
   - Category (e.g., "part_definition")
   - Purpose, what worked, what was confusing
   - Optionally link to a `.sysml` file
4. Save and it appears in your pattern list

### Creating an Experiment

1. Go to the **Experiments** tab
2. Click **"New Experiment"**
3. Fill in:
   - Title (e.g., "Test hierarchical requirements")
   - Goal (e.g., "Verify nested requirement syntax")
   - Status (default: planned)
4. Update status as you progress
5. Document what worked and issues found

### Using Snippets

1. Go to the **Snippets** tab
2. Browse available templates
3. Click a snippet to see placeholders
4. Fill in placeholder values (future: add render UI)
5. Copy rendered snippet to editor

### Viewing Metrics

1. Go to the **Metrics** tab
2. See session metrics (files, parses, diagnostics)
3. See workspace summary (packages, parts, requirements)
4. Note: Metrics are approximate based on lightweight parser

## API Endpoints

### Events & Metrics
- `POST /api/lab/events` - Log an event
- `GET /api/lab/metrics/session?hours_ago=8` - Get session metrics
- `GET /api/lab/metrics/workspace` - Get workspace summary

### Patterns
- `GET /api/lab/patterns` - List patterns
- `POST /api/lab/patterns` - Create pattern
- `GET /api/lab/patterns/{id}` - Get pattern
- `PUT /api/lab/patterns/{id}` - Update pattern
- `DELETE /api/lab/patterns/{id}` - Delete pattern

### Experiments
- `GET /api/lab/experiments` - List experiments
- `POST /api/lab/experiments` - Create experiment
- `GET /api/lab/experiments/{id}` - Get experiment
- `PUT /api/lab/experiments/{id}` - Update experiment
- `DELETE /api/lab/experiments/{id}` - Delete experiment

### Snippets
- `GET /api/lab/snippets` - List snippets
- `POST /api/lab/snippets` - Create snippet
- `POST /api/lab/snippets/render` - Render snippet with values

## Database Location

The SQLite database is stored at:
```
/home/wsl-user/projects/sysmlv2-sandbox/sysmlv2_lab.db
```

To inspect or backup:
```bash
# View with sqlite3
sqlite3 sysmlv2_lab.db ".tables"
sqlite3 sysmlv2_lab.db "SELECT * FROM patterns;"

# Backup
cp sysmlv2_lab.db sysmlv2_lab_backup.db
```

## Limitations

### Current
- **Lightweight Parser Only** - Metrics use the MVP parser, not official SysML v2 tooling
- **Approximate Metrics** - Complexity scores are rough estimates
- **Local Only** - No cloud sync or team collaboration
- **Basic UI** - Forms and create/edit UIs are simplified
- **No Requirements Traceability** - Saved for future phase

### Future Enhancements
- Integration with official SysML v2 Pilot Implementation
- Export patterns/experiments as reports
- Import/export snippet libraries
- Team collaboration features
- Advanced analytics and charts
- Git diff integration
- Requirements traceability matrix

## Best Practices

### Pattern Documentation
- Document patterns as you discover them, not just at the end
- Include both successes and confusions
- Link to actual `.sysml` files when possible
- Use consistent category names

### Experiment Tracking
- Create experiments before starting, not after
- Update status regularly
- Document negative results too (they're valuable!)
- Link experiments to specific files

### Snippet Library
- Test snippets before saving
- Use descriptive placeholder names
- Tag snippets for easy search (future)
- Source `official` snippets from SysML-v2-Release examples

### Metrics
- Check metrics periodically to see learning progress
- Clean parse ratio shows understanding improvement
- Complexity score is a rough guide, not absolute truth
- Use metrics to identify files that need cleanup

## Troubleshooting

### Database Not Created
- Check backend logs for initialization errors
- Ensure workspace directory permissions are correct
- Manually run: `sqlite3 sysmlv2_lab.db < apps/server/app/db/schema.sql`

### Metrics Show Zero
- Wait for the database to initialize
- Perform some actions (open file, save, validate)
- Refresh the Evaluation Lab page
- Check backend logs for event logging errors

### Snippets Not Loading
- Ensure backend started successfully
- Check database was seeded with starter snippets
- Look for errors in browser console
- Verify `/api/lab/snippets` endpoint returns data

## Integration with Main Sandbox

The Evaluation Lab enhances the main sandbox without replacing any features:
- **Editor** - Still the primary interface for `.sysml` files
- **File Manager** - Still handles file operations
- **Model Viewer** - Still shows outline/graph/diagnostics
- **Example Browser** - Still accesses SysML-v2-Release

The lab adds:
- **Session tracking** - See how much you've been working
- **Pattern documentation** - Remember what you learned
- **Experiment tracking** - Plan and record experiments
- **Snippet library** - Speed up common tasks

## Summary

The Evaluation Lab transforms the SysML v2 Sandbox into a learning and experimentation platform. It helps you:
- **Measure** your modeling activity and progress
- **Document** patterns and insights
- **Track** experiments systematically
- **Build** a personal snippet library
- **Reflect** on what works and what's confusing

All data stays local, private, and under your control.
