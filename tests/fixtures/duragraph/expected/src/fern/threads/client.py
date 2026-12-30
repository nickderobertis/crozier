

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.copy_thread_response import CopyThreadResponse
from ..types.count_response import CountResponse
from ..types.create_thread_response import CreateThreadResponse
from ..types.list_threads_response import ListThreadsResponse
from ..types.message_response import MessageResponse
from ..types.thread_response import ThreadResponse
from .raw_client import AsyncRawThreadsClient, RawThreadsClient
from .types.add_message_request_role import AddMessageRequestRole


OMIT = typing.cast(typing.Any, ...)


class ThreadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawThreadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawThreadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawThreadsClient
        """
        return self._raw_client

    def list_threads(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListThreadsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListThreadsResponse
            List of threads

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.list_threads()
        """
        _response = self._raw_client.list_threads(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def create_thread(
        self,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateThreadResponse:
        """
        Parameters
        ----------
        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateThreadResponse
            Thread created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.create_thread()
        """
        _response = self._raw_client.create_thread(metadata=metadata, request_options=request_options)
        return _response.data

    def search_threads(
        self,
        *,
        status: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListThreadsResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListThreadsResponse
            Search results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.search_threads()
        """
        _response = self._raw_client.search_threads(
            status=status, metadata=metadata, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def count_threads(
        self,
        *,
        status: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Count result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.count_threads()
        """
        _response = self._raw_client.count_threads(status=status, metadata=metadata, request_options=request_options)
        return _response.data

    def get_thread(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadResponse
            Thread found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.get_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.get_thread(thread_id, request_options=request_options)
        return _response.data

    def delete_thread(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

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
        client.threads.delete_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.delete_thread(thread_id, request_options=request_options)
        return _response.data

    def update_thread(
        self,
        thread_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadResponse
            Thread updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.update_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.update_thread(thread_id, metadata=metadata, request_options=request_options)
        return _response.data

    def add_message(
        self,
        thread_id: str,
        *,
        role: AddMessageRequestRole,
        content: str,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        role : AddMessageRequestRole

        content : str

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Message added

        Examples
        --------
        from fern.threads import AddMessageRequestRole

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.add_message(
            thread_id="thread_id",
            role=AddMessageRequestRole.USER,
            content="content",
        )
        """
        _response = self._raw_client.add_message(
            thread_id, role=role, content=content, metadata=metadata, request_options=request_options
        )
        return _response.data

    def copy_thread(
        self,
        thread_id: str,
        *,
        checkpoint_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CopyThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CopyThreadResponse
            Thread copied

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.threads.copy_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.copy_thread(
            thread_id, checkpoint_id=checkpoint_id, request_options=request_options
        )
        return _response.data


class AsyncThreadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawThreadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawThreadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawThreadsClient
        """
        return self._raw_client

    async def list_threads(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListThreadsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListThreadsResponse
            List of threads

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.list_threads()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_threads(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    async def create_thread(
        self,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateThreadResponse:
        """
        Parameters
        ----------
        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateThreadResponse
            Thread created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.create_thread()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_thread(metadata=metadata, request_options=request_options)
        return _response.data

    async def search_threads(
        self,
        *,
        status: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListThreadsResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListThreadsResponse
            Search results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.search_threads()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_threads(
            status=status, metadata=metadata, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def count_threads(
        self,
        *,
        status: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Count result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.count_threads()


        asyncio.run(main())
        """
        _response = await self._raw_client.count_threads(
            status=status, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def get_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadResponse
            Thread found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.get_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thread(thread_id, request_options=request_options)
        return _response.data

    async def delete_thread(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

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
            await client.threads.delete_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_thread(thread_id, request_options=request_options)
        return _response.data

    async def update_thread(
        self,
        thread_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadResponse
            Thread updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.update_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_thread(thread_id, metadata=metadata, request_options=request_options)
        return _response.data

    async def add_message(
        self,
        thread_id: str,
        *,
        role: AddMessageRequestRole,
        content: str,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        role : AddMessageRequestRole

        content : str

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Message added

        Examples
        --------
        import asyncio

        from fern.threads import AddMessageRequestRole

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.add_message(
                thread_id="thread_id",
                role=AddMessageRequestRole.USER,
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_message(
            thread_id, role=role, content=content, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def copy_thread(
        self,
        thread_id: str,
        *,
        checkpoint_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CopyThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CopyThreadResponse
            Thread copied

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.threads.copy_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.copy_thread(
            thread_id, checkpoint_id=checkpoint_id, request_options=request_options
        )
        return _response.data
