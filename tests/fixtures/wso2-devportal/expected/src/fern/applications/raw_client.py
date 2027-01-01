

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
from ..errors.conflict_error import ConflictError
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_failed_error import PreconditionFailedError
from ..errors.unsupported_media_type_error import UnsupportedMediaTypeError
from ..types.application import Application
from ..types.application_key import ApplicationKey
from ..types.application_list import ApplicationList
from ..types.application_token_type import ApplicationTokenType
from ..types.error import Error
from ..types.scope_info import ScopeInfo
from ..types.workflow_response import WorkflowResponse
from .types.get_applications_request_sort_by import GetApplicationsRequestSortBy
from .types.get_applications_request_sort_order import GetApplicationsRequestSortOrder
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_search_applications(
        self,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        sort_by: typing.Optional[GetApplicationsRequestSortBy] = None,
        sort_order: typing.Optional[GetApplicationsRequestSortOrder] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationList]:
        """
        This operation can be used to retrieve list of applications that is belonged to the user associated with the provided access token.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        query : typing.Optional[str]
            **Search condition**.

            You can search for an application by specifying the name as "query" attribute.

            Eg.
            "app1" will match an application if the name is exactly "app1".

            Currently this does not support wildcards. Given name must exactly match the application name.

        sort_by : typing.Optional[GetApplicationsRequestSortBy]

        sort_order : typing.Optional[GetApplicationsRequestSortOrder]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationList]
            OK.
            Application list returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
                "query": query,
                "sortBy": sort_by,
                "sortOrder": sort_order,
                "limit": limit,
                "offset": offset,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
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

    def create_a_new_application(
        self,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        This operation can be used to create a new application specifying the details of the application in the payload.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "applicationId": application_id,
                "name": name,
                "throttlingPolicy": throttling_policy,
                "description": description,
                "tokenType": token_type,
                "status": status,
                "groups": groups,
                "subscriptionCount": subscription_count,
                "keys": convert_and_respect_annotation_metadata(
                    object_=keys, annotation=typing.Sequence[ApplicationKey], direction="write"
                ),
                "attributes": attributes,
                "subscriptionScopes": convert_and_respect_annotation_metadata(
                    object_=subscription_scopes, annotation=typing.Sequence[ScopeInfo], direction="write"
                ),
                "owner": owner,
                "hashEnabled": hash_enabled,
                "createdTime": created_time,
                "updatedTime": updated_time,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def get_details_of_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        This operation can be used to retrieve details of an individual application specifying the application id in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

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
        HttpResponse[Application]
            OK.
            Application returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}",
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    def update_an_application(
        self,
        application_id_: str,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        if_match: typing.Optional[str] = None,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        This operation can be used to update an application. Upon succesfull you will retrieve the updated application as the response.

        Parameters
        ----------
        application_id_ : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            OK.
            Application updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "applicationId": application_id,
                "name": name,
                "throttlingPolicy": throttling_policy,
                "description": description,
                "tokenType": token_type,
                "status": status,
                "groups": groups,
                "subscriptionCount": subscription_count,
                "keys": convert_and_respect_annotation_metadata(
                    object_=keys, annotation=typing.Sequence[ApplicationKey], direction="write"
                ),
                "attributes": attributes,
                "subscriptionScopes": convert_and_respect_annotation_metadata(
                    object_=subscription_scopes, annotation=typing.Sequence[ScopeInfo], direction="write"
                ),
                "owner": owner,
                "hashEnabled": hash_enabled,
                "createdTime": created_time,
                "updatedTime": updated_time,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    def remove_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkflowResponse]:
        """
        This operation can be used to remove an application specifying its id.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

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
            f"applications/{encode_path_param(application_id)}",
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


class AsyncRawApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_search_applications(
        self,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        sort_by: typing.Optional[GetApplicationsRequestSortBy] = None,
        sort_order: typing.Optional[GetApplicationsRequestSortOrder] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationList]:
        """
        This operation can be used to retrieve list of applications that is belonged to the user associated with the provided access token.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        query : typing.Optional[str]
            **Search condition**.

            You can search for an application by specifying the name as "query" attribute.

            Eg.
            "app1" will match an application if the name is exactly "app1".

            Currently this does not support wildcards. Given name must exactly match the application name.

        sort_by : typing.Optional[GetApplicationsRequestSortBy]

        sort_order : typing.Optional[GetApplicationsRequestSortOrder]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationList]
            OK.
            Application list returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
                "query": query,
                "sortBy": sort_by,
                "sortOrder": sort_order,
                "limit": limit,
                "offset": offset,
            },
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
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

    async def create_a_new_application(
        self,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        This operation can be used to create a new application specifying the details of the application in the payload.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "applicationId": application_id,
                "name": name,
                "throttlingPolicy": throttling_policy,
                "description": description,
                "tokenType": token_type,
                "status": status,
                "groups": groups,
                "subscriptionCount": subscription_count,
                "keys": convert_and_respect_annotation_metadata(
                    object_=keys, annotation=typing.Sequence[ApplicationKey], direction="write"
                ),
                "attributes": attributes,
                "subscriptionScopes": convert_and_respect_annotation_metadata(
                    object_=subscription_scopes, annotation=typing.Sequence[ScopeInfo], direction="write"
                ),
                "owner": owner,
                "hashEnabled": hash_enabled,
                "createdTime": created_time,
                "updatedTime": updated_time,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def get_details_of_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        This operation can be used to retrieve details of an individual application specifying the application id in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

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
        AsyncHttpResponse[Application]
            OK.
            Application returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}",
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    async def update_an_application(
        self,
        application_id_: str,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        if_match: typing.Optional[str] = None,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        This operation can be used to update an application. Upon succesfull you will retrieve the updated application as the response.

        Parameters
        ----------
        application_id_ : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            OK.
            Application updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "applicationId": application_id,
                "name": name,
                "throttlingPolicy": throttling_policy,
                "description": description,
                "tokenType": token_type,
                "status": status,
                "groups": groups,
                "subscriptionCount": subscription_count,
                "keys": convert_and_respect_annotation_metadata(
                    object_=keys, annotation=typing.Sequence[ApplicationKey], direction="write"
                ),
                "attributes": attributes,
                "subscriptionScopes": convert_and_respect_annotation_metadata(
                    object_=subscription_scopes, annotation=typing.Sequence[ScopeInfo], direction="write"
                ),
                "owner": owner,
                "hashEnabled": hash_enabled,
                "createdTime": created_time,
                "updatedTime": updated_time,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    async def remove_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkflowResponse]:
        """
        This operation can be used to remove an application specifying its id.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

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
            f"applications/{encode_path_param(application_id)}",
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
