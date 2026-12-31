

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
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_failed_error import PreconditionFailedError
from ..types.api_key import ApiKey
from ..types.error import Error
from .types.api_key_generate_request_additional_properties import ApiKeyGenerateRequestAdditionalProperties
from .types.post_applications_application_id_api_keys_key_type_generate_request_key_type import (
    PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
)
from .types.post_applications_application_id_api_keys_key_type_revoke_request_key_type import (
    PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApiKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def generate_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        validity_period: typing.Optional[int] = OMIT,
        additional_properties: typing.Optional[ApiKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKey]:
        """
        Generate a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        validity_period : typing.Optional[int]
            Token validity period

        additional_properties : typing.Optional[ApiKeyGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKey]
            OK.
            apikey generated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/api-keys/{encode_path_param(key_type)}/generate",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "validityPeriod": validity_period,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApiKeyGenerateRequestAdditionalProperties,
                    direction="write",
                ),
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
                    ApiKey,
                    parse_obj_as(
                        type_=ApiKey,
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

    def revoke_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        apikey: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Revoke a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        apikey : typing.Optional[str]
            API Key to revoke

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/api-keys/{encode_path_param(key_type)}/revoke",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "apikey": apikey,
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
                return HttpResponse(response=_response, data=None)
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


class AsyncRawApiKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def generate_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        validity_period: typing.Optional[int] = OMIT,
        additional_properties: typing.Optional[ApiKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKey]:
        """
        Generate a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        validity_period : typing.Optional[int]
            Token validity period

        additional_properties : typing.Optional[ApiKeyGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKey]
            OK.
            apikey generated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/api-keys/{encode_path_param(key_type)}/generate",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "validityPeriod": validity_period,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApiKeyGenerateRequestAdditionalProperties,
                    direction="write",
                ),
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
                    ApiKey,
                    parse_obj_as(
                        type_=ApiKey,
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

    async def revoke_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        apikey: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Revoke a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        apikey : typing.Optional[str]
            API Key to revoke

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/api-keys/{encode_path_param(key_type)}/revoke",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "apikey": apikey,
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
                return AsyncHttpResponse(response=_response, data=None)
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
