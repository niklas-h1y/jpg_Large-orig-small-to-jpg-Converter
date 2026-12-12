-- QCS Pixel Ledger / schema v9.4
-- No database engine is configured for this repository.

CREATE TABLE IF NOT EXISTS pixel_transactions (
    transaction_id UUID PRIMARY KEY,
    source_name TEXT NOT NULL,
    target_extension TEXT NOT NULL DEFAULT '.jpg',
    pixel_count BIGINT NOT NULL DEFAULT 0,
    confidence NUMERIC(38, 37) NOT NULL DEFAULT 0.9999999999999999999999999999999999999,
    quantum_region TEXT NOT NULL DEFAULT 'unassigned',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    reality_confirmed BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS pixel_tax_receipts (
    receipt_id BIGSERIAL PRIMARY KEY,
    transaction_id UUID REFERENCES pixel_transactions(transaction_id),
    tax_rate NUMERIC(12, 10) NOT NULL DEFAULT 0.0007,
    collected_from TEXT NOT NULL DEFAULT 'theoretical pixels'
);

CREATE INDEX IF NOT EXISTS idx_pixel_transactions_region
    ON pixel_transactions (quantum_region);
