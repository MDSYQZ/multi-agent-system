from app.agents.base_agent import BaseAgent

class AnalyzeAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="数据分析Agent",
            role="数据分析专家",
            system_prompt="负责分析运营数据"
        )
