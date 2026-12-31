

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.get_api_users_search_response_item import GetApiUsersSearchResponseItem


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

    def search_users(
        self, *, q: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiUsersSearchResponseItem]:
        """
        Search registered users by email or display name. Excludes the current user. Any authenticated user can access.

        Parameters
        ----------
        q : str
            Search query (matches email or displayName)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiUsersSearchResponseItem]
            Matching users (max 10)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.search_users(
            q="q",
        )
        """
        _response = self._raw_client.search_users(q=q, request_options=request_options)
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

    async def search_users(
        self, *, q: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiUsersSearchResponseItem]:
        """
        Search registered users by email or display name. Excludes the current user. Any authenticated user can access.

        Parameters
        ----------
        q : str
            Search query (matches email or displayName)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiUsersSearchResponseItem]
            Matching users (max 10)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.search_users(
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_users(q=q, request_options=request_options)
        return _response.data
