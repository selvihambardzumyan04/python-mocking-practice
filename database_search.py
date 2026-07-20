from dataclasses import dataclass

from sqlalchemy import create_engine, text


@dataclass
class User:
    id: int
    name: str
    email: str


DB_URL = "postgresql://postgres:admin@localhost:5432/postgres"


def search_users(query: str) -> list[User]:
    """Finds users whose name contains the given text."""
    engine = create_engine(DB_URL)

    with engine.connect() as con:
        statement = text("SELECT id, name, email FROM users WHERE name LIKE :q")
        statement = statement.bindparams(q="%" + query + "%")
        rs = con.execute(statement)

        users: list[User] = []
        for row in rs.fetchall():
            users.append(User(id=row[0], name=row[1], email=row[2]))

        return users
