

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..types.api import Api
from ..types.api_list import ApiList
from ..types.error import Error
from ..types.throttling_policy import ThrottlingPolicy
from pydantic import ValidationError


class RawApIsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_search_ap_is(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiList]:
        """
        This operation provides you a list of available APIs qualifying under a given search condition.

        Each retrieved API is represented with a minimal amount of attributes. If you want to get complete details of an API, you need to use **Get details of an API** operation.

        This operation supports retrieving APIs of other tenants. The required tenant domain need to be specified as a header `X-WSO2-Tenant`. If not specified super tenant's APIs will be retrieved. If you used an Authorization header, the user's tenant associated with the access token will be used.

        **NOTE:**
        * By default, this operation retrieves Published APIs. In order to retrieve Prototyped APIs, you need to use **query** parameter and specify **status:PROTOTYPED**.
        * This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search condition**.

            You can search in attributes by using an **"<attribute>:"** modifier.

            Eg.
            "provider:wso2" will match an API if the provider of the API is exactly "wso2".

            Additionally you can use wildcards.

            Eg.
            "provider:wso2*" will match an API if the provider of the API starts with "wso2".

            Supported attribute modifiers are [**version, context, status,
            description, doc, provider, tag**]

            To search by API Properties provide the query in below format.

            **property_name:property_value**

            Eg.
            "environment:test" where environment is the property name and test is the propert value.

            If no advanced attribute modifier has been specified, search will match the
            given query string against API Name.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiList]
            OK.
            List of qualifying APIs is returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            "apis",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
                "query": query,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiList,
                    parse_obj_as(
                        type_=ApiList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_details_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Api]:
        """
        Using this operation, you can retrieve complete details of a single API. You need to provide the Id of the API to retrive it.

        `X-WSO2-Tenant` header can be used to retrieve an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles. \\n

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Api]
            OK.
            Requested API is returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Api,
                    parse_obj_as(
                        type_=Api,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_swagger_definition(
        self,
        api_id: str,
        *,
        organization_id: str,
        environment_name: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        You can use this operation to retrieve the swagger definition of an API.

         `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        environment_name : typing.Optional[str]
            Name of the API gateway environment.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK.
            Requested swagger document of the API is returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/swagger",
            method="GET",
            params={
                "organizationId": organization_id,
                "environmentName": environment_name,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_graph_ql_definition(
        self,
        api_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        You can use this operation to retrieve the GraphQL schema definition of a GraphQL API.

         `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK.
            Requested swagger document of the API is returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-schema",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_wsdl_of_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        environment_name: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        This operation can be used to retrieve the swagger definition of an API.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        environment_name : typing.Optional[str]
            Name of the API gateway environment.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/wsdl",
            method="GET",
            params={
                "organizationId": organization_id,
                "environmentName": environment_name,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_thumbnail_image(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        This operation can be used to download a thumbnail image of an API.

        `X-WSO2-Tenant` header can be used to retrive a thumbnail of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's thumbnail, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/thumbnail",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_details_of_the_subscription_throttling_policies_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThrottlingPolicy]:
        """
        This operation can be used to retrieve details of the subscription throttling policy of an API by specifying the API Id.

        `X-WSO2-Tenant` header can be used to retrive API subscription throttling policies that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThrottlingPolicy]
            OK.
            Throttling Policy returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/subscription-policies",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThrottlingPolicy,
                    parse_obj_as(
                        type_=ThrottlingPolicy,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawApIsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_search_ap_is(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiList]:
        """
        This operation provides you a list of available APIs qualifying under a given search condition.

        Each retrieved API is represented with a minimal amount of attributes. If you want to get complete details of an API, you need to use **Get details of an API** operation.

        This operation supports retrieving APIs of other tenants. The required tenant domain need to be specified as a header `X-WSO2-Tenant`. If not specified super tenant's APIs will be retrieved. If you used an Authorization header, the user's tenant associated with the access token will be used.

        **NOTE:**
        * By default, this operation retrieves Published APIs. In order to retrieve Prototyped APIs, you need to use **query** parameter and specify **status:PROTOTYPED**.
        * This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search condition**.

            You can search in attributes by using an **"<attribute>:"** modifier.

            Eg.
            "provider:wso2" will match an API if the provider of the API is exactly "wso2".

            Additionally you can use wildcards.

            Eg.
            "provider:wso2*" will match an API if the provider of the API starts with "wso2".

            Supported attribute modifiers are [**version, context, status,
            description, doc, provider, tag**]

            To search by API Properties provide the query in below format.

            **property_name:property_value**

            Eg.
            "environment:test" where environment is the property name and test is the propert value.

            If no advanced attribute modifier has been specified, search will match the
            given query string against API Name.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiList]
            OK.
            List of qualifying APIs is returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "apis",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
                "query": query,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiList,
                    parse_obj_as(
                        type_=ApiList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_details_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Api]:
        """
        Using this operation, you can retrieve complete details of a single API. You need to provide the Id of the API to retrive it.

        `X-WSO2-Tenant` header can be used to retrieve an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles. \\n

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Api]
            OK.
            Requested API is returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Api,
                    parse_obj_as(
                        type_=Api,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_swagger_definition(
        self,
        api_id: str,
        *,
        organization_id: str,
        environment_name: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        You can use this operation to retrieve the swagger definition of an API.

         `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        environment_name : typing.Optional[str]
            Name of the API gateway environment.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK.
            Requested swagger document of the API is returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/swagger",
            method="GET",
            params={
                "organizationId": organization_id,
                "environmentName": environment_name,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_graph_ql_definition(
        self,
        api_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        You can use this operation to retrieve the GraphQL schema definition of a GraphQL API.

         `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK.
            Requested swagger document of the API is returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/graphql-schema",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_wsdl_of_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        environment_name: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        This operation can be used to retrieve the swagger definition of an API.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        environment_name : typing.Optional[str]
            Name of the API gateway environment.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/wsdl",
            method="GET",
            params={
                "organizationId": organization_id,
                "environmentName": environment_name,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_thumbnail_image(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        This operation can be used to download a thumbnail image of an API.

        `X-WSO2-Tenant` header can be used to retrive a thumbnail of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        **NOTE:**
        * This operation does not require an Authorization header by default. But in order to see a restricted API's thumbnail, you need to provide Authorization header.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/thumbnail",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_details_of_the_subscription_throttling_policies_of_an_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThrottlingPolicy]:
        """
        This operation can be used to retrieve details of the subscription throttling policy of an API by specifying the API Id.

        `X-WSO2-Tenant` header can be used to retrive API subscription throttling policies that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThrottlingPolicy]
            OK.
            Throttling Policy returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"apis/{encode_path_param(api_id)}/subscription-policies",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThrottlingPolicy,
                    parse_obj_as(
                        type_=ThrottlingPolicy,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
