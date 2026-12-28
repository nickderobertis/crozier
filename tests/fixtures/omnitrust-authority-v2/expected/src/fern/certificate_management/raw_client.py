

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.authentication_service_exception_dto import AuthenticationServiceExceptionDto
from ..types.base_attribute_dto import BaseAttributeDto
from ..types.certificate_data_response_dto import CertificateDataResponseDto
from ..types.certificate_identification_response_dto import CertificateIdentificationResponseDto
from ..types.certificate_operation_status_response_dto import CertificateOperationStatusResponseDto
from ..types.certificate_request_format import CertificateRequestFormat
from ..types.certificate_revocation_reason import CertificateRevocationReason
from ..types.error_message_dto import ErrorMessageDto
from ..types.metadata_attribute import MetadataAttribute
from ..types.request_attribute import RequestAttribute
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCertificateManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def revoke_certificate(
        self,
        uuid_: str,
        *,
        reason: CertificateRevocationReason,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Revoke a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        reason : CertificateRevocationReason
            Revocation reason

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to revoke Certificate

        certificate : str
            Base64 Certificate content. (Certificate to be revoked)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke",
            method="POST",
            json={
                "reason": reason,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "certificate": certificate,
            },
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_revoke_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CertificateOperationStatusResponseDto]:
        """
        Return the current status of an asynchronous certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. For revocation, the `certificateData` field of the response
        is unused (revocation completion carries no payload).

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CertificateOperationStatusResponseDto]
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/status",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateOperationStatusResponseDto,
                    parse_obj_as(
                        type_=CertificateOperationStatusResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def cancel_revoke_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Abort an in-flight certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/cancel",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def validate_revoke_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/attributes/validate",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[RequestAttribute], direction="write"
            ),
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def renew_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        meta: typing.Sequence[MetadataAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CertificateDataResponseDto]:
        """
        Renew a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        certificate : str
            Base64 Certificate content. (Certificate to be renewed)

        meta : typing.Sequence[MetadataAttribute]
            Metadata for the Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CertificateDataResponseDto]
            Certificate renewed synchronously; response carries the new certificate.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/renew",
            method="POST",
            json={
                "request": request,
                "format": format,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "certificate": certificate,
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateDataResponseDto,
                    parse_obj_as(
                        type_=CertificateDataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def issue_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CertificateDataResponseDto]:
        """
        Issue a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to issue Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CertificateDataResponseDto]
            Certificate issued synchronously; response carries the issued certificate.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue",
            method="POST",
            json={
                "request": request,
                "format": format,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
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
                    CertificateDataResponseDto,
                    parse_obj_as(
                        type_=CertificateDataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_issue_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CertificateOperationStatusResponseDto]:
        """
        Return the current status of an asynchronous certificate issuance.

        Called for an asynchronous issuance or renewal that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response, so the Authority Provider can resolve the operation.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CertificateOperationStatusResponseDto]
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`. When `COMPLETED`, the response includes the issued certificate (Base64) in `certificateData`.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/status",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateOperationStatusResponseDto,
                    parse_obj_as(
                        type_=CertificateOperationStatusResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def cancel_issue_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Abort an in-flight certificate issuance or renewal.

        Called for an asynchronous issuance, renewal, or rekey that previously
        responded `202 Accepted`. The request body carries the RA profile
        attributes and the same `MetadataAttribute` entries returned in the
        original `202 Accepted` response, so the Authority Provider can resolve
        the operation it must abort.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/cancel",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def validate_issue_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/attributes/validate",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[RequestAttribute], direction="write"
            ),
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def identify_certificate(
        self,
        uuid_: str,
        *,
        certificate: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CertificateIdentificationResponseDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        certificate : str
            Base64 Certificate content. (certificate to be identified)

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CertificateIdentificationResponseDto]
            Certificate identified
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/identify",
            method="POST",
            json={
                "certificate": certificate,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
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
                    CertificateIdentificationResponseDto,
                    parse_obj_as(
                        type_=CertificateIdentificationResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_revoke_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BaseAttributeDto]]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BaseAttributeDto]]
            Revoke certificate attribute list retrieved
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BaseAttributeDto],
                    parse_obj_as(
                        type_=typing.List[BaseAttributeDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_issue_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BaseAttributeDto]]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BaseAttributeDto]]
            Issue certificate attribute list retrieved
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BaseAttributeDto],
                    parse_obj_as(
                        type_=typing.List[BaseAttributeDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawCertificateManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def revoke_certificate(
        self,
        uuid_: str,
        *,
        reason: CertificateRevocationReason,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Revoke a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        reason : CertificateRevocationReason
            Revocation reason

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to revoke Certificate

        certificate : str
            Base64 Certificate content. (Certificate to be revoked)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke",
            method="POST",
            json={
                "reason": reason,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "certificate": certificate,
            },
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_revoke_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CertificateOperationStatusResponseDto]:
        """
        Return the current status of an asynchronous certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. For revocation, the `certificateData` field of the response
        is unused (revocation completion carries no payload).

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CertificateOperationStatusResponseDto]
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/status",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateOperationStatusResponseDto,
                    parse_obj_as(
                        type_=CertificateOperationStatusResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def cancel_revoke_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Abort an in-flight certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/cancel",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def validate_revoke_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/attributes/validate",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[RequestAttribute], direction="write"
            ),
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def renew_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        meta: typing.Sequence[MetadataAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CertificateDataResponseDto]:
        """
        Renew a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        certificate : str
            Base64 Certificate content. (Certificate to be renewed)

        meta : typing.Sequence[MetadataAttribute]
            Metadata for the Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CertificateDataResponseDto]
            Certificate renewed synchronously; response carries the new certificate.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/renew",
            method="POST",
            json={
                "request": request,
                "format": format,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "certificate": certificate,
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateDataResponseDto,
                    parse_obj_as(
                        type_=CertificateDataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def issue_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CertificateDataResponseDto]:
        """
        Issue a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to issue Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CertificateDataResponseDto]
            Certificate issued synchronously; response carries the issued certificate.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue",
            method="POST",
            json={
                "request": request,
                "format": format,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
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
                    CertificateDataResponseDto,
                    parse_obj_as(
                        type_=CertificateDataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_issue_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CertificateOperationStatusResponseDto]:
        """
        Return the current status of an asynchronous certificate issuance.

        Called for an asynchronous issuance or renewal that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response, so the Authority Provider can resolve the operation.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CertificateOperationStatusResponseDto]
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`. When `COMPLETED`, the response includes the issued certificate (Base64) in `certificateData`.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/status",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                    CertificateOperationStatusResponseDto,
                    parse_obj_as(
                        type_=CertificateOperationStatusResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def cancel_issue_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Abort an in-flight certificate issuance or renewal.

        Called for an asynchronous issuance, renewal, or rekey that previously
        responded `202 Accepted`. The request body carries the RA profile
        attributes and the same `MetadataAttribute` entries returned in the
        original `202 Accepted` response, so the Authority Provider can resolve
        the operation it must abort.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/cancel",
            method="POST",
            json={
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Sequence[MetadataAttribute], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def validate_issue_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/attributes/validate",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[RequestAttribute], direction="write"
            ),
            headers={
                "content-type": "application/json",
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
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def identify_certificate(
        self,
        uuid_: str,
        *,
        certificate: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CertificateIdentificationResponseDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        certificate : str
            Base64 Certificate content. (certificate to be identified)

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CertificateIdentificationResponseDto]
            Certificate identified
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/identify",
            method="POST",
            json={
                "certificate": certificate,
                "raProfileAttributes": convert_and_respect_annotation_metadata(
                    object_=ra_profile_attributes, annotation=typing.Sequence[RequestAttribute], direction="write"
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
                    CertificateIdentificationResponseDto,
                    parse_obj_as(
                        type_=CertificateIdentificationResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_revoke_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BaseAttributeDto]]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BaseAttributeDto]]
            Revoke certificate attribute list retrieved
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/revoke/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BaseAttributeDto],
                    parse_obj_as(
                        type_=typing.List[BaseAttributeDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.List[str],
                        parse_obj_as(
                            type_=typing.List[str],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_issue_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BaseAttributeDto]]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BaseAttributeDto]]
            Issue certificate attribute list retrieved
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/authorityProvider/authorities/{encode_path_param(uuid_)}/certificates/issue/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BaseAttributeDto],
                    parse_obj_as(
                        type_=typing.List[BaseAttributeDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        AuthenticationServiceExceptionDto,
                        parse_obj_as(
                            type_=AuthenticationServiceExceptionDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorMessageDto,
                        parse_obj_as(
                            type_=ErrorMessageDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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
