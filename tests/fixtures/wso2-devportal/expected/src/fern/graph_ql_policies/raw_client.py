

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.graph_ql_query_complexity_info import GraphQlQueryComplexityInfo
from ..types.graph_ql_schema_type_list import GraphQlSchemaTypeList
from pydantic import ValidationError


class RawGraphQlPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_the_complexity_related_details_of_an_api(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GraphQlQueryComplexityInfo]:
        """
        This operation can be used to retrieve complexity related details belonging to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GraphQlQueryComplexityInfo]
            OK.
            Requested complexity details returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-policies/complexity",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GraphQlQueryComplexityInfo,
                    parse_obj_as(
                        type_=GraphQlQueryComplexityInfo,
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

    def retrieve_types_and_fields_of_a_graph_ql_schema(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GraphQlSchemaTypeList]:
        """
        This operation can be used to retrieve all types and fields of the GraphQL Schema by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GraphQlSchemaTypeList]
            OK.
            Types and fields returned successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-policies/complexity/types",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GraphQlSchemaTypeList,
                    parse_obj_as(
                        type_=GraphQlSchemaTypeList,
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


class AsyncRawGraphQlPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_the_complexity_related_details_of_an_api(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GraphQlQueryComplexityInfo]:
        """
        This operation can be used to retrieve complexity related details belonging to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GraphQlQueryComplexityInfo]
            OK.
            Requested complexity details returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-policies/complexity",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GraphQlQueryComplexityInfo,
                    parse_obj_as(
                        type_=GraphQlQueryComplexityInfo,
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

    async def retrieve_types_and_fields_of_a_graph_ql_schema(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GraphQlSchemaTypeList]:
        """
        This operation can be used to retrieve all types and fields of the GraphQL Schema by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GraphQlSchemaTypeList]
            OK.
            Types and fields returned successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-policies/complexity/types",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GraphQlSchemaTypeList,
                    parse_obj_as(
                        type_=GraphQlSchemaTypeList,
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
