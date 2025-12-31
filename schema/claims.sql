CREATE TABLE claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- linkage
    signal_id INTEGER NOT NULL,

    -- identity
    topic TEXT NOT NULL,
    market TEXT NOT NULL,          -- e.g. NFL, NHL, geopolitics
    instrument TEXT NOT NULL,      -- game_id, ticker, region, etc.

    -- claim content
    claim_type TEXT NOT NULL,      -- 'market_distortion', 'lag', 'pace_collapse'
    claim_summary TEXT NOT NULL,   -- plain-language assertion

    -- analyst posture
    hypothesis TEXT,               -- optional: what you think is happening
    counterfactual TEXT,           -- what would prove this wrong

    -- state
    status TEXT NOT NULL DEFAULT 'new',   -- new | reviewed | resolved
    confidence REAL,                      -- analyst confidence (0–1)

    -- resolution
    outcome TEXT,                   -- 'validated', 'invalidated', 'inconclusive'
    resolution_notes TEXT,

    -- audit
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    reviewed_at TEXT,
    resolved_at TEXT,

    FOREIGN KEY(signal_id) REFERENCES signals(id)
);
