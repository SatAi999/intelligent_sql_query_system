from fastapi import FastAPI

from app.routes import query
from app.routes import analytics

app = FastAPI(title="Intelligent Query & Insight Engine")


app.include_router(query.router)
app.include_router(analytics.router)

if __name__ == "__main__":
	import uvicorn
	uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
