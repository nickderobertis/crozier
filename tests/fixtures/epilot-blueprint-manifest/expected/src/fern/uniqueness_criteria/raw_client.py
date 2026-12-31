

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.uniqueness_criteria import UniquenessCriteria
from ..types.uniqueness_criteria_resource_type import UniquenessCriteriaResourceType
from .types.list_uniqueness_criteria_response import ListUniquenessCriteriaResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUniquenessCriteriaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_uniqueness_criteria(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListUniquenessCriteriaResponse]:
        """
        List all custom uniqueness criteria configured for the caller's organization.
        These overrides are applied during install (V2 and V3) when matching incoming
        resources against existing ones in the destination org, replacing the default
        per-resource-type field set with the caller's chosen fields (AND-combined).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListUniquenessCriteriaResponse]
            All configured criteria for the org
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/uniqueness-criteria",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListUniquenessCriteriaResponse,
                    parse_obj_as(
                        type_=ListUniquenessCriteriaResponse,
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

    def get_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UniquenessCriteria]:
        """
        Get the configured uniqueness criteria for a specific resource type, if any.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UniquenessCriteria]
            Configured criteria for the resource type
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UniquenessCriteria,
                    parse_obj_as(
                        type_=UniquenessCriteria,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def put_uniqueness_criteria(
        self,
        resource_type: UniquenessCriteriaResourceType,
        *,
        fields: typing.Sequence[str],
        propagated_to: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UniquenessCriteria]:
        """
        Set or replace the uniqueness criteria for a resource type. The provided fields
        must be valid attributes on the resource's schema (the UI typically loads the
        schema to populate options). All listed fields are AND-combined during matching.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        fields : typing.Sequence[str]

        propagated_to : typing.Optional[typing.Sequence[str]]
            Org IDs this rule was also applied to (the UI's "Also apply to"
            selection). Stored so the selection survives reloads; each target
            org still holds its own criteria row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UniquenessCriteria]
            Stored criteria
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="PUT",
            json={
                "fields": fields,
                "propagated_to": propagated_to,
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
                    UniquenessCriteria,
                    parse_obj_as(
                        type_=UniquenessCriteria,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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

    def delete_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Remove the custom criteria for a resource type, reverting to the default fields.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawUniquenessCriteriaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_uniqueness_criteria(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListUniquenessCriteriaResponse]:
        """
        List all custom uniqueness criteria configured for the caller's organization.
        These overrides are applied during install (V2 and V3) when matching incoming
        resources against existing ones in the destination org, replacing the default
        per-resource-type field set with the caller's chosen fields (AND-combined).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListUniquenessCriteriaResponse]
            All configured criteria for the org
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/uniqueness-criteria",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListUniquenessCriteriaResponse,
                    parse_obj_as(
                        type_=ListUniquenessCriteriaResponse,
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

    async def get_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UniquenessCriteria]:
        """
        Get the configured uniqueness criteria for a specific resource type, if any.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UniquenessCriteria]
            Configured criteria for the resource type
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UniquenessCriteria,
                    parse_obj_as(
                        type_=UniquenessCriteria,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def put_uniqueness_criteria(
        self,
        resource_type: UniquenessCriteriaResourceType,
        *,
        fields: typing.Sequence[str],
        propagated_to: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UniquenessCriteria]:
        """
        Set or replace the uniqueness criteria for a resource type. The provided fields
        must be valid attributes on the resource's schema (the UI typically loads the
        schema to populate options). All listed fields are AND-combined during matching.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        fields : typing.Sequence[str]

        propagated_to : typing.Optional[typing.Sequence[str]]
            Org IDs this rule was also applied to (the UI's "Also apply to"
            selection). Stored so the selection survives reloads; each target
            org still holds its own criteria row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UniquenessCriteria]
            Stored criteria
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="PUT",
            json={
                "fields": fields,
                "propagated_to": propagated_to,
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
                    UniquenessCriteria,
                    parse_obj_as(
                        type_=UniquenessCriteria,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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

    async def delete_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Remove the custom criteria for a resource type, reverting to the default fields.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/uniqueness-criteria/{encode_path_param(resource_type)}",
            method="DELETE",
            request_options=request_options,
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
