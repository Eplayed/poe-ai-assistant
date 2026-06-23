from fastapi import APIRouter, Depends, Query

from app.core.config import Settings, get_settings
from app.services.p2_data import P2DataService

router = APIRouter(prefix="/data", tags=["p2-data"])


def get_p2_service(settings: Settings = Depends(get_settings)) -> P2DataService:
    return P2DataService(settings.p2_database_release_dir)


@router.get("/summary")
def release_summary(service: P2DataService = Depends(get_p2_service)):
    return service.get_release_summary()


@router.get("/ladder")
def ladder_summary(
    limit: int = Query(default=8, ge=1, le=30),
    service: P2DataService = Depends(get_p2_service),
):
    return service.get_ladder_summary(limit=limit)


@router.get("/skills/search")
def search_skills(
    q: str = Query(min_length=1),
    limit: int = Query(default=10, ge=1, le=30),
    service: P2DataService = Depends(get_p2_service),
):
    return {"query": q, "items": service.search_skill_builds(q, limit=limit)}


@router.get("/equipment/search")
def search_equipment(
    q: str = Query(min_length=1),
    limit: int = Query(default=10, ge=1, le=30),
    service: P2DataService = Depends(get_p2_service),
):
    return {"query": q, "items": service.search_equipment_builds(q, limit=limit)}


@router.get("/economy")
def economy_summary(
    limit_sections: int = Query(default=6, ge=1, le=20),
    service: P2DataService = Depends(get_p2_service),
):
    return service.get_economy_summary(limit_sections=limit_sections)
