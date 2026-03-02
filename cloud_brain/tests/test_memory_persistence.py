import os
import pytest
from memory import MemoryEngine

def test_memory_persistence():
    db_file = "test_memory.db"
    if os.path.exists(db_file):
        os.remove(db_file)

    engine = MemoryEngine(db_file)
    engine.save("test_key", {"data": 123})

    # Re-instantiate to test persistence
    engine2 = MemoryEngine(db_file)
    result = engine2.retrieve("test_key")

    assert result == {"data": 123}
    os.remove(db_file)
