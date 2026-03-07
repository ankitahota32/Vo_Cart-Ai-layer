from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import suggest_product
from model import suggest_outfit

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://v0-cart.netlify.app"],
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
    
@app.get("/suggest-outfit")
def get_outfit(product: str):
    return suggest_outfit(product)