from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.entities import Lead, Workflow
from app.schemas.lead import LeadCreate, WorkflowCreate

class LeadRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_leads(self) -> list[Lead]:
        result = await self.session.execute(select(Lead).order_by(Lead.id.desc()).limit(50))
        return list(result.scalars().all())

    async def create_lead(self, payload: LeadCreate) -> Lead:
        lead = Lead(
            organization_id=payload.organization_id,
            email=str(payload.email),
            status=payload.status,
            score=payload.score,
        )
        self.session.add(lead)
        await self.session.commit()
        await self.session.refresh(lead)
        return lead

class WorkflowRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_workflows(self) -> list[Workflow]:
        result = await self.session.execute(select(Workflow).order_by(Workflow.id.desc()).limit(50))
        return list(result.scalars().all())

    async def create_workflow(self, payload: WorkflowCreate) -> Workflow:
        workflow = Workflow(
            organization_id=payload.organization_id,
            name=payload.name,
            trigger=payload.trigger,
            definition=payload.definition,
        )
        self.session.add(workflow)
        await self.session.commit()
        await self.session.refresh(workflow)
        return workflow
