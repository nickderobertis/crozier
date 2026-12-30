

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.array_projection import ArrayProjection
from ..types.result_manifest import ResultManifest
from ..types.table_page import TablePage
from ..types.task_id import TaskId
from .raw_client import AsyncRawResultsClient, RawResultsClient
from .types.get_result_projection_request_kind import GetResultProjectionRequestKind


class ResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResultsClient
        """
        return self._raw_client

    def get_results(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultManifest:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultManifest
            Finalized result manifest and archive state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_results(
            task_id="0123456789abcdef0123456789abcdef",
        )
        """
        _response = self._raw_client.get_results(task_id, request_options=request_options)
        return _response.data

    def get_result_artifact(
        self,
        task_id: TaskId,
        path: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Only files published by the finalized result manifest are available. Artifacts default to attachment; set download=0 to request inline delivery under the server sandbox policy.

        Parameters
        ----------
        task_id : TaskId

        path : str
            Slash-preserving artifact path from the manifest

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Artifact bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_result_artifact(
            task_id="task_id",
            path="path",
        )
        """
        with self._raw_client.get_result_artifact(
            task_id, path, download=download, request_options=request_options
        ) as r:
            yield from r.data

    def get_result_logical_file(
        self,
        task_id: TaskId,
        file_id: str,
        *,
        index: typing.Optional[int] = None,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Resolves a logical expected-file identity and index through the finalized manifest; clients do not construct filesystem paths.

        Parameters
        ----------
        task_id : TaskId

        file_id : str

        index : typing.Optional[int]

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Logical result file bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_result_logical_file(
            task_id="task_id",
            file_id="file_id",
        )
        """
        with self._raw_client.get_result_logical_file(
            task_id, file_id, index=index, download=download, request_options=request_options
        ) as r:
            yield from r.data

    def get_result_storyboard(
        self, task_id: TaskId, asset: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Serves only the deployment-controlled Storyboard entrypoint declared by the task type, never task output code.

        Parameters
        ----------
        task_id : TaskId

        asset : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Trusted Storyboard JavaScript module

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_result_storyboard(
            task_id="task_id",
            asset="asset",
        )
        """
        _response = self._raw_client.get_result_storyboard(task_id, asset, request_options=request_options)
        return _response.data

    def get_result_projection(
        self,
        task_id: TaskId,
        path: str,
        *,
        max_elements: int,
        key: typing.Optional[str] = None,
        kind: typing.Optional[GetResultProjectionRequestKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayProjection:
        """
        Parses or decompresses a manifest-approved source once and returns the complete selected projection or rejects it. JSON selectors are bounded dot-separated object fields and non-negative array indices. Numeric JSON scalars use shape [] and one flattened data value. Categorical projections are tightly bounded JSON/CSV/TSV string vectors; NPY and NPZ remain numeric-only.

        Parameters
        ----------
        task_id : TaskId

        path : str
            Slash-preserving JSON/CSV/TSV/NPY/NPZ artifact path from the manifest

        max_elements : int
            Caller ceiling; the request fails rather than returning a partial projection when the selected value is larger.

        key : typing.Optional[str]
            Required bounded JSON path, CSV/TSV column, or NPZ array key

        kind : typing.Optional[GetResultProjectionRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayProjection
            Complete bounded projection and storage-neutral metadata

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_result_projection(
            task_id="0123456789abcdef0123456789abcdef",
            path="path",
            max_elements=1,
        )
        """
        _response = self._raw_client.get_result_projection(
            task_id, path, max_elements=max_elements, key=key, kind=kind, request_options=request_options
        )
        return _response.data

    def get_result_table(
        self,
        task_id: TaskId,
        path: str,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        matrix: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TablePage:
        """
        Reads a manifest-approved CSV or TSV artifact with bounded rows, columns, and cell lengths.

        Parameters
        ----------
        task_id : TaskId

        path : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        matrix : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TablePage
            Bounded table page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.get_result_table(
            task_id="0123456789abcdef0123456789abcdef",
            path="path",
        )
        """
        _response = self._raw_client.get_result_table(
            task_id, path, offset=offset, limit=limit, matrix=matrix, request_options=request_options
        )
        return _response.data

    def request_results_archive(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        task_id : TaskId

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
        )
        client.results.request_results_archive(
            task_id="0123456789abcdef0123456789abcdef",
        )
        """
        _response = self._raw_client.request_results_archive(task_id, request_options=request_options)
        return _response.data

    def download_results(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            ZIP archive

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.results.download_results(
            task_id="task_id",
        )
        """
        with self._raw_client.download_results(task_id, request_options=request_options) as r:
            yield from r.data


class AsyncResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResultsClient
        """
        return self._raw_client

    async def get_results(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultManifest:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultManifest
            Finalized result manifest and archive state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_results(
                task_id="0123456789abcdef0123456789abcdef",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_results(task_id, request_options=request_options)
        return _response.data

    async def get_result_artifact(
        self,
        task_id: TaskId,
        path: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Only files published by the finalized result manifest are available. Artifacts default to attachment; set download=0 to request inline delivery under the server sandbox policy.

        Parameters
        ----------
        task_id : TaskId

        path : str
            Slash-preserving artifact path from the manifest

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Artifact bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_result_artifact(
                task_id="task_id",
                path="path",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_result_artifact(
            task_id, path, download=download, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_result_logical_file(
        self,
        task_id: TaskId,
        file_id: str,
        *,
        index: typing.Optional[int] = None,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Resolves a logical expected-file identity and index through the finalized manifest; clients do not construct filesystem paths.

        Parameters
        ----------
        task_id : TaskId

        file_id : str

        index : typing.Optional[int]

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Logical result file bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_result_logical_file(
                task_id="task_id",
                file_id="file_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_result_logical_file(
            task_id, file_id, index=index, download=download, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_result_storyboard(
        self, task_id: TaskId, asset: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Serves only the deployment-controlled Storyboard entrypoint declared by the task type, never task output code.

        Parameters
        ----------
        task_id : TaskId

        asset : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Trusted Storyboard JavaScript module

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_result_storyboard(
                task_id="task_id",
                asset="asset",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_result_storyboard(task_id, asset, request_options=request_options)
        return _response.data

    async def get_result_projection(
        self,
        task_id: TaskId,
        path: str,
        *,
        max_elements: int,
        key: typing.Optional[str] = None,
        kind: typing.Optional[GetResultProjectionRequestKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayProjection:
        """
        Parses or decompresses a manifest-approved source once and returns the complete selected projection or rejects it. JSON selectors are bounded dot-separated object fields and non-negative array indices. Numeric JSON scalars use shape [] and one flattened data value. Categorical projections are tightly bounded JSON/CSV/TSV string vectors; NPY and NPZ remain numeric-only.

        Parameters
        ----------
        task_id : TaskId

        path : str
            Slash-preserving JSON/CSV/TSV/NPY/NPZ artifact path from the manifest

        max_elements : int
            Caller ceiling; the request fails rather than returning a partial projection when the selected value is larger.

        key : typing.Optional[str]
            Required bounded JSON path, CSV/TSV column, or NPZ array key

        kind : typing.Optional[GetResultProjectionRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayProjection
            Complete bounded projection and storage-neutral metadata

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_result_projection(
                task_id="0123456789abcdef0123456789abcdef",
                path="path",
                max_elements=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_result_projection(
            task_id, path, max_elements=max_elements, key=key, kind=kind, request_options=request_options
        )
        return _response.data

    async def get_result_table(
        self,
        task_id: TaskId,
        path: str,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        matrix: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TablePage:
        """
        Reads a manifest-approved CSV or TSV artifact with bounded rows, columns, and cell lengths.

        Parameters
        ----------
        task_id : TaskId

        path : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        matrix : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TablePage
            Bounded table page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.get_result_table(
                task_id="0123456789abcdef0123456789abcdef",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_result_table(
            task_id, path, offset=offset, limit=limit, matrix=matrix, request_options=request_options
        )
        return _response.data

    async def request_results_archive(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        task_id : TaskId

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
        )


        async def main() -> None:
            await client.results.request_results_archive(
                task_id="0123456789abcdef0123456789abcdef",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_results_archive(task_id, request_options=request_options)
        return _response.data

    async def download_results(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            ZIP archive

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.results.download_results(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_results(task_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
