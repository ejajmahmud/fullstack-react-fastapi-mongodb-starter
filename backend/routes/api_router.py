from fastapi import APIRouter
from routes.status_router import status_router
from schemes.hello_world import HelloWorld

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Add your routes to the router instead of directly to app
@api_router.get("/", response_model=HelloWorld)
async def root():
    return HelloWorld()


api_router.include_router(status_router)
