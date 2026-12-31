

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
from ..types.application_token import ApplicationToken
from ..types.application_token_generate_request_additional_properties import (
    ApplicationTokenGenerateRequestAdditionalProperties,
)
from ..types.application_token_generate_request_grant_type import ApplicationTokenGenerateRequestGrantType
from ..types.error import Error
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def generate_application_token(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        validity_period: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        revoke_token: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[ApplicationTokenGenerateRequestGrantType] = OMIT,
        additional_properties: typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationToken]:
        """
        Generate an access token for application by client_credentials grant type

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

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        validity_period : typing.Optional[int]
            Token validity period

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes (space seperated) for the access token

        revoke_token : typing.Optional[str]
            Token to be revoked, if any

        grant_type : typing.Optional[ApplicationTokenGenerateRequestGrantType]

        additional_properties : typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationToken]
            OK.
            Token is generated.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/generate-token",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "consumerSecret": consumer_secret,
                "validityPeriod": validity_period,
                "scopes": scopes,
                "revokeToken": revoke_token,
                "grantType": grant_type,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApplicationTokenGenerateRequestAdditionalProperties,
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
                    ApplicationToken,
                    parse_obj_as(
                        type_=ApplicationToken,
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


class AsyncRawApplicationTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def generate_application_token(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        validity_period: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        revoke_token: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[ApplicationTokenGenerateRequestGrantType] = OMIT,
        additional_properties: typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationToken]:
        """
        Generate an access token for application by client_credentials grant type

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

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        validity_period : typing.Optional[int]
            Token validity period

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes (space seperated) for the access token

        revoke_token : typing.Optional[str]
            Token to be revoked, if any

        grant_type : typing.Optional[ApplicationTokenGenerateRequestGrantType]

        additional_properties : typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationToken]
            OK.
            Token is generated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(application_id)}/oauth-keys/{encode_path_param(key_mapping_id)}/generate-token",
            method="POST",
            params={
                "organizationId": organization_id,
            },
            json={
                "consumerSecret": consumer_secret,
                "validityPeriod": validity_period,
                "scopes": scopes,
                "revokeToken": revoke_token,
                "grantType": grant_type,
                "additionalProperties": convert_and_respect_annotation_metadata(
                    object_=additional_properties,
                    annotation=ApplicationTokenGenerateRequestAdditionalProperties,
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
                    ApplicationToken,
                    parse_obj_as(
                        type_=ApplicationToken,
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
