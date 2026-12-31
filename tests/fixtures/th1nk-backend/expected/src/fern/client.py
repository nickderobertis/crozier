

import typing

import httpx
from . import core
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.convert_table_request_mode import ConvertTableRequestMode
from .types.structure import Structure
from .types.table_structure import TableStructure
from .types.table_structure_generation_response import TableStructureGenerationResponse
from .types.table_structure_generation_settings import TableStructureGenerationSettings
from .types.table_structure_summary import TableStructureSummary


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8080'.

    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if port is not None:
            _port = port if port is not None else "8080"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}/api/v1",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}/api/v1")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_table_structures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TableStructureSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TableStructureSummary]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_table_structures()
        """
        _response = self._raw_client.get_table_structures(request_options=request_options)
        return _response.data

    def create_table_structure(
        self,
        *,
        name: str,
        structures: typing.Sequence[Structure],
        id: typing.Optional[int] = OMIT,
        end_row: typing.Optional[int] = OMIT,
        end_column: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> int:
        """
        Parameters
        ----------
        name : str
            The name of the table structure.
            This is an arbitrary string.

        structures : typing.Sequence[Structure]
            The list of structures in the table structure.

        id : typing.Optional[int]
            The ID of the table structure.

        end_row : typing.Optional[int]
            The last zero-based row index of the table.
            All rows after this index are removed.
            If this property is not set, all rows are kept.

        end_column : typing.Optional[int]
            The last zero-based column index of the table.
            All columns after this index are removed.
            If this property is not set, all columns are kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            Created

        Examples
        --------
        from fern import FernApi, Structure_FillEmptyRow, Structure_RemoveGroupedHeader

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.create_table_structure(
            id=1,
            name="Table structure 1",
            structures=[
                Structure_FillEmptyRow(
                    row_index=[1],
                    name="Fill Header",
                    description="Fills empty cells in the header",
                ),
                Structure_RemoveGroupedHeader(
                    row_index=[1],
                    column_index=[1],
                    name="Resolve Grouped Header",
                    description="Resolves the grouped header",
                ),
            ],
        )
        """
        _response = self._raw_client.create_table_structure(
            name=name,
            structures=structures,
            id=id,
            end_row=end_row,
            end_column=end_column,
            request_options=request_options,
        )
        return _response.data

    def get_table_structure(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TableStructure:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableStructure
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_table_structure(
            id=1000000,
        )
        """
        _response = self._raw_client.get_table_structure(id, request_options=request_options)
        return _response.data

    def update_table_structure(
        self,
        id_: int,
        *,
        name: str,
        structures: typing.Sequence[Structure],
        id: typing.Optional[int] = OMIT,
        end_row: typing.Optional[int] = OMIT,
        end_column: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : int

        name : str
            The name of the table structure.
            This is an arbitrary string.

        structures : typing.Sequence[Structure]
            The list of structures in the table structure.

        id : typing.Optional[int]
            The ID of the table structure.

        end_row : typing.Optional[int]
            The last zero-based row index of the table.
            All rows after this index are removed.
            If this property is not set, all rows are kept.

        end_column : typing.Optional[int]
            The last zero-based column index of the table.
            All columns after this index are removed.
            If this property is not set, all columns are kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Structure_FillEmptyRow, Structure_RemoveGroupedHeader

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_table_structure(
            id_=1000000,
            id=1,
            name="Table structure 1",
            structures=[
                Structure_FillEmptyRow(
                    row_index=[1],
                    name="Fill Header",
                    description="Fills empty cells in the header",
                ),
                Structure_RemoveGroupedHeader(
                    row_index=[1],
                    column_index=[1],
                    name="Resolve Grouped Header",
                    description="Resolves the grouped header",
                ),
            ],
        )
        """
        _response = self._raw_client.update_table_structure(
            id_,
            name=name,
            structures=structures,
            id=id,
            end_row=end_row,
            end_column=end_column,
            request_options=request_options,
        )
        return _response.data

    def delete_table_structure(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            token="YOUR_TOKEN",
        )
        client.delete_table_structure(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_table_structure(id, request_options=request_options)
        return _response.data

    def generate_table_structure(
        self,
        *,
        file: core.File,
        settings: TableStructureGenerationSettings,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableStructureGenerationResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        settings : TableStructureGenerationSettings

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableStructureGenerationResponse
            OK

        Examples
        --------
        from fern import FernApi, TableStructureGenerationSettings

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.generate_table_structure(
            settings=TableStructureGenerationSettings(),
        )
        """
        _response = self._raw_client.generate_table_structure(
            file=file, settings=settings, page=page, request_options=request_options
        )
        return _response.data

    def convert_table(
        self,
        table_structure_id: int,
        *,
        file: core.File,
        mode: typing.Optional[ConvertTableRequestMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        table_structure_id : int

        file : core.File
            See core.File for more documentation

        mode : typing.Optional[ConvertTableRequestMode]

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
        client.convert_table(
            table_structure_id=1000000,
        )
        """
        _response = self._raw_client.convert_table(
            table_structure_id, file=file, mode=mode, request_options=request_options
        )
        return _response.data

    def preview_convert_table(
        self,
        *,
        file: core.File,
        table_structure: TableStructure,
        limit: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.List[str]]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        table_structure : TableStructure

        limit : typing.Optional[int]

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.List[str]]
            OK

        Examples
        --------
        from fern import (
            FernApi,
            Structure_FillEmptyRow,
            Structure_RemoveGroupedHeader,
            TableStructure,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preview_convert_table(
            table_structure=TableStructure(
                id=1,
                name="Table structure 1",
                structures=[
                    Structure_FillEmptyRow(
                        row_index=[1],
                        name="Fill Header",
                        description="Fills empty cells in the header",
                    ),
                    Structure_RemoveGroupedHeader(
                        row_index=[1],
                        column_index=[1],
                        name="Resolve Grouped Header",
                        description="Resolves the grouped header",
                    ),
                ],
            ),
        )
        """
        _response = self._raw_client.preview_convert_table(
            file=file, table_structure=table_structure, limit=limit, page=page, request_options=request_options
        )
        return _response.data

    def file_convert_table(
        self,
        *,
        file: core.File,
        table_structure: TableStructure,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        table_structure : TableStructure

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.file_convert_table(
            file=file, table_structure=table_structure, page=page, request_options=request_options
        ) as r:
            yield from r.data

    def submit_feedback(self, *, content: str, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        content : str
            The content of the feedback message.
            This can be an arbitrary string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submit_feedback(
            content="content",
        )
        """
        _response = self._raw_client.submit_feedback(content=content, request_options=request_options)
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8080'.

    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if port is not None:
            _port = port if port is not None else "8080"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}/api/v1",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}/api/v1")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_table_structures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TableStructureSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TableStructureSummary]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_table_structures()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_table_structures(request_options=request_options)
        return _response.data

    async def create_table_structure(
        self,
        *,
        name: str,
        structures: typing.Sequence[Structure],
        id: typing.Optional[int] = OMIT,
        end_row: typing.Optional[int] = OMIT,
        end_column: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> int:
        """
        Parameters
        ----------
        name : str
            The name of the table structure.
            This is an arbitrary string.

        structures : typing.Sequence[Structure]
            The list of structures in the table structure.

        id : typing.Optional[int]
            The ID of the table structure.

        end_row : typing.Optional[int]
            The last zero-based row index of the table.
            All rows after this index are removed.
            If this property is not set, all rows are kept.

        end_column : typing.Optional[int]
            The last zero-based column index of the table.
            All columns after this index are removed.
            If this property is not set, all columns are kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            Created

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Structure_FillEmptyRow,
            Structure_RemoveGroupedHeader,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.create_table_structure(
                id=1,
                name="Table structure 1",
                structures=[
                    Structure_FillEmptyRow(
                        row_index=[1],
                        name="Fill Header",
                        description="Fills empty cells in the header",
                    ),
                    Structure_RemoveGroupedHeader(
                        row_index=[1],
                        column_index=[1],
                        name="Resolve Grouped Header",
                        description="Resolves the grouped header",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_table_structure(
            name=name,
            structures=structures,
            id=id,
            end_row=end_row,
            end_column=end_column,
            request_options=request_options,
        )
        return _response.data

    async def get_table_structure(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TableStructure:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableStructure
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_table_structure(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_table_structure(id, request_options=request_options)
        return _response.data

    async def update_table_structure(
        self,
        id_: int,
        *,
        name: str,
        structures: typing.Sequence[Structure],
        id: typing.Optional[int] = OMIT,
        end_row: typing.Optional[int] = OMIT,
        end_column: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : int

        name : str
            The name of the table structure.
            This is an arbitrary string.

        structures : typing.Sequence[Structure]
            The list of structures in the table structure.

        id : typing.Optional[int]
            The ID of the table structure.

        end_row : typing.Optional[int]
            The last zero-based row index of the table.
            All rows after this index are removed.
            If this property is not set, all rows are kept.

        end_column : typing.Optional[int]
            The last zero-based column index of the table.
            All columns after this index are removed.
            If this property is not set, all columns are kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Structure_FillEmptyRow,
            Structure_RemoveGroupedHeader,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_table_structure(
                id_=1000000,
                id=1,
                name="Table structure 1",
                structures=[
                    Structure_FillEmptyRow(
                        row_index=[1],
                        name="Fill Header",
                        description="Fills empty cells in the header",
                    ),
                    Structure_RemoveGroupedHeader(
                        row_index=[1],
                        column_index=[1],
                        name="Resolve Grouped Header",
                        description="Resolves the grouped header",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_table_structure(
            id_,
            name=name,
            structures=structures,
            id=id,
            end_row=end_row,
            end_column=end_column,
            request_options=request_options,
        )
        return _response.data

    async def delete_table_structure(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.delete_table_structure(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_table_structure(id, request_options=request_options)
        return _response.data

    async def generate_table_structure(
        self,
        *,
        file: core.File,
        settings: TableStructureGenerationSettings,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableStructureGenerationResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        settings : TableStructureGenerationSettings

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableStructureGenerationResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TableStructureGenerationSettings

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.generate_table_structure(
                settings=TableStructureGenerationSettings(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_table_structure(
            file=file, settings=settings, page=page, request_options=request_options
        )
        return _response.data

    async def convert_table(
        self,
        table_structure_id: int,
        *,
        file: core.File,
        mode: typing.Optional[ConvertTableRequestMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        table_structure_id : int

        file : core.File
            See core.File for more documentation

        mode : typing.Optional[ConvertTableRequestMode]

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
            await client.convert_table(
                table_structure_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert_table(
            table_structure_id, file=file, mode=mode, request_options=request_options
        )
        return _response.data

    async def preview_convert_table(
        self,
        *,
        file: core.File,
        table_structure: TableStructure,
        limit: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.List[str]]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        table_structure : TableStructure

        limit : typing.Optional[int]

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.List[str]]
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Structure_FillEmptyRow,
            Structure_RemoveGroupedHeader,
            TableStructure,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preview_convert_table(
                table_structure=TableStructure(
                    id=1,
                    name="Table structure 1",
                    structures=[
                        Structure_FillEmptyRow(
                            row_index=[1],
                            name="Fill Header",
                            description="Fills empty cells in the header",
                        ),
                        Structure_RemoveGroupedHeader(
                            row_index=[1],
                            column_index=[1],
                            name="Resolve Grouped Header",
                            description="Resolves the grouped header",
                        ),
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_convert_table(
            file=file, table_structure=table_structure, limit=limit, page=page, request_options=request_options
        )
        return _response.data

    async def file_convert_table(
        self,
        *,
        file: core.File,
        table_structure: TableStructure,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        table_structure : TableStructure

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.file_convert_table(
            file=file, table_structure=table_structure, page=page, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def submit_feedback(self, *, content: str, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        content : str
            The content of the feedback message.
            This can be an arbitrary string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submit_feedback(
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_feedback(content=content, request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
