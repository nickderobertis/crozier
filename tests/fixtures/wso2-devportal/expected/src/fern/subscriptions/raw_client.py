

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
from ..types.additional_subscription_info_list import AdditionalSubscriptionInfoList
from ..types.api_info import ApiInfo
from ..types.application_info import ApplicationInfo
from ..types.error import Error
from ..types.subscription import Subscription
from ..types.subscription_list import SubscriptionList
from ..types.subscription_status import SubscriptionStatus
from ..types.workflow_response import WorkflowResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubscriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_subscriptions(
        self,
        *,
        organization_id: str,
        api_id: typing.Optional[str] = None,
        application_id: typing.Optional[str] = None,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubscriptionList]:
        """
        This operation can be used to retrieve a list of subscriptions of the user associated with the provided access token. This operation is capable of

        1. Retrieving applications which are subscribed to a specific API.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?apiId=c43a325c-260b-4302-81cb-768eafaa3aed`

        2. Retrieving APIs which are subscribed by a specific application.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?applicationId=c43a325c-260b-4302-81cb-768eafaa3aed`

        **IMPORTANT:**
        * It is mandatory to provide either **apiId** or **applicationId**.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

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
        HttpResponse[SubscriptionList]
            OK.
            Subscription list returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="GET",
            params={
                "organizationId": organization_id,
                "apiId": api_id,
                "applicationId": application_id,
                "groupId": group_id,
                "offset": offset,
                "limit": limit,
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
                    SubscriptionList,
                    parse_obj_as(
                        type_=SubscriptionList,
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

    def add_a_new_subscription(
        self,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Subscription]:
        """
        This operation can be used to add a new subscription providing the id of the API and the application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Subscription]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "subscriptionId": subscription_id,
                "applicationId": application_id,
                "apiId": api_id,
                "apiInfo": convert_and_respect_annotation_metadata(
                    object_=api_info, annotation=ApiInfo, direction="write"
                ),
                "applicationInfo": convert_and_respect_annotation_metadata(
                    object_=application_info, annotation=ApplicationInfo, direction="write"
                ),
                "throttlingPolicy": throttling_policy,
                "requestedThrottlingPolicy": requested_throttling_policy,
                "status": status,
                "redirectionParams": redirection_params,
            },
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    def add_new_subscriptions(
        self,
        *,
        organization_id: str,
        request: typing.Sequence[Subscription],
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Subscription]]:
        """
        This operation can be used to add a new subscriptions providing the ids of the APIs and the applications.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request : typing.Sequence[Subscription]

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Subscription]]
            OK.
            Successful response with the newly created objects as entity in the body.
        """
        _response = self._client_wrapper.httpx_client.request(
            "subscriptions/multiple",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Subscription], direction="write"
            ),
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Subscription],
                    parse_obj_as(
                        type_=typing.List[Subscription],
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

    def get_additional_info_of_api_subscriptions(
        self,
        api_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AdditionalSubscriptionInfoList]:
        """
        This operation can be used to retrieve all additional Information of subscriptions attached to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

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
        HttpResponse[AdditionalSubscriptionInfoList]
            OK.
            Types and fields returned successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(api_id)}/additionalInfo",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
                "offset": offset,
                "limit": limit,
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
                    AdditionalSubscriptionInfoList,
                    parse_obj_as(
                        type_=AdditionalSubscriptionInfoList,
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

    def get_details_of_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Subscription]:
        """
        This operation can be used to get details of a single subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Subscription]
            OK.
            Subscription returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    def update_existing_subscription(
        self,
        subscription_id_: str,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Subscription]:
        """
        This operation can be used to update a subscription providing the subscription id, api id, application Id, status and updated throttling policy tier.

        Parameters
        ----------
        subscription_id_ : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Subscription]
            Subscription Updated.
            Successful response with the updated object as entity in the body.
            Location header contains URL of newly updates entity.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "subscriptionId": subscription_id,
                "applicationId": application_id,
                "apiId": api_id,
                "apiInfo": convert_and_respect_annotation_metadata(
                    object_=api_info, annotation=ApiInfo, direction="write"
                ),
                "applicationInfo": convert_and_respect_annotation_metadata(
                    object_=application_info, annotation=ApplicationInfo, direction="write"
                ),
                "throttlingPolicy": throttling_policy,
                "requestedThrottlingPolicy": requested_throttling_policy,
                "status": status,
                "redirectionParams": redirection_params,
            },
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def remove_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkflowResponse]:
        """
        This operation can be used to remove a subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowResponse]
            Accepted.
            The request has been accepted.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}",
            method="DELETE",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowResponse,
                    parse_obj_as(
                        type_=WorkflowResponse,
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


class AsyncRawSubscriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_subscriptions(
        self,
        *,
        organization_id: str,
        api_id: typing.Optional[str] = None,
        application_id: typing.Optional[str] = None,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubscriptionList]:
        """
        This operation can be used to retrieve a list of subscriptions of the user associated with the provided access token. This operation is capable of

        1. Retrieving applications which are subscribed to a specific API.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?apiId=c43a325c-260b-4302-81cb-768eafaa3aed`

        2. Retrieving APIs which are subscribed by a specific application.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?applicationId=c43a325c-260b-4302-81cb-768eafaa3aed`

        **IMPORTANT:**
        * It is mandatory to provide either **apiId** or **applicationId**.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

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
        AsyncHttpResponse[SubscriptionList]
            OK.
            Subscription list returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="GET",
            params={
                "organizationId": organization_id,
                "apiId": api_id,
                "applicationId": application_id,
                "groupId": group_id,
                "offset": offset,
                "limit": limit,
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
                    SubscriptionList,
                    parse_obj_as(
                        type_=SubscriptionList,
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

    async def add_a_new_subscription(
        self,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Subscription]:
        """
        This operation can be used to add a new subscription providing the id of the API and the application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Subscription]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "subscriptionId": subscription_id,
                "applicationId": application_id,
                "apiId": api_id,
                "apiInfo": convert_and_respect_annotation_metadata(
                    object_=api_info, annotation=ApiInfo, direction="write"
                ),
                "applicationInfo": convert_and_respect_annotation_metadata(
                    object_=application_info, annotation=ApplicationInfo, direction="write"
                ),
                "throttlingPolicy": throttling_policy,
                "requestedThrottlingPolicy": requested_throttling_policy,
                "status": status,
                "redirectionParams": redirection_params,
            },
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    async def add_new_subscriptions(
        self,
        *,
        organization_id: str,
        request: typing.Sequence[Subscription],
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Subscription]]:
        """
        This operation can be used to add a new subscriptions providing the ids of the APIs and the applications.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request : typing.Sequence[Subscription]

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Subscription]]
            OK.
            Successful response with the newly created objects as entity in the body.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subscriptions/multiple",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Subscription], direction="write"
            ),
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Subscription],
                    parse_obj_as(
                        type_=typing.List[Subscription],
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

    async def get_additional_info_of_api_subscriptions(
        self,
        api_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AdditionalSubscriptionInfoList]:
        """
        This operation can be used to retrieve all additional Information of subscriptions attached to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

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
        AsyncHttpResponse[AdditionalSubscriptionInfoList]
            OK.
            Types and fields returned successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(api_id)}/additionalInfo",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
                "offset": offset,
                "limit": limit,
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
                    AdditionalSubscriptionInfoList,
                    parse_obj_as(
                        type_=AdditionalSubscriptionInfoList,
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

    async def get_details_of_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Subscription]:
        """
        This operation can be used to get details of a single subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Subscription]
            OK.
            Subscription returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    async def update_existing_subscription(
        self,
        subscription_id_: str,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Subscription]:
        """
        This operation can be used to update a subscription providing the subscription id, api id, application Id, status and updated throttling policy tier.

        Parameters
        ----------
        subscription_id_ : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Subscription]
            Subscription Updated.
            Successful response with the updated object as entity in the body.
            Location header contains URL of newly updates entity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "subscriptionId": subscription_id,
                "applicationId": application_id,
                "apiId": api_id,
                "apiInfo": convert_and_respect_annotation_metadata(
                    object_=api_info, annotation=ApiInfo, direction="write"
                ),
                "applicationInfo": convert_and_respect_annotation_metadata(
                    object_=application_info, annotation=ApplicationInfo, direction="write"
                ),
                "throttlingPolicy": throttling_policy,
                "requestedThrottlingPolicy": requested_throttling_policy,
                "status": status,
                "redirectionParams": redirection_params,
            },
            headers={
                "content-type": "application/json",
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def remove_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkflowResponse]:
        """
        This operation can be used to remove a subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowResponse]
            Accepted.
            The request has been accepted.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(subscription_id)}",
            method="DELETE",
            params={
                "organizationId": organization_id,
            },
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowResponse,
                    parse_obj_as(
                        type_=WorkflowResponse,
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
