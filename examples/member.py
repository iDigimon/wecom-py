"""Read a member with either the synchronous or the asynchronous API."""

import asyncio
import sys
from os import environ

from wecom_py import AsyncClient, Client
from wecom_py.models.user import GetResponse


def read_member() -> GetResponse:
    """Read a member using credentials supplied through the environment.

    Returns:
        Member fields visible to the application.
    """
    with Client(corp_id=environ["CORPID"], secret=environ["APP_SECRET"]) as client:
        return client.user.get(user_id=environ["USER_ID"])


async def read_member_async() -> GetResponse:
    """Read a member using the asynchronous transport.

    Returns:
        Member fields visible to the application.
    """
    async with AsyncClient(
        corp_id=environ["CORPID"], secret=environ["APP_SECRET"]
    ) as client:
        return await client.user.get(user_id=environ["USER_ID"])


if __name__ == "__main__":
    if "--async" in sys.argv:
        asyncio.run(read_member_async())
    else:
        read_member()
    print("已读取成员资料。")
