from app.agents.content_agent import ContentAgent
from app.agents.analyze_agent import AnalyzeAgent

class Orchestrator:

    def __init__(self):
        self.content_agent = ContentAgent()
        self.analyze_agent = AnalyzeAgent()

    def run(self, user_task):

        analyze_result = self.analyze_agent.execute(user_task)

        content_result = self.content_agent.execute(
            f"基于以下分析结果生成运营方案：\n{analyze_result}"
        )

        return {
            "analysis": analyze_result,
            "content": content_result
        }
