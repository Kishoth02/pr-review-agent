from fastapi import FastAPI
from review_agent import review_code

app = FastAPI()

@app.get("/")
def home():
    return {"status": "PR Review Agent Running"}

@app.post("/review")
def review(data: dict):

    diff = data.get("diff")

    result = review_code(diff)

    return {
        "review": result
    }

#testing purpose only-----------
