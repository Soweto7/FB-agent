class MemoryEngine:
    def __init__(self):
        self.storage = {}

    def save(self, key: str, value: any):
        self.storage[key] = value

    def retrieve(self, key: str):
        return self.storage.get(key)

memory = MemoryEngine()
