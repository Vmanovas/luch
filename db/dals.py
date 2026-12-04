from db.models import User

from sqlalchemy.ext.asyncio import AsyncSession

from typing import Optional
###########################################################
# BLOCK FOR INTERACTION WITH DATABASE IN BUSINESS CONTEXT #
###########################################################


class UserDAL:
    """Data Access Layer for operating user info"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session

    async def create_user(
        self, name: str,
        surname: str,
        email: str,
        phone: Optional[str] = None
    ) -> User:
        new_user = User(
            name=name,
            surname=surname,
            email=email,
            phone=phone
        )
        self.db_session.add(new_user)
        await self.db_session.flush()
        return new_user
