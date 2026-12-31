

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
from ..types.application_key import ApplicationKey
from ..types.application_key_additional_properties import ApplicationKeyAdditionalProperties
from ..types.application_key_key_type import ApplicationKeyKeyType
from ..types.application_key_list import ApplicationKeyList
from ..types.application_key_mode import ApplicationKeyMode
from ..types.application_key_re_generate_response import ApplicationKeyReGenerateResponse
from ..types.application_token import ApplicationToken
from ..types.error import Error
from .types.application_key_generate_request_additional_properties import (
    ApplicationKeyGenerateRequestAdditionalProperties,
)
from .types.application_key_generate_request_key_type import ApplicationKeyGenerateRequestKeyType
from .types.application_key_mapping_request_key_type import ApplicationKeyMappingRequestKeyType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def generate_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        key_type: ApplicationKeyGenerateRequestKeyType,
        grant_types_to_be_supported: typing.Sequence[str],
        wso2tenant: typing.Optional[str] = None,
        key_manager: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        validity_time: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKey]:
        """
        Generate keys (Consumer key/secret) for application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_type : ApplicationKeyGenerateRequestKeyType

        grant_types_to_be_supported : typing.Sequence[str]
            Grant types that should be supported by the application

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        key_manager : typing.Optional[str]
            key Manager to Generate Keys

        callback_url : typing.Optional[str]
            Callback URL

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes for the access token

        validity_time : typing.Optional[str]

        additional_properties : typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties]
            Additional properties needed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKey]
            OK.
            Keys are generated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/generate-keys",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "keyType": key_type,
                "keyManager": key_manager,
                "grantTypesToBeSupported": grant_types_to_be_supported,
                "callbackUrl": callback_url,
                "scopes": scopes,
                "validityTime": validity_time,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApplicationKeyGenerateRequestAdditionalProperties,
                    direction="write",
                ),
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    def map_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        consumer_key: str,
        key_type: ApplicationKeyMappingRequestKeyType,
        wso2tenant: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKey]:
        """
        Map keys (Consumer key/secret) to an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        consumer_key : str
            Consumer key of the application

        key_type : ApplicationKeyMappingRequestKeyType

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        key_manager : typing.Optional[str]
            Key Manager Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKey]
            OK.
            Keys are mapped.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/map-keys",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "consumerKey": consumer_key,
                "consumerSecret": consumer_secret,
                "keyManager": key_manager,
                "keyType": key_type,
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    def retrieve_all_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKeyList]:
        """
        Retrieve keys (Consumer key/secret) of application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKeyList]
            OK.
            Keys are returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKeyList,
                    parse_obj_as(
                        type_=ApplicationKeyList,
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

    def get_key_details_of_a_given_type(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKey]:
        """
        This operation can be used to retrieve key details of an individual application specifying the key type in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKey]
            OK.
            Keys of given type are returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    def update_grant_types_and_callback_url_of_an_application(
        self,
        application_id: str,
        key_mapping_id_: str,
        *,
        organization_id: str,
        key_mapping_id: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        consumer_key: typing.Optional[str] = OMIT,
        consumer_secret: typing.Optional[str] = OMIT,
        supported_grant_types: typing.Optional[typing.Sequence[str]] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        key_state: typing.Optional[str] = OMIT,
        key_type: typing.Optional[ApplicationKeyKeyType] = OMIT,
        mode: typing.Optional[ApplicationKeyMode] = OMIT,
        group_id: typing.Optional[str] = OMIT,
        token: typing.Optional[ApplicationToken] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKey]:
        """
        This operation can be used to update grant types and callback url of an application. (Consumer Key and Consumer Secret are ignored) Upon succesfull you will retrieve the updated key details as the response.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id_ : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_mapping_id : typing.Optional[str]
            Key Manager Mapping UUID

        key_manager : typing.Optional[str]
            Key Manager Name

        consumer_key : typing.Optional[str]
            Consumer key of the application

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        supported_grant_types : typing.Optional[typing.Sequence[str]]
            The grant types that are supported by the application

        callback_url : typing.Optional[str]
            Callback URL

        key_state : typing.Optional[str]
            Describes the state of the key generation.

        key_type : typing.Optional[ApplicationKeyKeyType]
            Describes to which endpoint the key belongs

        mode : typing.Optional[ApplicationKeyMode]
            Describe the which mode Application Mapped.

        group_id : typing.Optional[str]
            Application group id (if any).

        token : typing.Optional[ApplicationToken]

        additional_properties : typing.Optional[ApplicationKeyAdditionalProperties]
            additionalProperties (if any).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKey]
            Ok.
            Grant types or/and callback url is/are updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "keyMappingId": key_mapping_id,
                "keyManager": key_manager,
                "consumerKey": consumer_key,
                "consumerSecret": consumer_secret,
                "supportedGrantTypes": supported_grant_types,
                "callbackUrl": callback_url,
                "keyState": key_state,
                "keyType": key_type,
                "mode": mode,
                "groupId": group_id,
                "token": convert_and_respect_annotation_metadata(
                    object_=token, annotation=ApplicationToken, direction="write"
                ),
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties, annotation=ApplicationKeyAdditionalProperties, direction="write"
                ),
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    def re_generate_consumer_secret(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationKeyReGenerateResponse]:
        """
        This operation can be used to re generate consumer secret for an application for the give key type

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationKeyReGenerateResponse]
            OK.
            Keys are re generated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/regenerate-secret",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKeyReGenerateResponse,
                    parse_obj_as(
                        type_=ApplicationKeyReGenerateResponse,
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

    def clean_up_application_keys(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Clean up keys after failed key generation of an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/clean-up",
            method="POST",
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


class AsyncRawApplicationKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def generate_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        key_type: ApplicationKeyGenerateRequestKeyType,
        grant_types_to_be_supported: typing.Sequence[str],
        wso2tenant: typing.Optional[str] = None,
        key_manager: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        validity_time: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKey]:
        """
        Generate keys (Consumer key/secret) for application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_type : ApplicationKeyGenerateRequestKeyType

        grant_types_to_be_supported : typing.Sequence[str]
            Grant types that should be supported by the application

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        key_manager : typing.Optional[str]
            key Manager to Generate Keys

        callback_url : typing.Optional[str]
            Callback URL

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes for the access token

        validity_time : typing.Optional[str]

        additional_properties : typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties]
            Additional properties needed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKey]
            OK.
            Keys are generated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/generate-keys",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "keyType": key_type,
                "keyManager": key_manager,
                "grantTypesToBeSupported": grant_types_to_be_supported,
                "callbackUrl": callback_url,
                "scopes": scopes,
                "validityTime": validity_time,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApplicationKeyGenerateRequestAdditionalProperties,
                    direction="write",
                ),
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    async def map_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        consumer_key: str,
        key_type: ApplicationKeyMappingRequestKeyType,
        wso2tenant: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKey]:
        """
        Map keys (Consumer key/secret) to an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        consumer_key : str
            Consumer key of the application

        key_type : ApplicationKeyMappingRequestKeyType

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        key_manager : typing.Optional[str]
            Key Manager Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKey]
            OK.
            Keys are mapped.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/map-keys",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "consumerKey": consumer_key,
                "consumerSecret": consumer_secret,
                "keyManager": key_manager,
                "keyType": key_type,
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    async def retrieve_all_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKeyList]:
        """
        Retrieve keys (Consumer key/secret) of application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKeyList]
            OK.
            Keys are returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys",
            method="GET",
            params={
                "organizationId": organization_id,
            },
            headers={
                "X-WSO2-Tenant": str(wso2tenant) if wso2tenant is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKeyList,
                    parse_obj_as(
                        type_=ApplicationKeyList,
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

    async def get_key_details_of_a_given_type(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKey]:
        """
        This operation can be used to retrieve key details of an individual application specifying the key type in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKey]
            OK.
            Keys of given type are returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}",
            method="GET",
            params={
                "organizationId": organization_id,
                "groupId": group_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    async def update_grant_types_and_callback_url_of_an_application(
        self,
        application_id: str,
        key_mapping_id_: str,
        *,
        organization_id: str,
        key_mapping_id: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        consumer_key: typing.Optional[str] = OMIT,
        consumer_secret: typing.Optional[str] = OMIT,
        supported_grant_types: typing.Optional[typing.Sequence[str]] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        key_state: typing.Optional[str] = OMIT,
        key_type: typing.Optional[ApplicationKeyKeyType] = OMIT,
        mode: typing.Optional[ApplicationKeyMode] = OMIT,
        group_id: typing.Optional[str] = OMIT,
        token: typing.Optional[ApplicationToken] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKey]:
        """
        This operation can be used to update grant types and callback url of an application. (Consumer Key and Consumer Secret are ignored) Upon succesfull you will retrieve the updated key details as the response.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id_ : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_mapping_id : typing.Optional[str]
            Key Manager Mapping UUID

        key_manager : typing.Optional[str]
            Key Manager Name

        consumer_key : typing.Optional[str]
            Consumer key of the application

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        supported_grant_types : typing.Optional[typing.Sequence[str]]
            The grant types that are supported by the application

        callback_url : typing.Optional[str]
            Callback URL

        key_state : typing.Optional[str]
            Describes the state of the key generation.

        key_type : typing.Optional[ApplicationKeyKeyType]
            Describes to which endpoint the key belongs

        mode : typing.Optional[ApplicationKeyMode]
            Describe the which mode Application Mapped.

        group_id : typing.Optional[str]
            Application group id (if any).

        token : typing.Optional[ApplicationToken]

        additional_properties : typing.Optional[ApplicationKeyAdditionalProperties]
            additionalProperties (if any).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKey]
            Ok.
            Grant types or/and callback url is/are updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id_)}",
            method="PUT",
            params={
                "organizationId": organization_id,
            },
            json={
                "keyMappingId": key_mapping_id,
                "keyManager": key_manager,
                "consumerKey": consumer_key,
                "consumerSecret": consumer_secret,
                "supportedGrantTypes": supported_grant_types,
                "callbackUrl": callback_url,
                "keyState": key_state,
                "keyType": key_type,
                "mode": mode,
                "groupId": group_id,
                "token": convert_and_respect_annotation_metadata(
                    object_=token, annotation=ApplicationToken, direction="write"
                ),
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties, annotation=ApplicationKeyAdditionalProperties, direction="write"
                ),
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
                    ApplicationKey,
                    parse_obj_as(
                        type_=ApplicationKey,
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

    async def re_generate_consumer_secret(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationKeyReGenerateResponse]:
        """
        This operation can be used to re generate consumer secret for an application for the give key type

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationKeyReGenerateResponse]
            OK.
            Keys are re generated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/regenerate-secret",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationKeyReGenerateResponse,
                    parse_obj_as(
                        type_=ApplicationKeyReGenerateResponse,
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

    async def clean_up_application_keys(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Clean up keys after failed key generation of an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/clean-up",
            method="POST",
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
