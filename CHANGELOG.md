# Changelog

## Phase 4: Polish and documentation
- Added data quality checks to the transform step (missing and impossible values are dropped)
- Added `docs/troubleshooting.md`, `sql/analysis_queries.sql` and `sql/schema.sql`
- Added a LICENSE, a Future Improvements section and a Documentation section to the README
- Pinned dependency versions in `requirements.txt`
- Added retries with backoff to the API fetch step after a scheduled run failed with a read timeout
- Added a `Dockerfile` and `.dockerignore` as a Docker practice exercise (the pipeline itself still runs locally)
- Added a troubleshooting entry for the `ReadTimeout` failure

## Phase 3: Testing and sample data
- Added pytest tests for the transform step, the fetch step (mocked API) and `config.yaml`
- Split the transform logic into small testable functions
- Added `sample_data/` and stopped tracking the generated `data/` folder
- Added `docs/architecture.md` and `docs/data_dictionary.md`

## Phase 2: Automation and dashboard
- Scheduled the pipeline to run every hour with Windows Task Scheduler
- Grew from 3 to 8 cities
- Built the Streamlit dashboard: city details, city comparison, date range filter, last-updated timestamp
- Added dashboard screenshots to the README

## Phase 1: Core pipeline
- Set up the project structure, virtual environment and PostgreSQL connection through `.env`
- Fetch weather from the Open-Meteo API and save raw JSON
- Clean the data with pandas and load it into PostgreSQL without duplicates
- Added `run_pipeline.py` to run all steps with one command