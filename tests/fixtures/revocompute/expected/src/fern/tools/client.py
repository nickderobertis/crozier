

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tool_call_id import ToolCallId
from ..types.tool_call_status import ToolCallStatus
from ..types.tool_result_manifest import ToolResultManifest
from ..types.tool_type import ToolType
from .raw_client import AsyncRawToolsClient, RawToolsClient
from .types.list_tools_response import ListToolsResponse


OMIT = typing.cast(typing.Any, ...)


class ToolsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawToolsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawToolsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawToolsClient
        """
        return self._raw_client

    def list_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListToolsResponse:
        """
        Authenticated progressive discovery. COLD runtime families remain available and start on first demand.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListToolsResponse
            Enabled typed Tool catalog

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.list_tools()
        """
        _response = self._raw_client.list_tools(request_options=request_options)
        return _response.data

    def get_tool(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ToolType:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolType
            Named typed Tool contract

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.get_tool(
            name="structure_inspect",
        )
        """
        _response = self._raw_client.get_tool(name, request_options=request_options)
        return _response.data

    def get_tool_parameter_schema(
        self, tool_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        tool_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Tool-owned Draft 2020-12 JSON Schema

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.get_tool_parameter_schema(
            tool_type="tool_type",
        )
        """
        _response = self._raw_client.get_tool_parameter_schema(tool_type, request_options=request_options)
        return _response.data

    def submit_tool_call(
        self,
        name: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        parameters: typing.Optional[str] = OMIT,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        file_roles: typing.Optional[typing.List[str]] = OMIT,
        artifact_references: typing.Optional[typing.List[str]] = OMIT,
        artifact_roles: typing.Optional[typing.List[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ToolCallStatus:
        """
        Uploads and same-user completed Task artifacts must be bound to named Tool input roles. Idempotency-Key is scoped to the authenticated user and Tool while the ephemeral call exists.

        Parameters
        ----------
        name : str

        idempotency_key : typing.Optional[str]

        parameters : typing.Optional[str]
            JSON-encoded parameter object validated against the Tool schema.

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        file_roles : typing.Optional[typing.List[str]]
            Named role corresponding to each uploaded file.

        artifact_references : typing.Optional[typing.List[str]]
            Same-user completed Task artifact references.

        artifact_roles : typing.Optional[typing.List[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolCallStatus
            Tool call queued, or existing idempotent call returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.submit_tool_call(
            name="structure_inspect",
        )
        """
        _response = self._raw_client.submit_tool_call(
            name,
            idempotency_key=idempotency_key,
            parameters=parameters,
            files=files,
            file_roles=file_roles,
            artifact_references=artifact_references,
            artifact_roles=artifact_roles,
            request_options=request_options,
        )
        return _response.data

    def get_tool_call_status(
        self, tool_call_id: ToolCallId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ToolCallStatus:
        """
        The caller must already know the ephemeral call ID. There is no Tool call history/list API.

        Parameters
        ----------
        tool_call_id : ToolCallId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolCallStatus
            Tool lifecycle status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.get_tool_call_status(
            tool_call_id="tool_call_id",
        )
        """
        _response = self._raw_client.get_tool_call_status(tool_call_id, request_options=request_options)
        return _response.data

    def get_tool_call_results(
        self, tool_call_id: ToolCallId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ToolResultManifest:
        """
        Parameters
        ----------
        tool_call_id : ToolCallId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolResultManifest
            Finished typed result manifest

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.get_tool_call_results(
            tool_call_id="tool_call_id",
        )
        """
        _response = self._raw_client.get_tool_call_results(tool_call_id, request_options=request_options)
        return _response.data

    def download_tool_output(
        self,
        tool_call_id: ToolCallId,
        output_id: str,
        *,
        index: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        tool_call_id : ToolCallId

        output_id : str

        index : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Declared logical output bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tools.download_tool_output(
            tool_call_id="tool_call_id",
            output_id="output_id",
        )
        """
        with self._raw_client.download_tool_output(
            tool_call_id, output_id, index=index, request_options=request_options
        ) as r:
            yield from r.data


class AsyncToolsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawToolsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawToolsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawToolsClient
        """
        return self._raw_client

    async def list_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListToolsResponse:
        """
        Authenticated progressive discovery. COLD runtime families remain available and start on first demand.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListToolsResponse
            Enabled typed Tool catalog

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.list_tools()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tools(request_options=request_options)
        return _response.data

    async def get_tool(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ToolType:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolType
            Named typed Tool contract

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.get_tool(
                name="structure_inspect",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tool(name, request_options=request_options)
        return _response.data

    async def get_tool_parameter_schema(
        self, tool_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        tool_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Tool-owned Draft 2020-12 JSON Schema

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.get_tool_parameter_schema(
                tool_type="tool_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tool_parameter_schema(tool_type, request_options=request_options)
        return _response.data

    async def submit_tool_call(
        self,
        name: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        parameters: typing.Optional[str] = OMIT,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        file_roles: typing.Optional[typing.List[str]] = OMIT,
        artifact_references: typing.Optional[typing.List[str]] = OMIT,
        artifact_roles: typing.Optional[typing.List[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ToolCallStatus:
        """
        Uploads and same-user completed Task artifacts must be bound to named Tool input roles. Idempotency-Key is scoped to the authenticated user and Tool while the ephemeral call exists.

        Parameters
        ----------
        name : str

        idempotency_key : typing.Optional[str]

        parameters : typing.Optional[str]
            JSON-encoded parameter object validated against the Tool schema.

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        file_roles : typing.Optional[typing.List[str]]
            Named role corresponding to each uploaded file.

        artifact_references : typing.Optional[typing.List[str]]
            Same-user completed Task artifact references.

        artifact_roles : typing.Optional[typing.List[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolCallStatus
            Tool call queued, or existing idempotent call returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.submit_tool_call(
                name="structure_inspect",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_tool_call(
            name,
            idempotency_key=idempotency_key,
            parameters=parameters,
            files=files,
            file_roles=file_roles,
            artifact_references=artifact_references,
            artifact_roles=artifact_roles,
            request_options=request_options,
        )
        return _response.data

    async def get_tool_call_status(
        self, tool_call_id: ToolCallId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ToolCallStatus:
        """
        The caller must already know the ephemeral call ID. There is no Tool call history/list API.

        Parameters
        ----------
        tool_call_id : ToolCallId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolCallStatus
            Tool lifecycle status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.get_tool_call_status(
                tool_call_id="tool_call_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tool_call_status(tool_call_id, request_options=request_options)
        return _response.data

    async def get_tool_call_results(
        self, tool_call_id: ToolCallId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ToolResultManifest:
        """
        Parameters
        ----------
        tool_call_id : ToolCallId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ToolResultManifest
            Finished typed result manifest

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.get_tool_call_results(
                tool_call_id="tool_call_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tool_call_results(tool_call_id, request_options=request_options)
        return _response.data

    async def download_tool_output(
        self,
        tool_call_id: ToolCallId,
        output_id: str,
        *,
        index: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        tool_call_id : ToolCallId

        output_id : str

        index : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Declared logical output bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tools.download_tool_output(
                tool_call_id="tool_call_id",
                output_id="output_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_tool_output(
            tool_call_id, output_id, index=index, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk
