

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
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_failed_error import PreconditionFailedError
from ..errors.unsupported_media_type_error import UnsupportedMediaTypeError
from ..types.custom_attribute import CustomAttribute
from ..types.error import Error
from ..types.subscription_throttle_policy import SubscriptionThrottlePolicy
from ..types.subscription_throttle_policy_list import SubscriptionThrottlePolicyList
from ..types.throttle_limit import ThrottleLimit
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubscriptionPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_subscription_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionThrottlePolicyList]:
        """
        Get all Subscription level throttle policies

        Parameters
        ----------
        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubscriptionThrottlePolicyList]
            OK.
            Policies returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "throttling/policies/subscription",
            method="GET",
            headers={
                "Accept": "JSON",
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "If-Modified-Since": str(if_modified_since) if if_modified_since is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicyList,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicyList,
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

    def add_a_subscription_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        billing_plan: typing.Optional[str] = OMIT,
        custom_attributes: typing.Optional[typing.Sequence[CustomAttribute]] = OMIT,
        rate_limit_count: typing.Optional[int] = OMIT,
        rate_limit_time_unit: typing.Optional[str] = OMIT,
        stop_on_quota_reach: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionThrottlePolicy]:
        """
        Add a Subscription level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        billing_plan : typing.Optional[str]

        custom_attributes : typing.Optional[typing.Sequence[CustomAttribute]]
            Custom attributes added to the Subscription Throttle policy

        rate_limit_count : typing.Optional[int]

        rate_limit_time_unit : typing.Optional[str]

        stop_on_quota_reach : typing.Optional[bool]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubscriptionThrottlePolicy]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = self._client_wrapper.httpx_client.request(
            "throttling/policies/subscription",
            method="POST",
            json={
                "billingPlan": billing_plan,
                "customAttributes": convert_and_respect_annotation_metadata(
                    object_=custom_attributes, annotation=typing.Sequence[CustomAttribute], direction="write"
                ),
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
                "rateLimitCount": rate_limit_count,
                "rateLimitTimeUnit": rate_limit_time_unit,
                "stopOnQuotaReach": stop_on_quota_reach,
                "description": description,
                "displayName": display_name,
                "isDeployed": is_deployed,
                "policyId": policy_id,
                "policyName": policy_name,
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
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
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

    def retrieve_a_subscription_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionThrottlePolicy]:
        """
        Retrieve a Subscription Policy providing the policy name.

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubscriptionThrottlePolicy]
            OK.
            Policy returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "If-Modified-Since": str(if_modified_since) if if_modified_since is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def update_a_subscription_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        billing_plan: typing.Optional[str] = OMIT,
        custom_attributes: typing.Optional[typing.Sequence[CustomAttribute]] = OMIT,
        rate_limit_count: typing.Optional[int] = OMIT,
        rate_limit_time_unit: typing.Optional[str] = OMIT,
        stop_on_quota_reach: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionThrottlePolicy]:
        """
        Update a Subscription level throttle policy

        Parameters
        ----------
        policy_id_ : str
            Thorttle policy UUID

        default_limit : ThrottleLimit

        policy_name : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        billing_plan : typing.Optional[str]

        custom_attributes : typing.Optional[typing.Sequence[CustomAttribute]]
            Custom attributes added to the Subscription Throttle policy

        rate_limit_count : typing.Optional[int]

        rate_limit_time_unit : typing.Optional[str]

        stop_on_quota_reach : typing.Optional[bool]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubscriptionThrottlePolicy]
            OK.
            Policy updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id_)}",
            method="PUT",
            json={
                "billingPlan": billing_plan,
                "customAttributes": convert_and_respect_annotation_metadata(
                    object_=custom_attributes, annotation=typing.Sequence[CustomAttribute], direction="write"
                ),
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
                "rateLimitCount": rate_limit_count,
                "rateLimitTimeUnit": rate_limit_time_unit,
                "stopOnQuotaReach": stop_on_quota_reach,
                "description": description,
                "displayName": display_name,
                "isDeployed": is_deployed,
                "policyId": policy_id,
                "policyName": policy_name,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "If-Unmodified-Since": str(if_unmodified_since) if if_unmodified_since is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 412:
                raise PreconditionFailedError(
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

    def delete_a_subscription_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a Subscription level throttle policy

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id)}",
            method="DELETE",
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
                "If-Unmodified-Since": str(if_unmodified_since) if if_unmodified_since is not None else None,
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
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 412:
                raise PreconditionFailedError(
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


class AsyncRawSubscriptionPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_subscription_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionThrottlePolicyList]:
        """
        Get all Subscription level throttle policies

        Parameters
        ----------
        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubscriptionThrottlePolicyList]
            OK.
            Policies returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "throttling/policies/subscription",
            method="GET",
            headers={
                "Accept": "JSON",
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "If-Modified-Since": str(if_modified_since) if if_modified_since is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicyList,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicyList,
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

    async def add_a_subscription_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        billing_plan: typing.Optional[str] = OMIT,
        custom_attributes: typing.Optional[typing.Sequence[CustomAttribute]] = OMIT,
        rate_limit_count: typing.Optional[int] = OMIT,
        rate_limit_time_unit: typing.Optional[str] = OMIT,
        stop_on_quota_reach: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionThrottlePolicy]:
        """
        Add a Subscription level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        billing_plan : typing.Optional[str]

        custom_attributes : typing.Optional[typing.Sequence[CustomAttribute]]
            Custom attributes added to the Subscription Throttle policy

        rate_limit_count : typing.Optional[int]

        rate_limit_time_unit : typing.Optional[str]

        stop_on_quota_reach : typing.Optional[bool]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubscriptionThrottlePolicy]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "throttling/policies/subscription",
            method="POST",
            json={
                "billingPlan": billing_plan,
                "customAttributes": convert_and_respect_annotation_metadata(
                    object_=custom_attributes, annotation=typing.Sequence[CustomAttribute], direction="write"
                ),
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
                "rateLimitCount": rate_limit_count,
                "rateLimitTimeUnit": rate_limit_time_unit,
                "stopOnQuotaReach": stop_on_quota_reach,
                "description": description,
                "displayName": display_name,
                "isDeployed": is_deployed,
                "policyId": policy_id,
                "policyName": policy_name,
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
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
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

    async def retrieve_a_subscription_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionThrottlePolicy]:
        """
        Retrieve a Subscription Policy providing the policy name.

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubscriptionThrottlePolicy]
            OK.
            Policy returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "If-Modified-Since": str(if_modified_since) if if_modified_since is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def update_a_subscription_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        billing_plan: typing.Optional[str] = OMIT,
        custom_attributes: typing.Optional[typing.Sequence[CustomAttribute]] = OMIT,
        rate_limit_count: typing.Optional[int] = OMIT,
        rate_limit_time_unit: typing.Optional[str] = OMIT,
        stop_on_quota_reach: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionThrottlePolicy]:
        """
        Update a Subscription level throttle policy

        Parameters
        ----------
        policy_id_ : str
            Thorttle policy UUID

        default_limit : ThrottleLimit

        policy_name : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        billing_plan : typing.Optional[str]

        custom_attributes : typing.Optional[typing.Sequence[CustomAttribute]]
            Custom attributes added to the Subscription Throttle policy

        rate_limit_count : typing.Optional[int]

        rate_limit_time_unit : typing.Optional[str]

        stop_on_quota_reach : typing.Optional[bool]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubscriptionThrottlePolicy]
            OK.
            Policy updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id_)}",
            method="PUT",
            json={
                "billingPlan": billing_plan,
                "customAttributes": convert_and_respect_annotation_metadata(
                    object_=custom_attributes, annotation=typing.Sequence[CustomAttribute], direction="write"
                ),
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
                "rateLimitCount": rate_limit_count,
                "rateLimitTimeUnit": rate_limit_time_unit,
                "stopOnQuotaReach": stop_on_quota_reach,
                "description": description,
                "displayName": display_name,
                "isDeployed": is_deployed,
                "policyId": policy_id,
                "policyName": policy_name,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "If-Unmodified-Since": str(if_unmodified_since) if if_unmodified_since is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubscriptionThrottlePolicy,
                    parse_obj_as(
                        type_=SubscriptionThrottlePolicy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 412:
                raise PreconditionFailedError(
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

    async def delete_a_subscription_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a Subscription level throttle policy

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling/policies/subscription/{encode_path_param(policy_id)}",
            method="DELETE",
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
                "If-Unmodified-Since": str(if_unmodified_since) if if_unmodified_since is not None else None,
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
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 412:
                raise PreconditionFailedError(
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
