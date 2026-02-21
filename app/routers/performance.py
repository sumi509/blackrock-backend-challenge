from fastapi import APIRouter
from app.services.performance_service import get_performance_metrics

router = APIRouter()


@router.get("/performance")
def performance():
    return get_performance_metrics()