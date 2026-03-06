from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import suggest_product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/suggest")
def suggest(product: str):

    suggestion = suggest_product(product.lower())

    return {
        "product": product,
        "suggestion": suggestion
    }