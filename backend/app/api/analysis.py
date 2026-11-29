from fastapi import APIRouter, HTTPException, status
from scalar_fastapi import get_scalar_api_reference
import json

from app.services.log_analysis_chain import analyze_logs
from app.schemas.incident import LogAnalysisRequest
from app.db.database import retrieve_all, retrieve_by_id

router = APIRouter()


@router.post("/post")
def result(body: LogAnalysisRequest):

    answer = analyze_logs(body.log_text)

    return answer


@router.get("/incidents")
def retrieveall():

    answers = retrieve_all()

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


@router.get("/incident")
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
