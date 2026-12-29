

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
from ..types.error_dto import ErrorDto
from ..types.partial_type_class import PartialTypeClass
from ..types.proof_document import ProofDocument
from ..types.signed_jwt_response import SignedJwtResponse
from .types.sign_request_normalization import SignRequestNormalization
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementSignaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def signature_management_controller_sign(
        self,
        *,
        plain_document: typing.Dict[str, typing.Any],
        key_id: typing.Optional[str] = OMIT,
        normalization: typing.Optional[SignRequestNormalization] = OMIT,
        proof_purpose: typing.Optional[str] = OMIT,
        options: typing.Optional[PartialTypeClass] = OMIT,
        embedded_verification_method: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProofDocument]:
        """
        Sign a JSON document with default or defined key

        Parameters
        ----------
        plain_document : typing.Dict[str, typing.Any]

        key_id : typing.Optional[str]

        normalization : typing.Optional[SignRequestNormalization]

        proof_purpose : typing.Optional[str]

        options : typing.Optional[PartialTypeClass]

        embedded_verification_method : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProofDocument]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/signature/sign",
            method="POST",
            json={
                "plainDocument": plain_document,
                "keyId": key_id,
                "normalization": normalization,
                "proofPurpose": proof_purpose,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=PartialTypeClass, direction="write"
                ),
                "embeddedVerificationMethod": embedded_verification_method,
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
                    ProofDocument,
                    parse_obj_as(
                        type_=ProofDocument,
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

    def signature_management_controller_sign_jwt(
        self,
        *,
        body: typing.Dict[str, typing.Any],
        audience: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        typ: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SignedJwtResponse]:
        """
        Sign a JSON document as JWT with default or defined key

        Parameters
        ----------
        body : typing.Dict[str, typing.Any]

        audience : typing.Optional[str]

        key_id : typing.Optional[str]

        expiration_time : typing.Optional[str]

        subject : typing.Optional[str]

        typ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignedJwtResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/signature/sign/jwt",
            method="POST",
            json={
                "body": body,
                "audience": audience,
                "keyId": key_id,
                "expirationTime": expiration_time,
                "subject": subject,
                "typ": typ,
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
                    SignedJwtResponse,
                    parse_obj_as(
                        type_=SignedJwtResponse,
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

    def signature_management_controller_validate(
        self,
        *,
        proof_document: typing.Optional[ProofDocument] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProofDocument]:
        """
        Validates a document that includes a `proof` property

        Parameters
        ----------
        proof_document : typing.Optional[ProofDocument]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProofDocument]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/signature/validate",
            method="POST",
            json={
                "proofDocument": convert_and_respect_annotation_metadata(
                    object_=proof_document, annotation=ProofDocument, direction="write"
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
                    ProofDocument,
                    parse_obj_as(
                        type_=ProofDocument,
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

    def signature_management_controller_validate_jwt(
        self, *, jwt: str, jti: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Validates a signed JWT and returns the payload upon success

        Parameters
        ----------
        jwt : str
            The JWT to be validated

        jti : typing.Optional[bool]
            Whether to check the 'jti' claim in the JWT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/signature/validate/jwt",
            method="POST",
            json={
                "jwt": jwt,
                "jti": jti,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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


class AsyncRawManagementSignaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def signature_management_controller_sign(
        self,
        *,
        plain_document: typing.Dict[str, typing.Any],
        key_id: typing.Optional[str] = OMIT,
        normalization: typing.Optional[SignRequestNormalization] = OMIT,
        proof_purpose: typing.Optional[str] = OMIT,
        options: typing.Optional[PartialTypeClass] = OMIT,
        embedded_verification_method: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProofDocument]:
        """
        Sign a JSON document with default or defined key

        Parameters
        ----------
        plain_document : typing.Dict[str, typing.Any]

        key_id : typing.Optional[str]

        normalization : typing.Optional[SignRequestNormalization]

        proof_purpose : typing.Optional[str]

        options : typing.Optional[PartialTypeClass]

        embedded_verification_method : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProofDocument]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/signature/sign",
            method="POST",
            json={
                "plainDocument": plain_document,
                "keyId": key_id,
                "normalization": normalization,
                "proofPurpose": proof_purpose,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=PartialTypeClass, direction="write"
                ),
                "embeddedVerificationMethod": embedded_verification_method,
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
                    ProofDocument,
                    parse_obj_as(
                        type_=ProofDocument,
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

    async def signature_management_controller_sign_jwt(
        self,
        *,
        body: typing.Dict[str, typing.Any],
        audience: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        typ: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SignedJwtResponse]:
        """
        Sign a JSON document as JWT with default or defined key

        Parameters
        ----------
        body : typing.Dict[str, typing.Any]

        audience : typing.Optional[str]

        key_id : typing.Optional[str]

        expiration_time : typing.Optional[str]

        subject : typing.Optional[str]

        typ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignedJwtResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/signature/sign/jwt",
            method="POST",
            json={
                "body": body,
                "audience": audience,
                "keyId": key_id,
                "expirationTime": expiration_time,
                "subject": subject,
                "typ": typ,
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
                    SignedJwtResponse,
                    parse_obj_as(
                        type_=SignedJwtResponse,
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

    async def signature_management_controller_validate(
        self,
        *,
        proof_document: typing.Optional[ProofDocument] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProofDocument]:
        """
        Validates a document that includes a `proof` property

        Parameters
        ----------
        proof_document : typing.Optional[ProofDocument]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProofDocument]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/signature/validate",
            method="POST",
            json={
                "proofDocument": convert_and_respect_annotation_metadata(
                    object_=proof_document, annotation=ProofDocument, direction="write"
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
                    ProofDocument,
                    parse_obj_as(
                        type_=ProofDocument,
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

    async def signature_management_controller_validate_jwt(
        self, *, jwt: str, jti: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Validates a signed JWT and returns the payload upon success

        Parameters
        ----------
        jwt : str
            The JWT to be validated

        jti : typing.Optional[bool]
            Whether to check the 'jti' claim in the JWT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/signature/validate/jwt",
            method="POST",
            json={
                "jwt": jwt,
                "jti": jti,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
