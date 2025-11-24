from fastapi import FastAPI

from src.routers import router as article_router


app = FastAPI(title="Semantic Articles API")
app.include_router(article_router)


@app.get("/health")
def health_check():
	return {"status": "OK"}


if __name__ == '__main__':
	import uvicorn

	uvicorn.run(app, host='0.0.0.0', port=8000)

