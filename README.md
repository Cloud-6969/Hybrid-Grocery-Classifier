
  # AI-Powered Grocery Classifier UI

  ## Running the code

  Run `npm i` to install the dependencies.

  Run `npm run dev` to start the development server.

  ## Configuration

  Copy `.env.example` to `.env` (frontend) and `backend/.env.example` to
  `backend/.env`, then adjust the values.

  | Variable | Where | Purpose |
  | --- | --- | --- |
  | `VITE_API_BASE_URL` | frontend | Backend base URL (default `http://127.0.0.1:8000`) |
  | `VITE_API_KEY` | frontend | Sent as `X-API-Key` when the backend enforces a key |
  | `DEBUG` | backend | Enables `/docs`, `/redoc`, `/openapi.json` and `/test`. Keep `false` in production |
  | `ALLOWED_ORIGINS` | backend | Comma separated CORS allowlist |
  | `API_KEY` | backend | When set, classification endpoints require a matching `X-API-Key` |
  | `MAX_UPLOAD_BYTES` | backend | Upload size limit (default 10 MB) |
  | `MAX_QUERY_LENGTH` | backend | Max text query length (default 200) |
  | `DATASET_DIR` | backend | Dataset location (default `dataset`) |

  ## Security notes

  - API docs and the `/test` endpoint are only exposed when `DEBUG=true`.
  - Uploads are restricted by MIME type and size, and rejected if they do not
    decode as an image.
  - CORS is restricted to `ALLOWED_ORIGINS` and does not allow credentials.
  - `backend/model/index.pkl` is loaded with `pickle`, which executes arbitrary
    code from the file. Only load index files you built yourself; treat the
    artifact as trusted code, not data.
  - The API has no rate limiting; put it behind a reverse proxy or gateway that
    provides one before exposing it publicly.
