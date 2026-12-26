-- One customer, one card. Months are text such as '2026-12'.
CREATE TABLE purchase (
    id     INTEGER PRIMARY KEY,
    item   TEXT NOT NULL,
    amount INTEGER NOT NULL CHECK (amount > 0),
    month  TEXT NOT NULL,
    billed INTEGER NOT NULL DEFAULT 0      -- the closing job's tick mark
);

CREATE TABLE statement (
    id    INTEGER PRIMARY KEY,
    month TEXT NOT NULL UNIQUE
);

CREATE TABLE statement_line (
    statement_id INTEGER NOT NULL REFERENCES statement(id),
    purchase_id  INTEGER NOT NULL REFERENCES purchase(id),
    PRIMARY KEY (statement_id, purchase_id)
);
