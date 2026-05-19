from app.agents.base_agent import BaseAgent

class ContentAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="内容生成Agent",
            role="高级内容运营专家",
            system_prompt="负责生成高质量运营内容"
        )
