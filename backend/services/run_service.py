from core.executor import Executor

class RunService:
    def run(self):
        executor = Executor()
        return executor.run([{"name":"demo","steps":[{"action":"open","target":"https://example.com"}]}])
