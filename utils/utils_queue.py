import asyncio
class AsyncQueueManager:
    def __init__(self):
        self.todo_queue = asyncio.Queue()
        self.completed_set = set()

    async def add_to_todo(self, url):
        if url not in self.completed_set:
            await self.todo_queue.put(url)

    async def get_from_todo(self):
        if self.todo_queue.empty():
            return None
        return await self.todo_queue.get()

    async def mark_completed(self, url):
        self.completed_set.add(url)

    def is_todo_empty(self):
        return self.todo_queue.empty()

    def get_completed_count(self):
        return len(self.completed_set)
