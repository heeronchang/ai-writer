-- user
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(255),
    api_key VARCHAR(100) UNIQUE,
    balance DECIMAL(10,4) DEFAULT 10.0000,
    status INT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    deleted_at DATETIME
);

-- record
CREATE TABLE usage_records (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT,
    total_tokens INT,
    cost DECIMAL(10,6),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_user_delete (user_id, deleted_at)
);