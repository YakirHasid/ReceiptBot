-- Create Users table
CREATE TABLE Users (
    userId BIGINT PRIMARY KEY,
    firstName NVARCHAR(255),
    surName NVARCHAR(255),
    username NVARCHAR(255)
);

-- Create Receipts table
CREATE TABLE Receipts (
    receiptId INT IDENTITY(1,1) PRIMARY KEY,
    fileId NVARCHAR(255) NOT NULL,
    userId BIGINT NOT NULL,
    timestamp DATETIME NOT NULL,
    status INT NOT NULL,  -- 0: Pending, 1: Processed, 2: Error
    content NVARCHAR(MAX),  -- Extracted text content from the receipt
    FOREIGN KEY (userId) REFERENCES Users(userId)
);