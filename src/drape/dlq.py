from .queue import InMemoryQueue


class DeadLetterQueue(InMemoryQueue):
    """just an inmemory queue we treat specially"""
    pass
