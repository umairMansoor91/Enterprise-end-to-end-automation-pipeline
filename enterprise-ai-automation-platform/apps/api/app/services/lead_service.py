from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.lead_repository import LeadRepository, WorkflowRepository
from app.schemas.lead import LeadCreate, LeadOut, WorkflowCreate, WorkflowOut

class LeadService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = LeadRepository(session)

    async def list_leads(self) -> list[LeadOut]:
        rows = await self.repo.list_leads()
        return [LeadOut(id=r.id, email=r.email, status=r.status, score=r.score) for r in rows]

    async def create_lead(self, payload: LeadCreate) -> LeadOut:
        row = await self.repo.create_lead(payload)
        return LeadOut(id=row.id, email=row.email, status=row.status, score=row.score)

class WorkflowService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = WorkflowRepository(session)

    async def list_workflows(self) -> list[WorkflowOut]:
        rows = await self.repo.list_workflows()
        return [WorkflowOut(id=r.id, name=r.name, trigger=r.trigger) for r in rows]

    async def create_workflow(self, payload: WorkflowCreate) -> WorkflowOut:
        row = await self.repo.create_workflow(payload)
        return WorkflowOut(id=row.id, name=row.name, trigger=row.trigger)
