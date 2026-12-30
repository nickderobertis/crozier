

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.agent_computer_worker_list_response import AgentComputerWorkerListResponse
from ..types.worker_file_delete_response import WorkerFileDeleteResponse
from ..types.worker_file_list_response import WorkerFileListResponse
from ..types.worker_file_move_response import WorkerFileMoveResponse
from ..types.worker_file_upload_response import WorkerFileUploadResponse
from .raw_client import AsyncRawWorkersClient, RawWorkersClient
from .types.ankole_web_worker_file_controller_delete_request_root import AnkoleWebWorkerFileControllerDeleteRequestRoot
from .types.ankole_web_worker_file_controller_download_request_root import (
    AnkoleWebWorkerFileControllerDownloadRequestRoot,
)
from .types.ankole_web_worker_file_controller_index_request_root import AnkoleWebWorkerFileControllerIndexRequestRoot
from .types.ankole_web_worker_file_controller_upload_request_root import AnkoleWebWorkerFileControllerUploadRequestRoot
from .types.worker_file_move_request_root import WorkerFileMoveRequestRoot


OMIT = typing.cast(typing.Any, ...)


class WorkersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkersClient
        """
        return self._raw_client

    def ankole_web_worker_file_controller_download(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDownloadRequestRoot,
        path: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerDownloadRequestRoot
            Worker filesystem root

        path : str
            File path relative to the root

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            File content

        Examples
        --------
        from fern.workers import AnkoleWebWorkerFileControllerDownloadRequestRoot

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_worker_file_controller_download(
            worker_id="worker_id",
            root=AnkoleWebWorkerFileControllerDownloadRequestRoot.USER_FILES,
            path="path",
        )
        """
        with self._raw_client.ankole_web_worker_file_controller_download(
            worker_id, root=root, path=path, request_options=request_options
        ) as r:
            yield from r.data

    def ankole_web_worker_file_controller_index(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerIndexRequestRoot,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileListResponse:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerIndexRequestRoot
            Worker filesystem root

        path : typing.Optional[str]
            Directory path relative to the root

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileListResponse
            Files

        Examples
        --------
        from fern.workers import AnkoleWebWorkerFileControllerIndexRequestRoot

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_worker_file_controller_index(
            worker_id="worker_id",
            root=AnkoleWebWorkerFileControllerIndexRequestRoot.USER_FILES,
        )
        """
        _response = self._raw_client.ankole_web_worker_file_controller_index(
            worker_id, root=root, path=path, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_file_controller_upload(
        self,
        worker_id: str,
        *,
        file: core.File,
        path: str,
        root: AnkoleWebWorkerFileControllerUploadRequestRoot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileUploadResponse:
        """
        Parameters
        ----------
        worker_id : str


        file : core.File
            See core.File for more documentation

        path : str

        root : AnkoleWebWorkerFileControllerUploadRequestRoot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileUploadResponse
            Uploaded file

        Examples
        --------
        from fern.workers import AnkoleWebWorkerFileControllerUploadRequestRoot

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_worker_file_controller_upload(
            worker_id="worker_id",
            path="path",
            root=AnkoleWebWorkerFileControllerUploadRequestRoot.USER_FILES,
        )
        """
        _response = self._raw_client.ankole_web_worker_file_controller_upload(
            worker_id, file=file, path=path, root=root, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_file_controller_delete(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDeleteRequestRoot,
        path: str,
        recursive: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileDeleteResponse:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerDeleteRequestRoot
            Worker filesystem root

        path : str
            Path relative to the root

        recursive : typing.Optional[bool]
            Required for directories

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileDeleteResponse
            Deleted file

        Examples
        --------
        from fern.workers import AnkoleWebWorkerFileControllerDeleteRequestRoot

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_worker_file_controller_delete(
            worker_id="worker_id",
            root=AnkoleWebWorkerFileControllerDeleteRequestRoot.USER_FILES,
            path="path",
        )
        """
        _response = self._raw_client.ankole_web_worker_file_controller_delete(
            worker_id, root=root, path=path, recursive=recursive, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_file_controller_move(
        self,
        worker_id: str,
        *,
        from_path: str,
        root: WorkerFileMoveRequestRoot,
        to_path: str,
        overwrite: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileMoveResponse:
        """
        Parameters
        ----------
        worker_id : str


        from_path : str

        root : WorkerFileMoveRequestRoot

        to_path : str

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileMoveResponse
            Moved file

        Examples
        --------
        from fern.workers import WorkerFileMoveRequestRoot

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_worker_file_controller_move(
            worker_id="worker_id",
            from_path="from_path",
            root=WorkerFileMoveRequestRoot.USER_FILES,
            to_path="to_path",
        )
        """
        _response = self._raw_client.ankole_web_worker_file_controller_move(
            worker_id,
            from_path=from_path,
            root=root,
            to_path=to_path,
            overwrite=overwrite,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_agent_computer_worker_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentComputerWorkerListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentComputerWorkerListResponse
            Workers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workers.ankole_web_agent_computer_worker_controller_index()
        """
        _response = self._raw_client.ankole_web_agent_computer_worker_controller_index(request_options=request_options)
        return _response.data


class AsyncWorkersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkersClient
        """
        return self._raw_client

    async def ankole_web_worker_file_controller_download(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDownloadRequestRoot,
        path: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerDownloadRequestRoot
            Worker filesystem root

        path : str
            File path relative to the root

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            File content

        Examples
        --------
        import asyncio

        from fern.workers import AnkoleWebWorkerFileControllerDownloadRequestRoot

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_worker_file_controller_download(
                worker_id="worker_id",
                root=AnkoleWebWorkerFileControllerDownloadRequestRoot.USER_FILES,
                path="path",
            )


        asyncio.run(main())
        """
        async with self._raw_client.ankole_web_worker_file_controller_download(
            worker_id, root=root, path=path, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def ankole_web_worker_file_controller_index(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerIndexRequestRoot,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileListResponse:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerIndexRequestRoot
            Worker filesystem root

        path : typing.Optional[str]
            Directory path relative to the root

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileListResponse
            Files

        Examples
        --------
        import asyncio

        from fern.workers import AnkoleWebWorkerFileControllerIndexRequestRoot

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_worker_file_controller_index(
                worker_id="worker_id",
                root=AnkoleWebWorkerFileControllerIndexRequestRoot.USER_FILES,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_file_controller_index(
            worker_id, root=root, path=path, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_file_controller_upload(
        self,
        worker_id: str,
        *,
        file: core.File,
        path: str,
        root: AnkoleWebWorkerFileControllerUploadRequestRoot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileUploadResponse:
        """
        Parameters
        ----------
        worker_id : str


        file : core.File
            See core.File for more documentation

        path : str

        root : AnkoleWebWorkerFileControllerUploadRequestRoot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileUploadResponse
            Uploaded file

        Examples
        --------
        import asyncio

        from fern.workers import AnkoleWebWorkerFileControllerUploadRequestRoot

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_worker_file_controller_upload(
                worker_id="worker_id",
                path="path",
                root=AnkoleWebWorkerFileControllerUploadRequestRoot.USER_FILES,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_file_controller_upload(
            worker_id, file=file, path=path, root=root, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_file_controller_delete(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDeleteRequestRoot,
        path: str,
        recursive: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileDeleteResponse:
        """
        Parameters
        ----------
        worker_id : str


        root : AnkoleWebWorkerFileControllerDeleteRequestRoot
            Worker filesystem root

        path : str
            Path relative to the root

        recursive : typing.Optional[bool]
            Required for directories

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileDeleteResponse
            Deleted file

        Examples
        --------
        import asyncio

        from fern.workers import AnkoleWebWorkerFileControllerDeleteRequestRoot

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_worker_file_controller_delete(
                worker_id="worker_id",
                root=AnkoleWebWorkerFileControllerDeleteRequestRoot.USER_FILES,
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_file_controller_delete(
            worker_id, root=root, path=path, recursive=recursive, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_file_controller_move(
        self,
        worker_id: str,
        *,
        from_path: str,
        root: WorkerFileMoveRequestRoot,
        to_path: str,
        overwrite: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerFileMoveResponse:
        """
        Parameters
        ----------
        worker_id : str


        from_path : str

        root : WorkerFileMoveRequestRoot

        to_path : str

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerFileMoveResponse
            Moved file

        Examples
        --------
        import asyncio

        from fern.workers import WorkerFileMoveRequestRoot

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_worker_file_controller_move(
                worker_id="worker_id",
                from_path="from_path",
                root=WorkerFileMoveRequestRoot.USER_FILES,
                to_path="to_path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_file_controller_move(
            worker_id,
            from_path=from_path,
            root=root,
            to_path=to_path,
            overwrite=overwrite,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_agent_computer_worker_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentComputerWorkerListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentComputerWorkerListResponse
            Workers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workers.ankole_web_agent_computer_worker_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_computer_worker_controller_index(
            request_options=request_options
        )
        return _response.data
