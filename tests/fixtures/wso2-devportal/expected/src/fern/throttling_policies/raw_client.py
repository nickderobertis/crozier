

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
from ..types.error import Error
from ..types.throttling_policy import ThrottlingPolicy
from ..types.throttling_policy_list import ThrottlingPolicyList
from .types.get_throttling_policies_policy_level_policy_id_request_policy_level import (
    GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
)
from .types.get_throttling_policies_policy_level_request_policy_level import (
    GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
)
from pydantic import ValidationError


class RawThrottlingPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_available_throttling_policies(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThrottlingPolicyList]:
        """
        This operation can be used to get all available application or subscription level throttling policies

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelRequestPolicyLevel
            List Application or Subscription type thro.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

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
        HttpResponse[ThrottlingPolicyList]
            OK.
            List of throttling policies returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling-policies/{encode_path_param(policy_level)}",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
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
                    ThrottlingPolicyList,
                    parse_obj_as(
                        type_=ThrottlingPolicyList,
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

    def get_details_of_a_throttling_policy(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        policy_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThrottlingPolicy]:
        """
        This operation can be used to retrieve details of a single throttling policy by specifying the policy level and policy name.

        `X-WSO2-Tenant` header can be used to retrive throttling policy that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel
            List Application or Subscription type thro.

        policy_id : str
            The name of the policy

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
            f"throttling-policies/{encode_path_param(policy_level)}/{encode_path_param(policy_id)}",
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


class AsyncRawThrottlingPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_available_throttling_policies(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThrottlingPolicyList]:
        """
        This operation can be used to get all available application or subscription level throttling policies

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelRequestPolicyLevel
            List Application or Subscription type thro.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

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
        AsyncHttpResponse[ThrottlingPolicyList]
            OK.
            List of throttling policies returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling-policies/{encode_path_param(policy_level)}",
            method="GET",
            params={
                "organizationId": organization_id,
                "limit": limit,
                "offset": offset,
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
                    ThrottlingPolicyList,
                    parse_obj_as(
                        type_=ThrottlingPolicyList,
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

    async def get_details_of_a_throttling_policy(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        policy_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThrottlingPolicy]:
        """
        This operation can be used to retrieve details of a single throttling policy by specifying the policy level and policy name.

        `X-WSO2-Tenant` header can be used to retrive throttling policy that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel
            List Application or Subscription type thro.

        policy_id : str
            The name of the policy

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
            f"throttling-policies/{encode_path_param(policy_level)}/{encode_path_param(policy_id)}",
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
