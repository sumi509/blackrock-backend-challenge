from fastapi import FastAPI
from app.routers import transactions, validation, returns, performance

app = FastAPI(title="BlackRock Backend Challenge")


BASE_PATH = "/blackrock/challenge/v1"

app.include_router(transactions.router, prefix=BASE_PATH)
app.include_router(validation.router, prefix=BASE_PATH)
app.include_router(returns.router, prefix=BASE_PATH)
app.include_router(performance.router, prefix=BASE_PATH)