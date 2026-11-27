from typing import Annotated

from fastapi import Depends

from application.src.db.database import Database

__all__ = ("DatabaseDep", )


def get_database() -> Database:
    return Database()


DatabaseDep = Annotated[Database, Depends(get_database)]
