

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.access_token import AccessToken
from ..types.credential_issuer_metadata import CredentialIssuerMetadata
from ..types.credentials_dto import CredentialsDto
from ..types.error_dto import ErrorDto
from ..types.nonce_response import NonceResponse
from .types.credential_request_credential_response_encryption import CredentialRequestCredentialResponseEncryption
from .types.credential_request_proofs_item import CredentialRequestProofsItem
from .types.oid4vci_holder_controller_request_credential_request_authorized import (
    Oid4VciHolderControllerRequestCredentialRequestAuthorized,
)
from .types.oid4vci_issuer_controller_credential_endpoint_response import (
    Oid4VciIssuerControllerCredentialEndpointResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOpenId4VerifiableCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def oid4vci_holder_controller_request_credential(
        self,
        *,
        issuer_url: typing.Optional[str] = OMIT,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Requests a new credential via the OID4VCI Pre-authorized-code flow.

        Parameters
        ----------
        issuer_url : typing.Optional[str]

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/oid4vci/holder/request",
            method="POST",
            json={
                "issuerUrl": issuer_url,
                "preAuthorizedCode": pre_authorized_code,
                "authorized": convert_and_respect_annotation_metadata(
                    object_=authorized,
                    annotation=Oid4VciHolderControllerRequestCredentialRequestAuthorized,
                    direction="write",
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
                    CredentialsDto,
                    parse_obj_as(
                        type_=CredentialsDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def oid4vci_issuer_controller_issuer_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CredentialIssuerMetadata]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialIssuerMetadata]

        """
        _response = self._client_wrapper.httpx_client.request(
            ".well-known/openid-credential-issuer",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialIssuerMetadata,
                    parse_obj_as(
                        type_=CredentialIssuerMetadata,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def oid4vci_issuer_controller_token_endpoint(
        self,
        *,
        pre_authorized_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AccessToken]:
        """
        Requests an access token based on a pre authorizated code the holder has received off-line

        Parameters
        ----------
        pre_authorized_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AccessToken]

        """
        _response = self._client_wrapper.httpx_client.request(
            "oid4vci/token",
            method="POST",
            json={
                "pre-authorized_code": pre_authorized_code,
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
                    AccessToken,
                    parse_obj_as(
                        type_=AccessToken,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def oid4vci_issuer_controller_nonce_endpoint(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NonceResponse]:
        """
        Requests a nonce for the OID4VCI flow. This is used to prevent replay attacks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NonceResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/oid4vci/nonce",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NonceResponse,
                    parse_obj_as(
                        type_=NonceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def oid4vci_issuer_controller_credential_endpoint(
        self,
        *,
        credential_identifier: typing.Optional[str] = OMIT,
        credential_configuration_id: typing.Optional[str] = OMIT,
        proofs: typing.Optional[typing.Sequence[CredentialRequestProofsItem]] = OMIT,
        credential_response_encryption: typing.Optional[CredentialRequestCredentialResponseEncryption] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Oid4VciIssuerControllerCredentialEndpointResponse]:
        """
        Requests a new credential based on a Credential Request via the OID4VCI flow

        Parameters
        ----------
        credential_identifier : typing.Optional[str]

        credential_configuration_id : typing.Optional[str]

        proofs : typing.Optional[typing.Sequence[CredentialRequestProofsItem]]

        credential_response_encryption : typing.Optional[CredentialRequestCredentialResponseEncryption]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Oid4VciIssuerControllerCredentialEndpointResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "oid4vci/credential",
            method="POST",
            json={
                "credential_identifier": credential_identifier,
                "credential_configuration_id": credential_configuration_id,
                "proofs": convert_and_respect_annotation_metadata(
                    object_=proofs, annotation=typing.Sequence[CredentialRequestProofsItem], direction="write"
                ),
                "credential_response_encryption": convert_and_respect_annotation_metadata(
                    object_=credential_response_encryption,
                    annotation=CredentialRequestCredentialResponseEncryption,
                    direction="write",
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
                    Oid4VciIssuerControllerCredentialEndpointResponse,
                    parse_obj_as(
                        type_=Oid4VciIssuerControllerCredentialEndpointResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawOpenId4VerifiableCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def oid4vci_holder_controller_request_credential(
        self,
        *,
        issuer_url: typing.Optional[str] = OMIT,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Requests a new credential via the OID4VCI Pre-authorized-code flow.

        Parameters
        ----------
        issuer_url : typing.Optional[str]

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/oid4vci/holder/request",
            method="POST",
            json={
                "issuerUrl": issuer_url,
                "preAuthorizedCode": pre_authorized_code,
                "authorized": convert_and_respect_annotation_metadata(
                    object_=authorized,
                    annotation=Oid4VciHolderControllerRequestCredentialRequestAuthorized,
                    direction="write",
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
                    CredentialsDto,
                    parse_obj_as(
                        type_=CredentialsDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def oid4vci_issuer_controller_issuer_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CredentialIssuerMetadata]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialIssuerMetadata]

        """
        _response = await self._client_wrapper.httpx_client.request(
            ".well-known/openid-credential-issuer",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialIssuerMetadata,
                    parse_obj_as(
                        type_=CredentialIssuerMetadata,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def oid4vci_issuer_controller_token_endpoint(
        self,
        *,
        pre_authorized_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AccessToken]:
        """
        Requests an access token based on a pre authorizated code the holder has received off-line

        Parameters
        ----------
        pre_authorized_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AccessToken]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "oid4vci/token",
            method="POST",
            json={
                "pre-authorized_code": pre_authorized_code,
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
                    AccessToken,
                    parse_obj_as(
                        type_=AccessToken,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def oid4vci_issuer_controller_nonce_endpoint(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NonceResponse]:
        """
        Requests a nonce for the OID4VCI flow. This is used to prevent replay attacks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NonceResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/oid4vci/nonce",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NonceResponse,
                    parse_obj_as(
                        type_=NonceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def oid4vci_issuer_controller_credential_endpoint(
        self,
        *,
        credential_identifier: typing.Optional[str] = OMIT,
        credential_configuration_id: typing.Optional[str] = OMIT,
        proofs: typing.Optional[typing.Sequence[CredentialRequestProofsItem]] = OMIT,
        credential_response_encryption: typing.Optional[CredentialRequestCredentialResponseEncryption] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Oid4VciIssuerControllerCredentialEndpointResponse]:
        """
        Requests a new credential based on a Credential Request via the OID4VCI flow

        Parameters
        ----------
        credential_identifier : typing.Optional[str]

        credential_configuration_id : typing.Optional[str]

        proofs : typing.Optional[typing.Sequence[CredentialRequestProofsItem]]

        credential_response_encryption : typing.Optional[CredentialRequestCredentialResponseEncryption]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Oid4VciIssuerControllerCredentialEndpointResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "oid4vci/credential",
            method="POST",
            json={
                "credential_identifier": credential_identifier,
                "credential_configuration_id": credential_configuration_id,
                "proofs": convert_and_respect_annotation_metadata(
                    object_=proofs, annotation=typing.Sequence[CredentialRequestProofsItem], direction="write"
                ),
                "credential_response_encryption": convert_and_respect_annotation_metadata(
                    object_=credential_response_encryption,
                    annotation=CredentialRequestCredentialResponseEncryption,
                    direction="write",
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
                    Oid4VciIssuerControllerCredentialEndpointResponse,
                    parse_obj_as(
                        type_=Oid4VciIssuerControllerCredentialEndpointResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
