from fastapi import APIRouter, HTTPException, Query
from scalar_fastapi import get_scalar_api_reference
import json

from app.services.log_analysis_chain import analyze_logs
from app.schemas.incident import (
    Severity,
    LogAnalysisRequest,
    LogAnalysisResponse,
    IncidentResponse,
    PaginatedIncidentResponse,
)
from app.db.database import retrieve_all, retrieve_by_id, count_all

router = APIRouter()


@router.post("/post", response_model=LogAnalysisResponse)
def result(body: LogAnalysisRequest):

    answer = analyze_logs(body.log_text)

    return answer


@router.get("/incidents", response_model=PaginatedIncidentResponse)
def retrieve_all_incidents(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    severity: Severity | None = None,
):
    answers = retrieve_all(limit, offset, severity)

    incidents = []

    for answer in answers:
        analysis = json.loads(answer[2])

        incidents.append(
            {
                "id": answer[0],
                "log_text": answer[1],
                "analysis": analysis,
                "created_at": answer[3],
            }
        )

    return {
        "items": incidents,
        "total": count_all(severity),
        "limit": limit,
        "offset": offset,
    }


@router.get("/incident", response_model=IncidentResponse)
def retrieve_id(id: int = Query(ge=1)):

    answer = retrieve_by_id(id)

    if answer is None:
        raise HTTPException(status_code=404, detail="Incident not found")

    analysis = json.loads(answer[2])

    return {
        "id": answer[0],
        "log_text": answer[1],
        "analysis": analysis,
        "created_at": answer[3],
    }


@router.get("/scalar", include_in_schema=False)
def scalar():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="scalar API",
    )
