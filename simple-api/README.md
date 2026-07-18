# Simple REST API

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Endpoints:
- `GET    /items`        — list all items
- `POST   /items`        — create an item
- `GET    /items/{id}`   — get one item
- `PUT    /items/{id}`   — update an item
- `DELETE /items/{id}`   — delete an item
- `GET    /health`       — health check

Docs: http://localhost:8000/docs
