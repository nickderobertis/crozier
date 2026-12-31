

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.attempt import Attempt
from ..types.attempt_paginated_result import AttemptPaginatedResult
from ..types.destination import Destination
from ..types.destination_create import DestinationCreate
from ..types.destination_update import DestinationUpdate
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.list_tenant_destinations_request_type import ListTenantDestinationsRequestType
from ..types.not_found import NotFound
from ..types.operator import Operator
from ..types.success_response import SuccessResponse
from ..types.unauthorized import Unauthorized
from .types.list_tenant_destination_attempts_request_dir import ListTenantDestinationAttemptsRequestDir
from .types.list_tenant_destination_attempts_request_order_by import ListTenantDestinationAttemptsRequestOrderBy
from .types.list_tenant_destination_attempts_request_status import ListTenantDestinationAttemptsRequestStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDestinationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_tenant_destinations(
        self,
        tenant_id: str,
        *,
        type: typing.Optional[ListTenantDestinationsRequestType] = None,
        topics: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Destination]]:
        """
        Return a list of the destinations for the tenant. The endpoint is not paged.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        type : typing.Optional[ListTenantDestinationsRequestType]
            Filter destinations by type(s). Use bracket notation for multiple values (e.g., `type[0]=webhook&type[1]=aws_sqs`).

        topics : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter destinations by supported topic(s). Use bracket notation for multiple values (e.g., `topics[0]=user.created&topics[1]=user.deleted`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Destination]]
            A list of destinations.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations",
            method="GET",
            params={
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=ListTenantDestinationsRequestType, direction="write"
                ),
                "topics": topics,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Destination],
                    parse_obj_as(
                        type_=typing.List[Destination],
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

    def create_tenant_destination(
        self, tenant_id: str, *, request: DestinationCreate, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Destination]:
        """
        Creates a new destination for the tenant. The request body structure depends on the `type`.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request : DestinationCreate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Destination]
            Destination created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=DestinationCreate, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Destination]:
        """
        Retrieves details for a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Destination]
            Destination details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    def delete_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SuccessResponse]:
        """
        Deletes a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SuccessResponse]
            Success confirmation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SuccessResponse,
                    parse_obj_as(
                        type_=SuccessResponse,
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

    def update_tenant_destination(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        request: DestinationUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Destination]:
        """
        Updates the configuration of an existing destination. The request body structure depends on the destination's `type`. Type itself cannot be updated. May return an OAuth redirect URL for certain types.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request : DestinationUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Destination]
            Destination updated successfully or OAuth redirect needed.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=DestinationUpdate, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def enable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Destination]:
        """
        Enables a previously disabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Destination]
            Destination enabled successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/enable",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    def disable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Destination]:
        """
        Disables a previously enabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Destination]
            Destination disabled successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/disable",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    def list_tenant_destination_attempts(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        status: typing.Optional[ListTenantDestinationAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListTenantDestinationAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListTenantDestinationAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AttemptPaginatedResult]:
        """
        Retrieves a paginated list of attempts scoped to a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        status : typing.Optional[ListTenantDestinationAttemptsRequestStatus]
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

        order_by : typing.Optional[ListTenantDestinationAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListTenantDestinationAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AttemptPaginatedResult]
            A paginated list of attempts for the destination.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/attempts",
            method="GET",
            params={
                "event_id": event_id,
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

    def get_tenant_destination_attempt(
        self,
        tenant_id: str,
        destination_id: str,
        attempt_id: str,
        *,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attempt]:
        """
        Retrieves details for a specific attempt scoped to a destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        attempt_id : str
            The ID of the attempt.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary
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
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/attempts/{encode_path_param(attempt_id)}",
            method="GET",
            params={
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


class AsyncRawDestinationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_tenant_destinations(
        self,
        tenant_id: str,
        *,
        type: typing.Optional[ListTenantDestinationsRequestType] = None,
        topics: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Destination]]:
        """
        Return a list of the destinations for the tenant. The endpoint is not paged.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        type : typing.Optional[ListTenantDestinationsRequestType]
            Filter destinations by type(s). Use bracket notation for multiple values (e.g., `type[0]=webhook&type[1]=aws_sqs`).

        topics : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter destinations by supported topic(s). Use bracket notation for multiple values (e.g., `topics[0]=user.created&topics[1]=user.deleted`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Destination]]
            A list of destinations.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations",
            method="GET",
            params={
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=ListTenantDestinationsRequestType, direction="write"
                ),
                "topics": topics,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Destination],
                    parse_obj_as(
                        type_=typing.List[Destination],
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

    async def create_tenant_destination(
        self, tenant_id: str, *, request: DestinationCreate, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Destination]:
        """
        Creates a new destination for the tenant. The request body structure depends on the `type`.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request : DestinationCreate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Destination]
            Destination created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=DestinationCreate, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Destination]:
        """
        Retrieves details for a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Destination]
            Destination details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    async def delete_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SuccessResponse]:
        """
        Deletes a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SuccessResponse]
            Success confirmation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SuccessResponse,
                    parse_obj_as(
                        type_=SuccessResponse,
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

    async def update_tenant_destination(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        request: DestinationUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Destination]:
        """
        Updates the configuration of an existing destination. The request body structure depends on the destination's `type`. Type itself cannot be updated. May return an OAuth redirect URL for certain types.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request : DestinationUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Destination]
            Destination updated successfully or OAuth redirect needed.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=DestinationUpdate, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def enable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Destination]:
        """
        Enables a previously disabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Destination]
            Destination enabled successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/enable",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    async def disable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Destination]:
        """
        Disables a previously enabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Destination]
            Destination disabled successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/disable",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Destination,
                    parse_obj_as(
                        type_=Destination,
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

    async def list_tenant_destination_attempts(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        status: typing.Optional[ListTenantDestinationAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListTenantDestinationAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListTenantDestinationAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AttemptPaginatedResult]:
        """
        Retrieves a paginated list of attempts scoped to a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        status : typing.Optional[ListTenantDestinationAttemptsRequestStatus]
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

        order_by : typing.Optional[ListTenantDestinationAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListTenantDestinationAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AttemptPaginatedResult]
            A paginated list of attempts for the destination.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/attempts",
            method="GET",
            params={
                "event_id": event_id,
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

    async def get_tenant_destination_attempt(
        self,
        tenant_id: str,
        destination_id: str,
        attempt_id: str,
        *,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attempt]:
        """
        Retrieves details for a specific attempt scoped to a destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        attempt_id : str
            The ID of the attempt.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary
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
            f"tenants/{encode_path_param(tenant_id)}/destinations/{encode_path_param(destination_id)}/attempts/{encode_path_param(attempt_id)}",
            method="GET",
            params={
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
