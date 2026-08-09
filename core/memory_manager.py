import sqlite3
from pathlib import Path


# Database location
DATABASE_PATH = Path("database/memory.db")


def initialize_memory():
    """
    Create the memory database and table if they don't exist.
    """

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_memory(memory):
    """
    Save a memory to the database.
    """

    if not memory:
        return

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO memories (memory) VALUES (?)",
        (memory,)
    )

    connection.commit()
    connection.close()


def get_memories():
    """
    Retrieve all saved memories.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT memory
        FROM memories
        ORDER BY id ASC
    """)

    memories = cursor.fetchall()

    connection.close()

    return [memory[0] for memory in memories]

if __name__ == "__main__":
    initialize_memory()

    save_memory("My name is Voryn.")

    memories = get_memories()

    print("Saved memories:")
    for memory in memories:
        print("-", memory)