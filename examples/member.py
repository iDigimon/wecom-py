"""Read a member with either the synchronous or the asynchronous API."""

import asyncio
import sys
from os import environ

from wecom_py import Client
from wecom_py.aio_api.user import UserAPI as AsyncUserAPI
from wecom_py.api.user import UserAPI
from wecom_py.models.user import GetResponse


def read_member() -> GetResponse:
    """Read a member using credentials supplied through the environment.

    Returns:
        Member fields visible to the application.
    """
    with Client(app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]) as client:
        return UserAPI(client).get(user_id=environ["USER_ID"])


async def read_member_async() -> GetResponse:
    """Read a member using the asynchronous transport.

    Returns:
        Member fields visible to the application.
    """
    async with Client(
        app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]
    ) as client:
        return await AsyncUserAPI(client).get(user_id=environ["USER_ID"])


if __name__ == "__main__":
    if "--async" in sys.argv:
        asyncio.run(read_member_async())
    else:
        read_member()
    print("已读取成员资料。")
