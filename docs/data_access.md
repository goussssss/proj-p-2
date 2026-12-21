# Data access

## ER diagram
```mermaid
erDiagram
    hospitals ||--o{ departments : "has"
    hospitals ||--o{ devices : "owns"
    departments ||--o{ devices : "holds"
    product_models ||--o{ devices : "is model of"
    devices ||--o{ service_tickets : "raises"
    devices ||--o{ maintenance_records : "has"
    devices ||--o{ device_events : "logs"
    devices ||--o{ downtime_records : "has"
    devices ||--o{ device_configurations : "has"
    service_tickets |o--o{ maintenance_records : "may lead to"
    service_tickets |o--o{ device_events : "may relate to"
    service_tickets |o--o{ downtime_records : "may cause"
    service_tickets ||--o{ engineering_actions : "gets"

    hospitals {
        uuid hospital_id PK
        text hospital_name
        text region
        text hospital_type
        int total_beds
    }
    departments {
        uuid department_id PK
        uuid hospital_id FK
        text department_name
        int bed_capacity
        text criticality_level
    }
    product_models {
        uuid model_id PK
        text model_name
        text product_family
        text device_category
        text manufacturer
        text lifecycle_status
    }
    devices {
        uuid device_id PK
        text serial_number
        uuid model_id FK
        uuid hospital_id FK
        uuid department_id FK
        date installation_date
        date warranty_expiry
        text device_status
        decimal acquisition_cost_usd
    }
    service_tickets {
        uuid ticket_id PK
        uuid device_id FK
        timestamp opened_at
        timestamp closed_at
        text issue_category
        text issue_description
        text priority
        text ticket_status
        text resolution_category
        text root_cause_category
    }
    maintenance_records {
        uuid maintenance_id PK
        uuid device_id FK
        uuid ticket_id FK
        text maintenance_type
        date scheduled_date
        timestamp performed_at
        date next_due_date
        text maintenance_status
        text outcome
        decimal maintenance_cost_usd
    }
    device_events {
        uuid event_id PK
        uuid device_id FK
        timestamp event_timestamp
        text event_code
        text event_category
        text event_severity
        int event_duration_seconds
        text event_description
        uuid ticket_id FK
    }
    downtime_records {
        uuid downtime_id PK
        uuid device_id FK
        uuid ticket_id FK
        timestamp start_time
        timestamp end_time
        text downtime_category
        text downtime_reason
        text operational_impact
        boolean return_to_service_verified
    }
    engineering_actions {
        uuid action_id PK
        uuid ticket_id FK
        timestamp action_timestamp
        text action_type
        text action_description
        text action_result
        text verification_status
        decimal labor_hours
        decimal parts_cost_usd
    }
    device_configurations {
        uuid configuration_id PK
        uuid device_id FK
        text software_version
        text firmware_version
        text network_zone
        text connection_type
        date configuration_date
        date valid_to
    }
```

- Device, ticket and maintenance endpoints run read-only SELECT queries from the `sql/` folder on PostgreSQL.
- `GET /search` reads the chunk file. The file is made from the Philips PDFs by `scripts/process_pdfs.py`.

## Vector basics

## Vector Basics

An embedding is a numerical representation of text. It converts text into a list of numbers called a vector. Text with similar meanings can have similar vector representations.
vector search compares these vectors to find documents or text chunks that are semantically similar to a user's query ,unlike keyword search, it can find relevant information even when the exact words are different.

in this project, pdf documents are extracted into text and divided into smaller chunks. These chunks are stored and searched using keyword matching.
currently, the project does not implement embeddings or vector search they can be considered as a future improvement to support semantic search and improve document retrieval

## Endpoints added in Week 2

| Method | Path | What it does |
|--------|------|--------------|
| GET | /devices?limit=20 | Lists devices |
| GET | /devices/{device_id} | Details of one device |
| GET | /devices/model-count?model_name=IntelliVue MX40 | Devices of a model in each hospital |
| GET | /tickets/summary | Ticket counts by status and priority |
| GET | /tickets/by-department?model_name=IntelliVue MX40 | Departments with the most tickets for a model |
| GET | /maintenance/{device_id} | Maintenance history of a device |
| GET | /search?keyword=battery | Keyword search over the PDF chunks |