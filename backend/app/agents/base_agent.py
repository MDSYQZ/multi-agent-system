from app.services.llm_service import LLMService

class BaseAgent:

    def __init__(self, name, role, system_prompt):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt

    def execute(self, task):
        prompt = f'''
你是 {self.role}

系统设定：
{self.system_prompt}

当前任务：
{task}
'''

        return LLMService.ask(prompt)
