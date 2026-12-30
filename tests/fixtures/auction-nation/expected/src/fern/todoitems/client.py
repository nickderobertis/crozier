

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTodoitemsClient, RawTodoitemsClient


OMIT = typing.cast(typing.Any, ...)


class TodoitemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTodoitemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTodoitemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTodoitemsClient
        """
        return self._raw_client

    def posttodoitem(
        self,
        *,
        list_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> int:
        """
        Parameters
        ----------
        list_id : typing.Optional[int]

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
        client.todoitems.posttodoitem()
        """
        _response = self._raw_client.posttodoitem(list_id=list_id, title=title, request_options=request_options)
        return _response.data

    def puttodoitem(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        list_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        done: typing.Optional[bool] = OMIT,
        priority: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        list_id : typing.Optional[int]

        title : typing.Optional[str]

        done : typing.Optional[bool]

        priority : typing.Optional[int]

        note : typing.Optional[str]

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
        client.todoitems.puttodoitem(
            id_path_param=1,
        )
        """
        _response = self._raw_client.puttodoitem(
            id_path_param,
            id=id,
            list_id=list_id,
            title=title,
            done=done,
            priority=priority,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def deletetodoitem(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.todoitems.deletetodoitem(
            id=1,
        )
        """
        _response = self._raw_client.deletetodoitem(id, request_options=request_options)
        return _response.data


class AsyncTodoitemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTodoitemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTodoitemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTodoitemsClient
        """
        return self._raw_client

    async def posttodoitem(
        self,
        *,
        list_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> int:
        """
        Parameters
        ----------
        list_id : typing.Optional[int]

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
            await client.todoitems.posttodoitem()


        asyncio.run(main())
        """
        _response = await self._raw_client.posttodoitem(list_id=list_id, title=title, request_options=request_options)
        return _response.data

    async def puttodoitem(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        list_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        done: typing.Optional[bool] = OMIT,
        priority: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        list_id : typing.Optional[int]

        title : typing.Optional[str]

        done : typing.Optional[bool]

        priority : typing.Optional[int]

        note : typing.Optional[str]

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
            await client.todoitems.puttodoitem(
                id_path_param=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.puttodoitem(
            id_path_param,
            id=id,
            list_id=list_id,
            title=title,
            done=done,
            priority=priority,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def deletetodoitem(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.todoitems.deletetodoitem(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletetodoitem(id, request_options=request_options)
        return _response.data
