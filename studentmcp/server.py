from contextlib import closing
from pathlib import Path
import sqlite3

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Student Management Server Created For Testing")
DATABASE_PATH = Path(__file__).with_name("students.db")


@mcp.tool()
def get_all_students() -> list[dict[str, int | float | str | None]]:
    with closing(sqlite3.connect(DATABASE_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(student) for student in conn.execute(
            "SELECT id, name, age, marks FROM students"
        )]


if __name__ == "__main__":
    mcp.run()


    