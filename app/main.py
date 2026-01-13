from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import books

app = FastAPI(
    title="Book Recommendation API",
    description="API for popular books recommendation",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For testing, allow all origins. For production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(books.router)
