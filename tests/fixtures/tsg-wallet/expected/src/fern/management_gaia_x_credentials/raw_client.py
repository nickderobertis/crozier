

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
from ..types.credential_subject import CredentialSubject
from ..types.credentials_dto import CredentialsDto
from ..types.error_dto import ErrorDto
from ..types.verifiable_credential import VerifiableCredential
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementGaiaXCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def gaia_x_management_controller_request_legal_registration_number_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credential_subject: CredentialSubject,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Self-issue a Legal Registration Number credential following the Gaia-X Trust Framework

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credential_subject : CredentialSubject
            The credential subject details

        additional_info : typing.Optional[str]
            Additional optional information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials/gaiax/legalRegistrationNumber",
            method="POST",
            json={
                "vcId": vc_id,
                "clearingHouse": clearing_house,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "additionalInfo": additional_info,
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

    def gaia_x_management_controller_request_compliance_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credentials: typing.Sequence[VerifiableCredential],
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Request a compliance credential from a Gaia-X Digital Clearing House based on existing credentials within this wallet

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credentials : typing.Sequence[VerifiableCredential]
            An array of verifiable credentials

        note : typing.Optional[str]
            Additional optional note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials/gaiax/compliance",
            method="POST",
            json={
                "vcId": vc_id,
                "clearingHouse": clearing_house,
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[VerifiableCredential], direction="write"
                ),
                "note": note,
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


class AsyncRawManagementGaiaXCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def gaia_x_management_controller_request_legal_registration_number_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credential_subject: CredentialSubject,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Self-issue a Legal Registration Number credential following the Gaia-X Trust Framework

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credential_subject : CredentialSubject
            The credential subject details

        additional_info : typing.Optional[str]
            Additional optional information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials/gaiax/legalRegistrationNumber",
            method="POST",
            json={
                "vcId": vc_id,
                "clearingHouse": clearing_house,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "additionalInfo": additional_info,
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

    async def gaia_x_management_controller_request_compliance_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credentials: typing.Sequence[VerifiableCredential],
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Request a compliance credential from a Gaia-X Digital Clearing House based on existing credentials within this wallet

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credentials : typing.Sequence[VerifiableCredential]
            An array of verifiable credentials

        note : typing.Optional[str]
            Additional optional note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials/gaiax/compliance",
            method="POST",
            json={
                "vcId": vc_id,
                "clearingHouse": clearing_house,
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[VerifiableCredential], direction="write"
                ),
                "note": note,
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
