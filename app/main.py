from fastapi import FastAPI
from app.routes import books

app = FastAPI(
    title="Book Recommendation API",
    description="API for popular books recommendation",
    version="1.0.0"
)

# Register routes
app.include_router(books.router)
