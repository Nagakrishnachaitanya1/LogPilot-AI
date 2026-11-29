from fastapi import APIRouter, HTTPException, status
from scalar_fastapi import get_scalar_api_reference
import json

from app.services.log_analysis_chain import analyze_logs
from app.schemas.incident import (
    LogAnalysisRequest,
    LogAnalysisResponse,
    IncidentResponse,
)
from app.db.database import retrieve_all, retrieve_by_id

router = APIRouter()


@router.post("/post", response_model=LogAnalysisResponse)
def result(body: LogAnalysisRequest):

    answer = analyze_logs(body.log_text)

    return answer


@router.get("/incidents", response_model=list[IncidentResponse])
def retrieveall(limit: int = 10, offset: int = 0):

    answers = retrieve_all(limit, offset)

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

    return incidents


@router.get("/incident", response_model=IncidentResponse)
def retrive_id(id: int):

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

    # return answer


@router.get("/scalar", include_in_schema=False)
def scalar():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="scalar API",
    )
