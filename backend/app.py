from application.cors import configure_cors
from application.lifespan import lifespan
from fastapi import FastAPI
from routes.api_router import api_router
from uvicorn import run

# Create the main app without a prefix
app = FastAPI(lifespan=lifespan)
configure_cors(app)

# Include the router in the main app
app.include_router(api_router)

if __name__ == "__main__":
    run(app, host="127.0.0.1", port=5000)
