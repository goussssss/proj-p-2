# Patient Monitoring Assistant

This is my Philips Patient Monitoring Fleet Reliability & Maintenance Intelligence Assistant, built week by week for the Imagineer program.

- **Week 1** is a small FastAPI app that answers questions about products from a CSV file.
- **Week 2** connects that app to a PostgreSQL database with the hospital fleet data, adds APIs for devices, tickets and maintenance, and adds a keyword search over text taken from Philips PDF manuals.

### we need

- PostgreSQL with the `philips_fleet_db` database already created and the 10 tables imported

## Setting it up

```
python -m venv myvenv
source myvenv/Scripts/activate
pip install -r requirement.txt
cp .env.example .env
```

configure `.env` file first

postgres must be running

```
uvicorn app.main:app --reload
```

The interactive docs are at http://127.0.0.1:8000/docs

## Endpoints

From Week 1:

| Method | Path | What it does |
|--------|------|--------------|
| GET | /health | Checks that the app is up |
| GET | /products | Lists the products from the CSV |
| POST | /query | Answers a question about a product |

Added in Week 2:

| Method | Path | What it does |
|--------|------|--------------|
| GET | /devices | Lists devices (`?limit=20`) |
| GET | /devices/{device_id} | Details of one device |
| GET | /devices/model-count | Devices of a model in each hospital (`?model_name=IntelliVue MX40`) |
| GET | /tickets/summary | Ticket counts by status and priority |
| GET | /tickets/by-department | Departments with the most tickets for a model (`?model_name=IntelliVue MX40`) |
| GET | /maintenance/{device_id} | Maintenance history of one device |
| GET | /search | Searches the PDF text (`?keyword=battery is dying`) |

### The example question

The assignment asks: *how many IntelliVue MX40 devices are installed across hospitals, and which departments have the highest service ticket counts?*

I answer it with two calls:

1. `/devices/model-count?model_name=IntelliVue MX40` gives the number of MX40 devices in each hospital.
2. `/tickets/by-department?model_name=IntelliVue MX40` gives the departments with the most tickets for that model, highest first.

A few things to know:
- The model name has to match exactly, but capital letters don't matter.
- The device count includes devices marked as Retired.
- All the database queries only read data. The connection is opened in read-only mode.

## Searching the PDF manuals

The search works on the text of four Philips manuals (the "Essential" ones listed in `data/pdf_links.csv`). To prepare the text, run this once from the project folder:

```
python -m scripts.process_pdfs
```

It downloads the PDFs, pulls out the text page by page, cuts it into chunks of about 1,000 characters and saves them in `data/chunks/chunks.json`. If a download is blocked on your network, save the PDF by hand in `data/pdfs/` as `DOC-01.pdf`, `DOC-02.pdf` and so on, and run the command again.

`/search` takes a word or a sentence. It drops filler words like "is" and "the", then returns up to 10 chunks that contain any of the remaining words.

This is plain word matching, so it has limits. "Battery is dying" will not find a chunk that says "discharged", and common words match a lot of pages. Fixing that needs search by meaning, which is a topic for a later week. There is a short note about it in `docs/data-access.md`.

## Tests

```
python -m pytest -v
python -m behave
```

The tests for the database endpoints need postgreSQL running.
## Artictature diagram
```mermaid
flowchart LR
    Client --> API["FastAPI app"]
    API --> DB[("PostgreSQL<br/>philips_fleet_db")]
    API --> Chunks[("Local chunk store<br/>data/chunks/chunks.json")]
    PDFs["Philips PDFs"] --> Script["scripts/process_pdfs.py"] --> Chunks
```

## Project layout

```
app/
  config/          settings, constants and logging
  dependencies/    opens the read-only database connection
  router/          the endpoints (health, products, query, devices, tickets, maintenance)
  schemas/         the request and response models
  services/        the logic (products, database queries, document search)
sql/               the SQL queries, one file each
scripts/           process_pdfs.py, which turns the PDFs into chunks
data/              products.csv and pdf_links.csv (PDFs and chunks are generated)
docs/              data-access.md with the ER diagram, architecture and vector note
tests/             pytest tests
features/          for integration testing
Dockerfile
```
