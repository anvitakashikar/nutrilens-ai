from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "NutriLens API is running"}