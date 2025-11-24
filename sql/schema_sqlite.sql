CREATE TABLE IF NOT EXISTS shipments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- Basic fields
    invoice_date TEXT,
    year INTEGER,
    month INTEGER,

    -- HSN details
    hsn_code TEXT,
    hsn_description_raw TEXT,
    description_clean TEXT,

    -- Units & quantities
    quantity_raw TEXT,
    standard_unit TEXT,
    quantity_standardized REAL,

    -- Values
    value_raw TEXT,
    value_cleaned REAL,
    value_in_inr REAL,

    -- Parsed fields
    item_category TEXT,
    item_subcategory TEXT,
    material TEXT,
    grade TEXT,
    package_type TEXT,

    -- Engineered features
    value_per_unit REAL,
    log_value REAL,
    category_avg_value REAL,
    category_value_ratio REAL,

    -- Metadata
    source_file TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);
