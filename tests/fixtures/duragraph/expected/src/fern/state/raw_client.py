

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.thread_history_entry import ThreadHistoryEntry
from ..types.thread_state_response import ThreadStateResponse
from .types.create_checkpoint_response import CreateCheckpointResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawStateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_thread_state(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThreadStateResponse]
            Thread state
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    def update_thread_state(
        self,
        thread_id: str,
        *,
        values: typing.Dict[str, typing.Any],
        as_node: typing.Optional[str] = OMIT,
        checkpoint_ns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        values : typing.Dict[str, typing.Any]

        as_node : typing.Optional[str]

        checkpoint_ns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThreadStateResponse]
            State updated
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state",
            method="POST",
            json={
                "values": values,
                "as_node": as_node,
                "checkpoint_ns": checkpoint_ns,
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
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    def get_state_at_checkpoint(
        self, thread_id: str, checkpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThreadStateResponse]
            State at checkpoint
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state/{encode_path_param(checkpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    def create_checkpoint(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreateCheckpointResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateCheckpointResponse]
            Checkpoint created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state/checkpoint",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateCheckpointResponse,
                    parse_obj_as(
                        type_=CreateCheckpointResponse,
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

    def get_thread_history(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ThreadHistoryEntry]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ThreadHistoryEntry]]
            Thread history
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/history",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ThreadHistoryEntry],
                    parse_obj_as(
                        type_=typing.List[ThreadHistoryEntry],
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

    def query_thread_history(
        self,
        thread_id: str,
        *,
        checkpoint_ns: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        before: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ThreadHistoryEntry]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_ns : typing.Optional[str]

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ThreadHistoryEntry]]
            Thread history
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/history",
            method="POST",
            json={
                "checkpoint_ns": checkpoint_ns,
                "limit": limit,
                "before": before,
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
                    typing.List[ThreadHistoryEntry],
                    parse_obj_as(
                        type_=typing.List[ThreadHistoryEntry],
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


class AsyncRawStateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_thread_state(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThreadStateResponse]
            Thread state
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    async def update_thread_state(
        self,
        thread_id: str,
        *,
        values: typing.Dict[str, typing.Any],
        as_node: typing.Optional[str] = OMIT,
        checkpoint_ns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        values : typing.Dict[str, typing.Any]

        as_node : typing.Optional[str]

        checkpoint_ns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThreadStateResponse]
            State updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state",
            method="POST",
            json={
                "values": values,
                "as_node": as_node,
                "checkpoint_ns": checkpoint_ns,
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
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    async def get_state_at_checkpoint(
        self, thread_id: str, checkpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ThreadStateResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThreadStateResponse]
            State at checkpoint
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state/{encode_path_param(checkpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadStateResponse,
                    parse_obj_as(
                        type_=ThreadStateResponse,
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

    async def create_checkpoint(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreateCheckpointResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateCheckpointResponse]
            Checkpoint created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/state/checkpoint",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateCheckpointResponse,
                    parse_obj_as(
                        type_=CreateCheckpointResponse,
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

    async def get_thread_history(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ThreadHistoryEntry]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ThreadHistoryEntry]]
            Thread history
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/history",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ThreadHistoryEntry],
                    parse_obj_as(
                        type_=typing.List[ThreadHistoryEntry],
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

    async def query_thread_history(
        self,
        thread_id: str,
        *,
        checkpoint_ns: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        before: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ThreadHistoryEntry]]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_ns : typing.Optional[str]

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ThreadHistoryEntry]]
            Thread history
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/threads/{encode_path_param(thread_id)}/history",
            method="POST",
            json={
                "checkpoint_ns": checkpoint_ns,
                "limit": limit,
                "before": before,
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
                    typing.List[ThreadHistoryEntry],
                    parse_obj_as(
                        type_=typing.List[ThreadHistoryEntry],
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
