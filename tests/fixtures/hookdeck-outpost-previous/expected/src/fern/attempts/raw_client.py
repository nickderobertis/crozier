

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.attempt import Attempt
from ..types.attempt_paginated_result import AttemptPaginatedResult
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.list_attempts_request_destination_type import ListAttemptsRequestDestinationType
from ..types.not_found import NotFound
from ..types.operator import Operator
from ..types.unauthorized import Unauthorized
from .types.list_attempts_request_dir import ListAttemptsRequestDir
from .types.list_attempts_request_order_by import ListAttemptsRequestOrderBy
from .types.list_attempts_request_status import ListAttemptsRequestStatus
from pydantic import ValidationError


class RawAttemptsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_attempts(
        self,
        *,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_type: typing.Optional[ListAttemptsRequestDestinationType] = None,
        status: typing.Optional[ListAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AttemptPaginatedResult]:
        """
        Retrieves a paginated list of attempts.

        When authenticated with a Tenant JWT, returns only attempts belonging to that tenant.
        When authenticated with Admin API Key, returns attempts across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns attempts from all tenants.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by destination ID(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        destination_type : typing.Optional[ListAttemptsRequestDestinationType]
            Filter attempts by destination type(s). Use bracket notation for multiple values (e.g., `destination_type[0]=webhook&destination_type[1]=aws_sqs`).

        status : typing.Optional[ListAttemptsRequestStatus]
            Filter attempts by status.

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter attempts by event time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        order_by : typing.Optional[ListAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AttemptPaginatedResult]
            A paginated list of attempts.
        """
        _response = self._client_wrapper.httpx_client.request(
            "attempts",
            method="GET",
            params={
                "tenant_id": tenant_id,
                "event_id": event_id,
                "destination_id": destination_id,
                "destination_type": convert_and_respect_annotation_metadata(
                    object_=destination_type, annotation=ListAttemptsRequestDestinationType, direction="write"
                ),
                "status": status,
                "topic": topic,
                "time": convert_and_respect_annotation_metadata(object_=time, annotation=Operator, direction="write"),
                "limit": limit,
                "next": next,
                "prev": prev,
                "include": include,
                "order_by": order_by,
                "dir": dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AttemptPaginatedResult,
                    parse_obj_as(
                        type_=AttemptPaginatedResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def get_attempt(
        self,
        attempt_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attempt]:
        """
        Retrieves details for a specific attempt.

        When authenticated with a Tenant JWT, only attempts belonging to that tenant can be accessed.
        When authenticated with Admin API Key, attempts from any tenant can be accessed.

        Parameters
        ----------
        attempt_id : str
            The ID of the attempt.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the attempt does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Attempt]
            Attempt details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"attempts/{encode_path_param(attempt_id)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
                "include": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Attempt,
                    parse_obj_as(
                        type_=Attempt,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFound,
                        parse_obj_as(
                            type_=NotFound,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawAttemptsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_attempts(
        self,
        *,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_type: typing.Optional[ListAttemptsRequestDestinationType] = None,
        status: typing.Optional[ListAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AttemptPaginatedResult]:
        """
        Retrieves a paginated list of attempts.

        When authenticated with a Tenant JWT, returns only attempts belonging to that tenant.
        When authenticated with Admin API Key, returns attempts across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns attempts from all tenants.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by destination ID(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        destination_type : typing.Optional[ListAttemptsRequestDestinationType]
            Filter attempts by destination type(s). Use bracket notation for multiple values (e.g., `destination_type[0]=webhook&destination_type[1]=aws_sqs`).

        status : typing.Optional[ListAttemptsRequestStatus]
            Filter attempts by status.

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter attempts by event time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        order_by : typing.Optional[ListAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AttemptPaginatedResult]
            A paginated list of attempts.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "attempts",
            method="GET",
            params={
                "tenant_id": tenant_id,
                "event_id": event_id,
                "destination_id": destination_id,
                "destination_type": convert_and_respect_annotation_metadata(
                    object_=destination_type, annotation=ListAttemptsRequestDestinationType, direction="write"
                ),
                "status": status,
                "topic": topic,
                "time": convert_and_respect_annotation_metadata(object_=time, annotation=Operator, direction="write"),
                "limit": limit,
                "next": next,
                "prev": prev,
                "include": include,
                "order_by": order_by,
                "dir": dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AttemptPaginatedResult,
                    parse_obj_as(
                        type_=AttemptPaginatedResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def get_attempt(
        self,
        attempt_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attempt]:
        """
        Retrieves details for a specific attempt.

        When authenticated with a Tenant JWT, only attempts belonging to that tenant can be accessed.
        When authenticated with Admin API Key, attempts from any tenant can be accessed.

        Parameters
        ----------
        attempt_id : str
            The ID of the attempt.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the attempt does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Attempt]
            Attempt details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"attempts/{encode_path_param(attempt_id)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
                "include": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Attempt,
                    parse_obj_as(
                        type_=Attempt,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFound,
                        parse_obj_as(
                            type_=NotFound,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
