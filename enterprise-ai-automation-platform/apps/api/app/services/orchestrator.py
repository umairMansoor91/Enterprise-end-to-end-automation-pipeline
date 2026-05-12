from app.schemas.chat import ChatRequest, ChatResponse

class AgentOrchestrator:
    async def route(self, payload: ChatRequest) -> ChatResponse:
        text = payload.message.lower()
        if "book" in text or "schedule" in text:
            agent = "scheduling"
        elif "price" in text or "trial" in text:
            agent = "lead_qualification"
        else:
            agent = "support"
        return ChatResponse(answer="Request received and routed.", routed_agent=agent)
