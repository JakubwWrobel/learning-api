from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, items

app = FastAPI(
    title="Learning API",
    description="A simple REST API for learning purposes",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(items.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Learning API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/debug/users")
def get_all_users():
    import auth
    return {"users": list(auth.users_db.values())}


@app.get("/debug/items")
def get_all_items():
    import auth
    return {"items": list(auth.items_db.values())}
