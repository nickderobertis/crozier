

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.credential_config_dto import CredentialConfigDto
from ..types.credential_config_dto_proof_type import CredentialConfigDtoProofType
from ..types.credential_subject import CredentialSubject
from ..types.credentials_dto import CredentialsDto
from ..types.data_integrity_proof import DataIntegrityProof
from ..types.error_dto import ErrorDto
from ..types.verifiable_credential_context_item import VerifiableCredentialContextItem
from ..types.verifiable_credential_credential_status import VerifiableCredentialCredentialStatus
from ..types.verifiable_credential_credential_subject import VerifiableCredentialCredentialSubject
from .types.credentials_management_controller_get_credentials_request_order import (
    CredentialsManagementControllerGetCredentialsRequestOrder,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def credentials_management_controller_get_credentials(
        self,
        *,
        order: typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CredentialsDto]]:
        """
        List all credentials, that the current user is allowed to view, in this wallet

        Parameters
        ----------
        order : typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CredentialsDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def credentials_management_controller_add_credential(
        self,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Issue a new credential within this wallet

        Parameters
        ----------
        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials",
            method="POST",
            json={
                "context": context,
                "type": type,
                "id": id,
                "proofType": proof_type,
                "keyId": key_id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "revocable": revocable,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def credentials_management_controller_get_dataspace_credentials(
        self, *, issuer_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CredentialsDto]]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        issuer_ids : typing.Optional[str]
            Comma-separated list of issuer IDs to retrieve dataspace credentials from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CredentialsDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials/dataspace",
            method="GET",
            params={
                "issuerIds": issuer_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def credentials_management_controller_get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CredentialConfigDto]:
        """
        Retrieves credential configuration that can be used by this wallet. Contains both trust anchors and issue configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialConfigDto,
                    parse_obj_as(
                        type_=CredentialConfigDto,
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

    def credentials_management_controller_import_credential(
        self,
        *,
        context: typing.Sequence[VerifiableCredentialContextItem],
        type: typing.Sequence[str],
        credential_subject: VerifiableCredentialCredentialSubject,
        issuer: str,
        proof: typing.Sequence[DataIntegrityProof],
        id: typing.Optional[str] = OMIT,
        issuance_date: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[str] = OMIT,
        evidence: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_status: typing.Optional[VerifiableCredentialCredentialStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Import a credential issued by an external credential issuer

        Parameters
        ----------
        context : typing.Sequence[VerifiableCredentialContextItem]

        type : typing.Sequence[str]

        credential_subject : VerifiableCredentialCredentialSubject

        issuer : str

        proof : typing.Sequence[DataIntegrityProof]

        id : typing.Optional[str]

        issuance_date : typing.Optional[str]

        expiration_date : typing.Optional[str]

        valid_from : typing.Optional[str]

        valid_until : typing.Optional[str]

        evidence : typing.Optional[typing.Dict[str, typing.Any]]

        credential_status : typing.Optional[VerifiableCredentialCredentialStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/credentials/import",
            method="POST",
            json={
                "@context": context,
                "type": type,
                "id": id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=VerifiableCredentialCredentialSubject, direction="write"
                ),
                "issuer": issuer,
                "issuanceDate": issuance_date,
                "expirationDate": expiration_date,
                "validFrom": valid_from,
                "validUntil": valid_until,
                "evidence": evidence,
                "credentialStatus": convert_and_respect_annotation_metadata(
                    object_=credential_status, annotation=VerifiableCredentialCredentialStatus, direction="write"
                ),
                "proof": convert_and_respect_annotation_metadata(
                    object_=proof, annotation=typing.Sequence[DataIntegrityProof], direction="write"
                ),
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def credentials_management_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CredentialsDto]:
        """
        Retrieve a specific credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="GET",
            request_options=request_options,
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

    def credentials_management_controller_update_credential(
        self,
        credential_id: str,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialsDto]:
        """
        Update a credential within this wallet. __*Note*__: this will either self-issue or import a credential.

        Parameters
        ----------
        credential_id : str

        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialsDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="PUT",
            json={
                "context": context,
                "type": type,
                "id": id,
                "proofType": proof_type,
                "keyId": key_id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "revocable": revocable,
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

    def credentials_management_controller_delete_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes an existing credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def credentials_management_controller_revoke_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Revoke credential via BitstringStatusList

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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


class AsyncRawManagementCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def credentials_management_controller_get_credentials(
        self,
        *,
        order: typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CredentialsDto]]:
        """
        List all credentials, that the current user is allowed to view, in this wallet

        Parameters
        ----------
        order : typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CredentialsDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def credentials_management_controller_add_credential(
        self,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Issue a new credential within this wallet

        Parameters
        ----------
        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials",
            method="POST",
            json={
                "context": context,
                "type": type,
                "id": id,
                "proofType": proof_type,
                "keyId": key_id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "revocable": revocable,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def credentials_management_controller_get_dataspace_credentials(
        self, *, issuer_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CredentialsDto]]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        issuer_ids : typing.Optional[str]
            Comma-separated list of issuer IDs to retrieve dataspace credentials from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CredentialsDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials/dataspace",
            method="GET",
            params={
                "issuerIds": issuer_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def credentials_management_controller_get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CredentialConfigDto]:
        """
        Retrieves credential configuration that can be used by this wallet. Contains both trust anchors and issue configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialConfigDto,
                    parse_obj_as(
                        type_=CredentialConfigDto,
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

    async def credentials_management_controller_import_credential(
        self,
        *,
        context: typing.Sequence[VerifiableCredentialContextItem],
        type: typing.Sequence[str],
        credential_subject: VerifiableCredentialCredentialSubject,
        issuer: str,
        proof: typing.Sequence[DataIntegrityProof],
        id: typing.Optional[str] = OMIT,
        issuance_date: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[str] = OMIT,
        evidence: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_status: typing.Optional[VerifiableCredentialCredentialStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Import a credential issued by an external credential issuer

        Parameters
        ----------
        context : typing.Sequence[VerifiableCredentialContextItem]

        type : typing.Sequence[str]

        credential_subject : VerifiableCredentialCredentialSubject

        issuer : str

        proof : typing.Sequence[DataIntegrityProof]

        id : typing.Optional[str]

        issuance_date : typing.Optional[str]

        expiration_date : typing.Optional[str]

        valid_from : typing.Optional[str]

        valid_until : typing.Optional[str]

        evidence : typing.Optional[typing.Dict[str, typing.Any]]

        credential_status : typing.Optional[VerifiableCredentialCredentialStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/credentials/import",
            method="POST",
            json={
                "@context": context,
                "type": type,
                "id": id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=VerifiableCredentialCredentialSubject, direction="write"
                ),
                "issuer": issuer,
                "issuanceDate": issuance_date,
                "expirationDate": expiration_date,
                "validFrom": valid_from,
                "validUntil": valid_until,
                "evidence": evidence,
                "credentialStatus": convert_and_respect_annotation_metadata(
                    object_=credential_status, annotation=VerifiableCredentialCredentialStatus, direction="write"
                ),
                "proof": convert_and_respect_annotation_metadata(
                    object_=proof, annotation=typing.Sequence[DataIntegrityProof], direction="write"
                ),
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def credentials_management_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Retrieve a specific credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="GET",
            request_options=request_options,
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

    async def credentials_management_controller_update_credential(
        self,
        credential_id: str,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialsDto]:
        """
        Update a credential within this wallet. __*Note*__: this will either self-issue or import a credential.

        Parameters
        ----------
        credential_id : str

        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialsDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="PUT",
            json={
                "context": context,
                "type": type,
                "id": id,
                "proofType": proof_type,
                "keyId": key_id,
                "credentialSubject": convert_and_respect_annotation_metadata(
                    object_=credential_subject, annotation=CredentialSubject, direction="write"
                ),
                "revocable": revocable,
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

    async def credentials_management_controller_delete_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes an existing credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def credentials_management_controller_revoke_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Revoke credential via BitstringStatusList

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/credentials/{encode_path_param(credential_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
