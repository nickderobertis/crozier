

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.list_users_response import ListUsersResponse
from .raw_client import AsyncRawUsersClient, RawUsersClient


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

    def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        Return a paginated list of organization Users.

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.list(
            sort_by="name.desc",
        )
        """
        _response = self._raw_client.list(
            page=page, per_page=per_page, sort_by=sort_by, request_options=request_options
        )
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

    async def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        Return a paginated list of organization Users.

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.list(
                sort_by="name.desc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            page=page, per_page=per_page, sort_by=sort_by, request_options=request_options
        )
        return _response.data
