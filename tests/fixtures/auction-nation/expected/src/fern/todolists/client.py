

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.todos_vm import TodosVm
from .raw_client import AsyncRawTodolistsClient, RawTodolistsClient


OMIT = typing.cast(typing.Any, ...)


class TodolistsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTodolistsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTodolistsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTodolistsClient
        """
        return self._raw_client

    def gettodolists(self, *, request_options: typing.Optional[RequestOptions] = None) -> TodosVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TodosVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.todolists.gettodolists()
        """
        _response = self._raw_client.gettodolists(request_options=request_options)
        return _response.data

    def posttodolist(
        self, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> int:
        """
        Parameters
        ----------
        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.todolists.posttodolist()
        """
        _response = self._raw_client.posttodolist(title=title, request_options=request_options)
        return _response.data

    def puttodolist(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.todolists.puttodolist(
            id_path_param=1,
        )
        """
        _response = self._raw_client.puttodolist(id_path_param, id=id, title=title, request_options=request_options)
        return _response.data

    def deletetodolist(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.todolists.deletetodolist(
            id=1,
        )
        """
        _response = self._raw_client.deletetodolist(id, request_options=request_options)
        return _response.data


class AsyncTodolistsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTodolistsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTodolistsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTodolistsClient
        """
        return self._raw_client

    async def gettodolists(self, *, request_options: typing.Optional[RequestOptions] = None) -> TodosVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TodosVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.todolists.gettodolists()


        asyncio.run(main())
        """
        _response = await self._raw_client.gettodolists(request_options=request_options)
        return _response.data

    async def posttodolist(
        self, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> int:
        """
        Parameters
        ----------
        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.todolists.posttodolist()


        asyncio.run(main())
        """
        _response = await self._raw_client.posttodolist(title=title, request_options=request_options)
        return _response.data

    async def puttodolist(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        title : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.todolists.puttodolist(
                id_path_param=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.puttodolist(
            id_path_param, id=id, title=title, request_options=request_options
        )
        return _response.data

    async def deletetodolist(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int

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
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.todolists.deletetodolist(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletetodolist(id, request_options=request_options)
        return _response.data
