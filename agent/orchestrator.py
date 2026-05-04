from agents.planner import PlannerAgent
from agents.developer import DeveloperAgent
from agents.tester import TesterAgent

class Orchestrator:

    def run(self, feature):
        print("🧠 Planning...")
        plan = PlannerAgent().run(feature)

        print("💻 Development...")
        code = DeveloperAgent().run(plan)

        print("🧪 Testing...")
        tests = TesterAgent().run(code)

        return {
            "plan": plan,
            "code": code,
            "tests": tests
        }