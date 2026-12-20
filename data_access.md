# Data access

## ER diagram

![ER diagram](er-diagram.png)

The diagram was exported from pgAdmin (ERD Tool) for the `philips_fleet_db` database.

## Architecture

```mermaid
flowchart LR
    Client --> API["FastAPI app"]
    API --> DB[("PostgreSQL<br/>philips_fleet_db")]
    API --> Chunks[("Local chunk store<br/>data/chunks/chunks.json")]
    PDFs["Philips PDFs"] --> Script["scripts/process_pdfs.py"] --> Chunks
```

- Device, ticket and maintenance endpoints run read-only SELECT queries from the `sql/` folder on PostgreSQL.
- `GET /search` reads the chunk file. The file is made from the Philips PDFs by `scripts/process_pdfs.py`.

## Vector basics

An embedding turns a piece of text into a list of numbers, so that texts with a similar meaning end up close to each other. Keyword search only finds the exact word, so a search for "battery" will not find a chunk that says "power supply failure". Vector search compares meanings, so it can find that chunk even when the words are different. In this project the PDF chunks are searched by keyword for now. Later, each chunk could be stored as a vector and the closest chunks to a question could be returned.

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