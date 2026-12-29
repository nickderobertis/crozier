

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.queue_job_response_dto import QueueJobResponseDto
from ..types.queue_job_status import QueueJobStatus
from ..types.queue_name import QueueName
from ..types.queue_response_dto import QueueResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawQueuesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_queues(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[QueueResponseDto]]:
        """
        Retrieves a list of queues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[QueueResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "queues",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueResponseDto],
                    parse_obj_as(
                        type_=typing.List[QueueResponseDto],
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

    def get_queue(
        self, name: QueueName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[QueueResponseDto]:
        """
        Retrieves a specific queue by its name.

        Parameters
        ----------
        name : QueueName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueueResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueueResponseDto,
                    parse_obj_as(
                        type_=QueueResponseDto,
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

    def update_queue(
        self,
        name: QueueName,
        *,
        is_paused: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[QueueResponseDto]:
        """
        Change the paused status of a specific queue.

        Parameters
        ----------
        name : QueueName

        is_paused : typing.Optional[bool]
            Whether to pause the queue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueueResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}",
            method="PUT",
            json={
                "isPaused": is_paused,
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
                    QueueResponseDto,
                    parse_obj_as(
                        type_=QueueResponseDto,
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

    def get_queue_jobs(
        self,
        name: QueueName,
        *,
        status: typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[QueueJobResponseDto]]:
        """
        Retrieves a list of queue jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        status : typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]]
            Filter jobs by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[QueueJobResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}/jobs",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueJobResponseDto],
                    parse_obj_as(
                        type_=typing.List[QueueJobResponseDto],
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

    def empty_queue(
        self,
        name: QueueName,
        *,
        failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Removes all jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        failed : typing.Optional[bool]
            If true, will also remove failed jobs from the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}/jobs",
            method="DELETE",
            json={
                "failed": failed,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawQueuesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_queues(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[QueueResponseDto]]:
        """
        Retrieves a list of queues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[QueueResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "queues",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueResponseDto],
                    parse_obj_as(
                        type_=typing.List[QueueResponseDto],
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

    async def get_queue(
        self, name: QueueName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[QueueResponseDto]:
        """
        Retrieves a specific queue by its name.

        Parameters
        ----------
        name : QueueName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueueResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueueResponseDto,
                    parse_obj_as(
                        type_=QueueResponseDto,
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

    async def update_queue(
        self,
        name: QueueName,
        *,
        is_paused: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[QueueResponseDto]:
        """
        Change the paused status of a specific queue.

        Parameters
        ----------
        name : QueueName

        is_paused : typing.Optional[bool]
            Whether to pause the queue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueueResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}",
            method="PUT",
            json={
                "isPaused": is_paused,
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
                    QueueResponseDto,
                    parse_obj_as(
                        type_=QueueResponseDto,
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

    async def get_queue_jobs(
        self,
        name: QueueName,
        *,
        status: typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[QueueJobResponseDto]]:
        """
        Retrieves a list of queue jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        status : typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]]
            Filter jobs by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[QueueJobResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}/jobs",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueJobResponseDto],
                    parse_obj_as(
                        type_=typing.List[QueueJobResponseDto],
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

    async def empty_queue(
        self,
        name: QueueName,
        *,
        failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Removes all jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        failed : typing.Optional[bool]
            If true, will also remove failed jobs from the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(name)}/jobs",
            method="DELETE",
            json={
                "failed": failed,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
