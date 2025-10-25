-- SQLite schema for ReceiptBot

-- Create Users table
CREATE TABLE IF NOT EXISTS Users (
    userId INTEGER PRIMARY KEY,
    firstName TEXT,
    surName TEXT,
    username TEXT
);

-- Create Receipts table
CREATE TABLE IF NOT EXISTS Receipts (
    receiptId INTEGER PRIMARY KEY AUTOINCREMENT,
    fileId TEXT NOT NULL,
    userId INTEGER NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    status INTEGER NOT NULL,  -- 0: Pending, 1: Processed, 2: Error
    content TEXT,  -- Extracted text content from the receipt
    FOREIGN KEY (userId) REFERENCES Users(userId)
);