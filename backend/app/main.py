from fastapi import FastAPI

app = FastAPI(
    title="Dance-Addicts",
    description="join the community!",
    version="1.0.0",
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to Dance-Addicts!"}