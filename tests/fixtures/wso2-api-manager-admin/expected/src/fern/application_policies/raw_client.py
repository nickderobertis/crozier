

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
from ..types.application_throttle_policy import ApplicationThrottlePolicy
from ..types.application_throttle_policy_list import ApplicationThrottlePolicyList
from ..types.error import Error
from ..types.throttle_limit import ThrottleLimit
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_application_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationThrottlePolicyList]:
        """
        Get all Application level throttle policies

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
        HttpResponse[ApplicationThrottlePolicyList]
            OK.
            Policies returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "throttling/policies/application",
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
                    ApplicationThrottlePolicyList,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicyList,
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

    def add_an_application_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationThrottlePolicy]:
        """
        Add an Application level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationThrottlePolicy]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = self._client_wrapper.httpx_client.request(
            "throttling/policies/application",
            method="POST",
            json={
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    def retrieve_an_application_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationThrottlePolicy]:
        """
        Retrieve an Application Policy providing the policy name.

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
        HttpResponse[ApplicationThrottlePolicy]
            OK.
            Policy returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling/policies/application/{encode_path_param(policy_id)}",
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    def update_an_application_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationThrottlePolicy]:
        """
        Update an Application level throttle policy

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

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationThrottlePolicy]
            OK.
            Policy updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"throttling/policies/application/{encode_path_param(policy_id_)}",
            method="PUT",
            json={
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    def delete_an_application_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete an Application level throttle policy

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
            f"throttling/policies/application/{encode_path_param(policy_id)}",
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


class AsyncRawApplicationPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_application_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationThrottlePolicyList]:
        """
        Get all Application level throttle policies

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
        AsyncHttpResponse[ApplicationThrottlePolicyList]
            OK.
            Policies returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "throttling/policies/application",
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
                    ApplicationThrottlePolicyList,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicyList,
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

    async def add_an_application_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationThrottlePolicy]:
        """
        Add an Application level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationThrottlePolicy]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "throttling/policies/application",
            method="POST",
            json={
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    async def retrieve_an_application_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationThrottlePolicy]:
        """
        Retrieve an Application Policy providing the policy name.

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
        AsyncHttpResponse[ApplicationThrottlePolicy]
            OK.
            Policy returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling/policies/application/{encode_path_param(policy_id)}",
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    async def update_an_application_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationThrottlePolicy]:
        """
        Update an Application level throttle policy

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

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationThrottlePolicy]
            OK.
            Policy updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"throttling/policies/application/{encode_path_param(policy_id_)}",
            method="PUT",
            json={
                "defaultLimit": convert_and_respect_annotation_metadata(
                    object_=default_limit, annotation=ThrottleLimit, direction="write"
                ),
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
                    ApplicationThrottlePolicy,
                    parse_obj_as(
                        type_=ApplicationThrottlePolicy,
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

    async def delete_an_application_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete an Application level throttle policy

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
            f"throttling/policies/application/{encode_path_param(policy_id)}",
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
