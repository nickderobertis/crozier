

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..types.command import Command
from ..types.create_run_request import CreateRunRequest
from ..types.create_run_request_stream_mode_item import CreateRunRequestStreamModeItem
from ..types.create_run_response import CreateRunResponse
from ..types.error_response import ErrorResponse
from ..types.get_run_response import GetRunResponse
from .types.cancel_run_response import CancelRunResponse
from .types.cancel_stateless_runs_response_item import CancelStatelessRunsResponseItem
from .types.resume_run_response import ResumeRunResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GetRunResponse]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetRunResponse]]
            List of runs
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetRunResponse],
                    parse_obj_as(
                        type_=typing.List[GetRunResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_run(
        self,
        thread_id_: str,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateRunResponse]:
        """
        Parameters
        ----------
        thread_id_ : str
            The thread ID

        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateRunResponse]
            Run created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id_)}/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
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
                    CreateRunResponse,
                    parse_obj_as(
                        type_=CreateRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRunResponse]
            Run found
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def delete_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelRunResponse]
            Run cancelled
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelRunResponse,
                    parse_obj_as(
                        type_=CancelRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resume_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        command: typing.Optional[Command] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResumeRunResponse]:
        """
        Resume a run that is in requires_action state. Supports LangGraph Command pattern
        for human-in-the-loop workflows including state updates, resume values, and goto.

        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        input : typing.Optional[typing.Dict[str, typing.Any]]
            Input to resume with

        command : typing.Optional[Command]

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Config overrides for the resumed run

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResumeRunResponse]
            Run resumed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/resume",
            method="POST",
            json={
                "input": input,
                "command": convert_and_respect_annotation_metadata(
                    object_=command, annotation=Command, direction="write"
                ),
                "config": config,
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
                    ResumeRunResponse,
                    parse_obj_as(
                        type_=ResumeRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def join_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        timeout: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        timeout : typing.Optional[str]
            Timeout duration (e.g., 5m, 30s)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRunResponse]
            Run completed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/join",
            method="GET",
            params={
                "timeout": timeout,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_stateless_run(
        self,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateRunResponse]:
        """
        Parameters
        ----------
        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateRunResponse]
            Run created
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateRunResponse,
                    parse_obj_as(
                        type_=CreateRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_run_and_wait(
        self,
        *,
        assistant_id: str,
        timeout: typing.Optional[str] = None,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        assistant_id : str

        timeout : typing.Optional[str]

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRunResponse]
            Run completed
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/runs/wait",
            method="POST",
            params={
                "timeout": timeout,
            },
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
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
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_batch_runs(
        self, *, request: typing.Sequence[CreateRunRequest], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CreateRunResponse]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CreateRunRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CreateRunResponse]]
            Runs created
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/runs/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CreateRunRequest], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CreateRunResponse],
                    parse_obj_as(
                        type_=typing.List[CreateRunResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_stateless_runs(
        self,
        *,
        run_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CancelStatelessRunsResponseItem]]:
        """
        Parameters
        ----------
        run_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CancelStatelessRunsResponseItem]]
            Cancellation results
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/runs/cancel",
            method="POST",
            json={
                "run_ids": run_ids,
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
                    typing.List[CancelStatelessRunsResponseItem],
                    parse_obj_as(
                        type_=typing.List[CancelStatelessRunsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GetRunResponse]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetRunResponse]]
            List of runs
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetRunResponse],
                    parse_obj_as(
                        type_=typing.List[GetRunResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_run(
        self,
        thread_id_: str,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateRunResponse]:
        """
        Parameters
        ----------
        thread_id_ : str
            The thread ID

        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateRunResponse]
            Run created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id_)}/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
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
                    CreateRunResponse,
                    parse_obj_as(
                        type_=CreateRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRunResponse]
            Run found
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def delete_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelRunResponse]
            Run cancelled
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelRunResponse,
                    parse_obj_as(
                        type_=CancelRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resume_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        command: typing.Optional[Command] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResumeRunResponse]:
        """
        Resume a run that is in requires_action state. Supports LangGraph Command pattern
        for human-in-the-loop workflows including state updates, resume values, and goto.

        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        input : typing.Optional[typing.Dict[str, typing.Any]]
            Input to resume with

        command : typing.Optional[Command]

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Config overrides for the resumed run

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResumeRunResponse]
            Run resumed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/resume",
            method="POST",
            json={
                "input": input,
                "command": convert_and_respect_annotation_metadata(
                    object_=command, annotation=Command, direction="write"
                ),
                "config": config,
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
                    ResumeRunResponse,
                    parse_obj_as(
                        type_=ResumeRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def join_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        timeout: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        timeout : typing.Optional[str]
            Timeout duration (e.g., 5m, 30s)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRunResponse]
            Run completed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/join",
            method="GET",
            params={
                "timeout": timeout,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_stateless_run(
        self,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateRunResponse]:
        """
        Parameters
        ----------
        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateRunResponse]
            Run created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateRunResponse,
                    parse_obj_as(
                        type_=CreateRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_run_and_wait(
        self,
        *,
        assistant_id: str,
        timeout: typing.Optional[str] = None,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetRunResponse]:
        """
        Parameters
        ----------
        assistant_id : str

        timeout : typing.Optional[str]

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRunResponse]
            Run completed
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/runs/wait",
            method="POST",
            params={
                "timeout": timeout,
            },
            json={
                "assistant_id": assistant_id,
                "thread_id": thread_id,
                "input": input,
                "metadata": metadata,
                "config": config,
                "kwargs": kwargs_,
                "stream_mode": stream_mode,
                "on_completion": on_completion,
                "interrupt_before": interrupt_before,
                "interrupt_after": interrupt_after,
                "webhook": webhook,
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
                    GetRunResponse,
                    parse_obj_as(
                        type_=GetRunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_batch_runs(
        self, *, request: typing.Sequence[CreateRunRequest], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CreateRunResponse]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CreateRunRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CreateRunResponse]]
            Runs created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/runs/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CreateRunRequest], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CreateRunResponse],
                    parse_obj_as(
                        type_=typing.List[CreateRunResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_stateless_runs(
        self,
        *,
        run_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CancelStatelessRunsResponseItem]]:
        """
        Parameters
        ----------
        run_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CancelStatelessRunsResponseItem]]
            Cancellation results
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/runs/cancel",
            method="POST",
            json={
                "run_ids": run_ids,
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
                    typing.List[CancelStatelessRunsResponseItem],
                    parse_obj_as(
                        type_=typing.List[CancelStatelessRunsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
