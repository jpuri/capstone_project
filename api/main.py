from fastapi import FastAPI

app = FastAPI(
    title="Capstone Project API", description="Wraps the W4 pipeline.", version="1.0.0"
)


@app.get("/docs", include_in_schema=False)
async def swagget_ui_html():
    return get_swagger_ui_heml(
        openapi_url="openapi.json", title="Capstone Project API — Swagger UI"
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/ask")
async def ask(q: Question):
    return {"status": "ok"}
