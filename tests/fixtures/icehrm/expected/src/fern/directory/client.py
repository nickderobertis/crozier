

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDirectoryClient, RawDirectoryClient


OMIT = typing.cast(typing.Any, ...)


class DirectoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDirectoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDirectoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDirectoryClient
        """
        return self._raw_client

    def get_staff_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.directory.get_staff_list()
        """
        _response = self._raw_client.get_staff_list(request_options=request_options)
        return _response.data

    def search_staff_directory(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        page: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Search and filter staff directory with pagination

        Parameters
        ----------
        search : typing.Optional[str]

        department : typing.Optional[int]

        job_title : typing.Optional[int]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.directory.search_staff_directory()
        """
        _response = self._raw_client.search_staff_directory(
            search=search,
            department=department,
            job_title=job_title,
            page=page,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_random_staff_members(
        self, *, limit: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.directory.get_random_staff_members()
        """
        _response = self._raw_client.get_random_staff_members(limit=limit, request_options=request_options)
        return _response.data


class AsyncDirectoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDirectoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDirectoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDirectoryClient
        """
        return self._raw_client

    async def get_staff_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.directory.get_staff_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_staff_list(request_options=request_options)
        return _response.data

    async def search_staff_directory(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        page: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Search and filter staff directory with pagination

        Parameters
        ----------
        search : typing.Optional[str]

        department : typing.Optional[int]

        job_title : typing.Optional[int]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.directory.search_staff_directory()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_staff_directory(
            search=search,
            department=department,
            job_title=job_title,
            page=page,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_random_staff_members(
        self, *, limit: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.directory.get_random_staff_members()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_random_staff_members(limit=limit, request_options=request_options)
        return _response.data
