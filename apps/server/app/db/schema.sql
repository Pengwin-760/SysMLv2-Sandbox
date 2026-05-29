-- SysML v2 Evaluation Lab Database Schema

-- Events table for tracking user actions
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    event_type TEXT NOT NULL,
    file_path TEXT,
    payload_json TEXT,
    INDEX idx_event_type (event_type),
    INDEX idx_timestamp (timestamp)
);

-- Diagnostics history for tracking parse results over time
CREATE TABLE IF NOT EXISTS diagnostics_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_path TEXT NOT NULL,
    diagnostic_type TEXT NOT NULL,
    severity TEXT NOT NULL CHECK(severity IN ('error', 'warning', 'info')),
    message TEXT NOT NULL,
    line_number INTEGER,
    INDEX idx_file_path (file_path),
    INDEX idx_severity (severity),
    INDEX idx_timestamp (timestamp)
);

-- Pattern notebook for documenting SysML patterns
CREATE TABLE IF NOT EXISTS patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    purpose TEXT,
    sysml_file_path TEXT,
    cameo_equivalent TEXT,
    what_worked TEXT,
    what_was_confusing TEXT,
    questions_for_team TEXT,
    reusable_snippet TEXT,
    tags TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_created_at (created_at)
);

-- Experiments for tracking modeling experiments
CREATE TABLE IF NOT EXISTS experiments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    goal TEXT,
    sysml_file_paths TEXT,
    result_status TEXT CHECK(result_status IN ('planned', 'in_progress', 'successful', 'partially_successful', 'failed', 'unclear')),
    what_worked TEXT,
    issues_found TEXT,
    questions_for_team TEXT,
    next_steps TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_result_status (result_status),
    INDEX idx_created_at (created_at)
);

-- Snippets for reusable SysML code templates
CREATE TABLE IF NOT EXISTS snippets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    body TEXT NOT NULL,
    placeholders_json TEXT,
    tags TEXT,
    source TEXT CHECK(source IN ('official', 'user', 'experimental', 'work-pattern')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_source (source),
    INDEX idx_created_at (created_at)
);
