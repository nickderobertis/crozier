

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.message_read import MessageRead
from ..types.message_response_output import MessageResponseOutput
from ..types.page_transaction_table import PageTransactionTable
from ..types.vertex_build_map_model import VertexBuildMapModel
from .raw_client import AsyncRawMonitorClient, RawMonitorClient
from .types.message_update_properties import MessageUpdateProperties


OMIT = typing.cast(typing.Any, ...)


class MonitorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMonitorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMonitorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMonitorClient
        """
        return self._raw_client

    def get_vertex_builds(
        self, *, flow_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VertexBuildMapModel:
        """
        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VertexBuildMapModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.get_vertex_builds(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.get_vertex_builds(flow_id=flow_id, request_options=request_options)
        return _response.data

    def delete_vertex_builds(self, *, flow_id: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        flow_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.delete_vertex_builds(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.delete_vertex_builds(flow_id=flow_id, request_options=request_options)
        return _response.data

    def get_message_sessions(
        self, *, flow_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        flow_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.get_message_sessions()
        """
        _response = self._raw_client.get_message_sessions(flow_id=flow_id, request_options=request_options)
        return _response.data

    def get_messages(
        self,
        *,
        flow_id: typing.Optional[str] = None,
        session_id: typing.Optional[str] = None,
        sender: typing.Optional[str] = None,
        sender_name: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MessageResponseOutput]:
        """
        Parameters
        ----------
        flow_id : typing.Optional[str]

        session_id : typing.Optional[str]

        sender : typing.Optional[str]

        sender_name : typing.Optional[str]

        order_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MessageResponseOutput]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.get_messages()
        """
        _response = self._raw_client.get_messages(
            flow_id=flow_id,
            session_id=session_id,
            sender=sender,
            sender_name=sender_name,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    def delete_messages(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.delete_messages(
            request=["string"],
        )
        """
        _response = self._raw_client.delete_messages(request=request, request_options=request_options)
        return _response.data

    def update_message(
        self,
        message_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        sender: typing.Optional[str] = OMIT,
        sender_name: typing.Optional[str] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        edit: typing.Optional[bool] = OMIT,
        error: typing.Optional[bool] = OMIT,
        properties: typing.Optional[MessageUpdateProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageRead:
        """
        Parameters
        ----------
        message_id : str

        text : typing.Optional[str]

        sender : typing.Optional[str]

        sender_name : typing.Optional[str]

        session_id : typing.Optional[str]

        files : typing.Optional[typing.Sequence[str]]

        edit : typing.Optional[bool]

        error : typing.Optional[bool]

        properties : typing.Optional[MessageUpdateProperties]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.update_message(
            message_id="message_id",
        )
        """
        _response = self._raw_client.update_message(
            message_id,
            text=text,
            sender=sender,
            sender_name=sender_name,
            session_id=session_id,
            files=files,
            edit=edit,
            error=error,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def update_session_id(
        self, old_session_id: str, *, new_session_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MessageResponseOutput]:
        """
        Parameters
        ----------
        old_session_id : str

        new_session_id : str
            The new session ID to update to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MessageResponseOutput]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.update_session_id(
            old_session_id="old_session_id",
            new_session_id="new_session_id",
        )
        """
        _response = self._raw_client.update_session_id(
            old_session_id, new_session_id=new_session_id, request_options=request_options
        )
        return _response.data

    def delete_messages_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        session_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.delete_messages_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.delete_messages_session(session_id, request_options=request_options)
        return _response.data

    def get_transactions(
        self,
        *,
        flow_id: str,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageTransactionTable:
        """
        Parameters
        ----------
        flow_id : str

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageTransactionTable
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitor.get_transactions(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.get_transactions(
            flow_id=flow_id, page=page, size=size, request_options=request_options
        )
        return _response.data


class AsyncMonitorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMonitorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMonitorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMonitorClient
        """
        return self._raw_client

    async def get_vertex_builds(
        self, *, flow_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VertexBuildMapModel:
        """
        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VertexBuildMapModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.get_vertex_builds(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vertex_builds(flow_id=flow_id, request_options=request_options)
        return _response.data

    async def delete_vertex_builds(
        self, *, flow_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        flow_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.delete_vertex_builds(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vertex_builds(flow_id=flow_id, request_options=request_options)
        return _response.data

    async def get_message_sessions(
        self, *, flow_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        flow_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.get_message_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_message_sessions(flow_id=flow_id, request_options=request_options)
        return _response.data

    async def get_messages(
        self,
        *,
        flow_id: typing.Optional[str] = None,
        session_id: typing.Optional[str] = None,
        sender: typing.Optional[str] = None,
        sender_name: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MessageResponseOutput]:
        """
        Parameters
        ----------
        flow_id : typing.Optional[str]

        session_id : typing.Optional[str]

        sender : typing.Optional[str]

        sender_name : typing.Optional[str]

        order_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MessageResponseOutput]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.get_messages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_messages(
            flow_id=flow_id,
            session_id=session_id,
            sender=sender,
            sender_name=sender_name,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_messages(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.delete_messages(
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_messages(request=request, request_options=request_options)
        return _response.data

    async def update_message(
        self,
        message_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        sender: typing.Optional[str] = OMIT,
        sender_name: typing.Optional[str] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        edit: typing.Optional[bool] = OMIT,
        error: typing.Optional[bool] = OMIT,
        properties: typing.Optional[MessageUpdateProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageRead:
        """
        Parameters
        ----------
        message_id : str

        text : typing.Optional[str]

        sender : typing.Optional[str]

        sender_name : typing.Optional[str]

        session_id : typing.Optional[str]

        files : typing.Optional[typing.Sequence[str]]

        edit : typing.Optional[bool]

        error : typing.Optional[bool]

        properties : typing.Optional[MessageUpdateProperties]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.update_message(
                message_id="message_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_message(
            message_id,
            text=text,
            sender=sender,
            sender_name=sender_name,
            session_id=session_id,
            files=files,
            edit=edit,
            error=error,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def update_session_id(
        self, old_session_id: str, *, new_session_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MessageResponseOutput]:
        """
        Parameters
        ----------
        old_session_id : str

        new_session_id : str
            The new session ID to update to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MessageResponseOutput]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.update_session_id(
                old_session_id="old_session_id",
                new_session_id="new_session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session_id(
            old_session_id, new_session_id=new_session_id, request_options=request_options
        )
        return _response.data

    async def delete_messages_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        session_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.delete_messages_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_messages_session(session_id, request_options=request_options)
        return _response.data

    async def get_transactions(
        self,
        *,
        flow_id: str,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageTransactionTable:
        """
        Parameters
        ----------
        flow_id : str

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageTransactionTable
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitor.get_transactions(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_transactions(
            flow_id=flow_id, page=page, size=size, request_options=request_options
        )
        return _response.data
