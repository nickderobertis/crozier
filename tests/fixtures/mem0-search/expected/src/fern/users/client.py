

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_user import CreateUser
from ..types.create_user_metadata import CreateUserMetadata
from .raw_client import AsyncRawUsersClient, RawUsersClient


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def create(
        self,
        *,
        user_id: str,
        metadata: typing.Optional[CreateUserMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUser:
        """
        Create a new User.

        Parameters
        ----------
        user_id : str

        metadata : typing.Optional[CreateUserMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUser


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.create(
            user_id="user_id",
        )
        """
        _response = self._raw_client.create(user_id=user_id, metadata=metadata, request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        user_id: str,
        metadata: typing.Optional[CreateUserMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateUser:
        """
        Create a new User.

        Parameters
        ----------
        user_id : str

        metadata : typing.Optional[CreateUserMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateUser


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.create(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(user_id=user_id, metadata=metadata, request_options=request_options)
        return _response.data
