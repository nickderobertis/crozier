

import typing
from json.decoder import JSONDecodeError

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
from ..types.background_agent_job_health_response import BackgroundAgentJobHealthResponse
from ..types.background_agent_job_list_response import BackgroundAgentJobListResponse
from ..types.background_agent_job_response import BackgroundAgentJobResponse
from ..types.console_api_error_envelope import ConsoleApiErrorEnvelope
from .types.ankole_web_background_agent_job_controller_index_request_status import (
    AnkoleWebBackgroundAgentJobControllerIndexRequestStatus,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBackgroundAgentJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ankole_web_background_agent_job_controller_index(
        self,
        *,
        status: typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus] = None,
        agent: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BackgroundAgentJobListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus]


        agent : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact Job ID or a case-insensitive title fragment.

        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackgroundAgentJobListResponse]
            Background Agent Jobs
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/background-agent-jobs",
            method="GET",
            params={
                "status": status,
                "agent": agent,
                "q": q,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobListResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobListResponse,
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

    def ankole_web_background_agent_job_controller_show(
        self,
        job_id: int,
        *,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        cursor : typing.Optional[str]
            The `turns_next_cursor` of the preceding page; omit it for the newest Turns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}",
            method="GET",
            params={
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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

    def ankole_web_background_agent_job_controller_complete(
        self, job_id: int, *, result_summary: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        result_summary : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}/complete",
            method="POST",
            json={
                "result_summary": result_summary,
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
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_background_agent_job_controller_cancel(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_background_agent_job_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BackgroundAgentJobHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackgroundAgentJobHealthResponse]
            Background Agent Job health
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/background-agent-jobs/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobHealthResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobHealthResponse,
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


class AsyncRawBackgroundAgentJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ankole_web_background_agent_job_controller_index(
        self,
        *,
        status: typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus] = None,
        agent: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BackgroundAgentJobListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus]


        agent : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact Job ID or a case-insensitive title fragment.

        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackgroundAgentJobListResponse]
            Background Agent Jobs
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/background-agent-jobs",
            method="GET",
            params={
                "status": status,
                "agent": agent,
                "q": q,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobListResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobListResponse,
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

    async def ankole_web_background_agent_job_controller_show(
        self,
        job_id: int,
        *,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        cursor : typing.Optional[str]
            The `turns_next_cursor` of the preceding page; omit it for the newest Turns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}",
            method="GET",
            params={
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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

    async def ankole_web_background_agent_job_controller_complete(
        self, job_id: int, *, result_summary: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        result_summary : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}/complete",
            method="POST",
            json={
                "result_summary": result_summary,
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
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_background_agent_job_controller_cancel(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BackgroundAgentJobResponse]:
        """
        Parameters
        ----------
        job_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackgroundAgentJobResponse]
            Background Agent Job
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/background-agent-jobs/{encode_path_param(job_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_background_agent_job_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BackgroundAgentJobHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackgroundAgentJobHealthResponse]
            Background Agent Job health
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/background-agent-jobs/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackgroundAgentJobHealthResponse,
                    parse_obj_as(
                        type_=BackgroundAgentJobHealthResponse,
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
