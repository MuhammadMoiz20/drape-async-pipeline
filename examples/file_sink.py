from drape.task import Task

class FileSink:
    def __init__(self, path):
        self.path = path

    async def __call__(self, task: Task):
        with open(self.path, "a") as f:
            f.write(str(task.payload) + "\n")
