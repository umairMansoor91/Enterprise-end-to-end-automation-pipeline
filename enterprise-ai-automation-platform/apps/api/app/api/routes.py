from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.middleware.auth import require_api_key
from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.lead import LeadCreate, LeadOut, WorkflowCreate, WorkflowOut
from app.services.lead_service import LeadService, WorkflowService
from app.services.orchestrator import AgentOrchestrator

router = APIRouter(prefix="/api/v1", dependencies=[Depends(require_api_key)])
orchestrator = AgentOrchestrator()

@router.post('/chat', response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    return await orchestrator.route(payload)

@router.get('/leads', response_model=list[LeadOut])
async def leads(session: AsyncSession = Depends(get_session)) -> list[LeadOut]:
    return await LeadService(session).list_leads()

@router.post('/leads', response_model=LeadOut)
async def create_lead(payload: LeadCreate, session: AsyncSession = Depends(get_session)) -> LeadOut:
    return await LeadService(session).create_lead(payload)

@router.get('/workflows', response_model=list[WorkflowOut])
async def workflows(session: AsyncSession = Depends(get_session)) -> list[WorkflowOut]:
    return await WorkflowService(session).list_workflows()

@router.post('/workflows', response_model=WorkflowOut)
async def create_workflow(payload: WorkflowCreate, session: AsyncSession = Depends(get_session)) -> WorkflowOut:
    return await WorkflowService(session).create_workflow(payload)

@router.post('/crm/sync')
async def crm_sync(payload: dict) -> dict[str, str]:
    return {"status": "queued", "provider": payload.get("provider", "hubspot")}

@router.get('/analytics')
async def analytics() -> dict[str, int]:
    return {"conversations": 128, "leads": 42}

@router.get('/knowledge-base/search')
async def kb_search(q: str) -> dict[str, object]:
    return {"query": q, "results": [{"title": "Onboarding FAQ", "score": 0.91}]}
