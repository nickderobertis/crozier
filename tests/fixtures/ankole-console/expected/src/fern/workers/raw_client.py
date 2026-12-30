

import contextlib
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.agent_computer_worker_list_response import AgentComputerWorkerListResponse
from ..types.console_api_error_envelope import ConsoleApiErrorEnvelope
from ..types.worker_file_delete_response import WorkerFileDeleteResponse
from ..types.worker_file_list_response import WorkerFileListResponse
from ..types.worker_file_move_response import WorkerFileMoveResponse
from ..types.worker_file_upload_response import WorkerFileUploadResponse
from .types.ankole_web_worker_file_controller_delete_request_root import AnkoleWebWorkerFileControllerDeleteRequestRoot
from .types.ankole_web_worker_file_controller_download_request_root import (
    AnkoleWebWorkerFileControllerDownloadRequestRoot,
)
from .types.ankole_web_worker_file_controller_index_request_root import AnkoleWebWorkerFileControllerIndexRequestRoot
from .types.ankole_web_worker_file_controller_upload_request_root import AnkoleWebWorkerFileControllerUploadRequestRoot
from .types.worker_file_move_request_root import WorkerFileMoveRequestRoot
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWorkersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def ankole_web_worker_file_controller_download(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDownloadRequestRoot,
        path: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            File content
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files/content",
            method="GET",
            params={
                "root": root,
                "path": path,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 409:
                        raise ConflictError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def ankole_web_worker_file_controller_index(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerIndexRequestRoot,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkerFileListResponse]:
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
        HttpResponse[WorkerFileListResponse]
            Files
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="GET",
            params={
                "root": root,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileListResponse,
                    parse_obj_as(
                        type_=WorkerFileListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_worker_file_controller_upload(
        self,
        worker_id: str,
        *,
        file: core.File,
        path: str,
        root: AnkoleWebWorkerFileControllerUploadRequestRoot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkerFileUploadResponse]:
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
        HttpResponse[WorkerFileUploadResponse]
            Uploaded file
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="POST",
            data={
                "path": path,
                "root": root,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileUploadResponse,
                    parse_obj_as(
                        type_=WorkerFileUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_worker_file_controller_delete(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDeleteRequestRoot,
        path: str,
        recursive: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkerFileDeleteResponse]:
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
        HttpResponse[WorkerFileDeleteResponse]
            Deleted file
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="DELETE",
            params={
                "root": root,
                "path": path,
                "recursive": recursive,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileDeleteResponse,
                    parse_obj_as(
                        type_=WorkerFileDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_worker_file_controller_move(
        self,
        worker_id: str,
        *,
        from_path: str,
        root: WorkerFileMoveRequestRoot,
        to_path: str,
        overwrite: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkerFileMoveResponse]:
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
        HttpResponse[WorkerFileMoveResponse]
            Moved file
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/file-moves",
            method="POST",
            json={
                "from_path": from_path,
                "overwrite": overwrite,
                "root": root,
                "to_path": to_path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileMoveResponse,
                    parse_obj_as(
                        type_=WorkerFileMoveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_agent_computer_worker_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AgentComputerWorkerListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentComputerWorkerListResponse]
            Workers
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/agent-computer-workers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentComputerWorkerListResponse,
                    parse_obj_as(
                        type_=AgentComputerWorkerListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawWorkersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def ankole_web_worker_file_controller_download(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDownloadRequestRoot,
        path: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            File content
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files/content",
            method="GET",
            params={
                "root": root,
                "path": path,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 409:
                        raise ConflictError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConsoleApiErrorEnvelope,
                                parse_obj_as(
                                    type_=ConsoleApiErrorEnvelope,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def ankole_web_worker_file_controller_index(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerIndexRequestRoot,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkerFileListResponse]:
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
        AsyncHttpResponse[WorkerFileListResponse]
            Files
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="GET",
            params={
                "root": root,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileListResponse,
                    parse_obj_as(
                        type_=WorkerFileListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_worker_file_controller_upload(
        self,
        worker_id: str,
        *,
        file: core.File,
        path: str,
        root: AnkoleWebWorkerFileControllerUploadRequestRoot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkerFileUploadResponse]:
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
        AsyncHttpResponse[WorkerFileUploadResponse]
            Uploaded file
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="POST",
            data={
                "path": path,
                "root": root,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileUploadResponse,
                    parse_obj_as(
                        type_=WorkerFileUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_worker_file_controller_delete(
        self,
        worker_id: str,
        *,
        root: AnkoleWebWorkerFileControllerDeleteRequestRoot,
        path: str,
        recursive: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkerFileDeleteResponse]:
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
        AsyncHttpResponse[WorkerFileDeleteResponse]
            Deleted file
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/files",
            method="DELETE",
            params={
                "root": root,
                "path": path,
                "recursive": recursive,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileDeleteResponse,
                    parse_obj_as(
                        type_=WorkerFileDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_worker_file_controller_move(
        self,
        worker_id: str,
        *,
        from_path: str,
        root: WorkerFileMoveRequestRoot,
        to_path: str,
        overwrite: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkerFileMoveResponse]:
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
        AsyncHttpResponse[WorkerFileMoveResponse]
            Moved file
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agent-computer-workers/{encode_path_param(worker_id)}/file-moves",
            method="POST",
            json={
                "from_path": from_path,
                "overwrite": overwrite,
                "root": root,
                "to_path": to_path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkerFileMoveResponse,
                    parse_obj_as(
                        type_=WorkerFileMoveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_agent_computer_worker_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AgentComputerWorkerListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentComputerWorkerListResponse]
            Workers
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/agent-computer-workers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentComputerWorkerListResponse,
                    parse_obj_as(
                        type_=AgentComputerWorkerListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
