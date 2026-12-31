

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.acl_dto import AclDto
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.legaltags_dto import LegaltagsDto
from ..types.not_acceptable_error_body import NotAcceptableErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.technical_assurance_dto import TechnicalAssuranceDto
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.objects_manifest_api_get_manifest_response_item import ObjectsManifestApiGetManifestResponseItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManifestClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def objects_manifest_api_get_manifest(
        self,
        *,
        uris: typing.Sequence[str],
        acl: typing.Optional[AclDto] = OMIT,
        create_missing_references: typing.Optional[bool] = OMIT,
        file_collection: typing.Optional[str] = OMIT,
        legal: typing.Optional[LegaltagsDto] = OMIT,
        tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        technical_assurances: typing.Optional[typing.Sequence[TechnicalAssuranceDto]] = OMIT,
        type_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ObjectsManifestApiGetManifestResponseItem]]:
        """
        Create the OSDU manifest for several resources.

        Parameters
        ----------
        uris : typing.Sequence[str]
            Uris of resources or dataspaces to generate a manifest for.

        acl : typing.Optional[AclDto]
            OSDU access control list information to apply.

        create_missing_references : typing.Optional[bool]
            If true, an entry corresponding to all references not currently present in OSDU storage will be added, else missing references will be added to an error list.

        file_collection : typing.Optional[str]
            When resources also included in file, provide file information to be added to manifest resources.

        legal : typing.Optional[LegaltagsDto]
            OSDU legal information to apply.

        tags : typing.Optional[typing.Dict[str, typing.Any]]
            Additional tags to add to all resources.

        technical_assurances : typing.Optional[typing.Sequence[TechnicalAssuranceDto]]
            Technical Assurance information.

        type_patterns : typing.Optional[typing.Sequence[str]]
            Energistics types to restrict search against when indexing entire dataspaces, accept * and . wildcard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ObjectsManifestApiGetManifestResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "manifests/build",
            method="POST",
            json={
                "acl": convert_and_respect_annotation_metadata(object_=acl, annotation=AclDto, direction="write"),
                "createMissingReferences": create_missing_references,
                "fileCollection": file_collection,
                "legal": convert_and_respect_annotation_metadata(
                    object_=legal, annotation=LegaltagsDto, direction="write"
                ),
                "tags": tags,
                "technicalAssurances": convert_and_respect_annotation_metadata(
                    object_=technical_assurances, annotation=typing.Sequence[TechnicalAssuranceDto], direction="write"
                ),
                "typePatterns": type_patterns,
                "uris": uris,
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
                    typing.List[ObjectsManifestApiGetManifestResponseItem],
                    parse_obj_as(
                        type_=typing.List[ObjectsManifestApiGetManifestResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawManifestClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def objects_manifest_api_get_manifest(
        self,
        *,
        uris: typing.Sequence[str],
        acl: typing.Optional[AclDto] = OMIT,
        create_missing_references: typing.Optional[bool] = OMIT,
        file_collection: typing.Optional[str] = OMIT,
        legal: typing.Optional[LegaltagsDto] = OMIT,
        tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        technical_assurances: typing.Optional[typing.Sequence[TechnicalAssuranceDto]] = OMIT,
        type_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ObjectsManifestApiGetManifestResponseItem]]:
        """
        Create the OSDU manifest for several resources.

        Parameters
        ----------
        uris : typing.Sequence[str]
            Uris of resources or dataspaces to generate a manifest for.

        acl : typing.Optional[AclDto]
            OSDU access control list information to apply.

        create_missing_references : typing.Optional[bool]
            If true, an entry corresponding to all references not currently present in OSDU storage will be added, else missing references will be added to an error list.

        file_collection : typing.Optional[str]
            When resources also included in file, provide file information to be added to manifest resources.

        legal : typing.Optional[LegaltagsDto]
            OSDU legal information to apply.

        tags : typing.Optional[typing.Dict[str, typing.Any]]
            Additional tags to add to all resources.

        technical_assurances : typing.Optional[typing.Sequence[TechnicalAssuranceDto]]
            Technical Assurance information.

        type_patterns : typing.Optional[typing.Sequence[str]]
            Energistics types to restrict search against when indexing entire dataspaces, accept * and . wildcard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ObjectsManifestApiGetManifestResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "manifests/build",
            method="POST",
            json={
                "acl": convert_and_respect_annotation_metadata(object_=acl, annotation=AclDto, direction="write"),
                "createMissingReferences": create_missing_references,
                "fileCollection": file_collection,
                "legal": convert_and_respect_annotation_metadata(
                    object_=legal, annotation=LegaltagsDto, direction="write"
                ),
                "tags": tags,
                "technicalAssurances": convert_and_respect_annotation_metadata(
                    object_=technical_assurances, annotation=typing.Sequence[TechnicalAssuranceDto], direction="write"
                ),
                "typePatterns": type_patterns,
                "uris": uris,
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
                    typing.List[ObjectsManifestApiGetManifestResponseItem],
                    parse_obj_as(
                        type_=typing.List[ObjectsManifestApiGetManifestResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
