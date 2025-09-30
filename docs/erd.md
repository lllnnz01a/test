# Wealth Hub ERD

```mermaid
erDiagram
    USER ||--o{ ACCOUNT : owns
    USER ||--o{ GOAL : plans
    INSTITUTION ||--o{ ACCOUNT : hosts
    ACCOUNT ||--o{ TRANSACTION : records
    ACCOUNT ||--o{ HOLDING : tracks
    HOLDING }o--|| PRICE : values

    USER {
        int id PK
        string email
        string full_name
        string hashed_password
        enum role
        string totp_secret
    }
    INSTITUTION {
        int id PK
        string name
        enum type
    }
    ACCOUNT {
        int id PK
        int institution_id FK
        int owner_id FK
        enum kind
        string currency
        string iban_or_ref
        numeric balance
    }
    TRANSACTION {
        int id PK
        int account_id FK
        timestamptz ts
        numeric amount
        string currency
        string description
        string category
        enum type
        string hash
        jsonb raw
    }
    HOLDING {
        int id PK
        int account_id FK
        string asset_symbol
        numeric quantity
        string cost_basis_ccy
        numeric cost_basis_amount
        timestamptz last_sync_ts
    }
    PRICE {
        int id PK
        string asset_symbol
        timestamptz ts
        string price_ccy
        numeric price
    }
    GOAL {
        int id PK
        int owner_id FK
        string name
        numeric target_amount
        date target_date
        text[] tags
    }
```
