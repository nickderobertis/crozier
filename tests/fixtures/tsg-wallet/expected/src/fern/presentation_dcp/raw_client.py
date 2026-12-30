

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
from ..types.error_dto import ErrorDto
from ..types.presentation_definition import PresentationDefinition
from ..types.presentation_response_message import PresentationResponseMessage
from ..types.verifiable_presentation import VerifiablePresentation
from .types.dcp_holder_management_controller_create_si_token_response import (
    DcpHolderManagementControllerCreateSiTokenResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPresentationDcpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def dcp_holder_controller_presentation_query(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        presentation_definition: typing.Optional[PresentationDefinition] = OMIT,
        scope: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PresentationResponseMessage]:
        """
        Request a presentation with a SIOP-token and a PresentationQueryMessage

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        presentation_definition : typing.Optional[PresentationDefinition]

        scope : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresentationResponseMessage]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dcp/presentations/query",
            method="POST",
            json={
                "@context": context,
                "type": type,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
                "scope": scope,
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
                    PresentationResponseMessage,
                    parse_obj_as(
                        type_=PresentationResponseMessage,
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

    def dcp_holder_management_controller_create_si_token(
        self, *, audience: str, scope: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DcpHolderManagementControllerCreateSiTokenResponse]:
        """
        Generates a SIOP token for the provided audience to allow it to request presentations

        Parameters
        ----------
        audience : str

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DcpHolderManagementControllerCreateSiTokenResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/dcp/holder/token",
            method="GET",
            params={
                "audience": audience,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DcpHolderManagementControllerCreateSiTokenResponse,
                    parse_obj_as(
                        type_=DcpHolderManagementControllerCreateSiTokenResponse,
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

    def dcp_verifier_management_controller_verify(
        self,
        *,
        presentation_definition: PresentationDefinition,
        scope: str,
        holder_id_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[VerifiablePresentation]]:
        """
        Request a new DCP presentation flow to start as verifier, based on a presentation defintion and a holder SIOP token

        Parameters
        ----------
        presentation_definition : PresentationDefinition

        scope : str

        holder_id_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[VerifiablePresentation]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/dcp/verifier/verify",
            method="POST",
            json={
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
                "scope": scope,
                "holderIdToken": holder_id_token,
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
                    typing.List[VerifiablePresentation],
                    parse_obj_as(
                        type_=typing.List[VerifiablePresentation],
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


class AsyncRawPresentationDcpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def dcp_holder_controller_presentation_query(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        presentation_definition: typing.Optional[PresentationDefinition] = OMIT,
        scope: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PresentationResponseMessage]:
        """
        Request a presentation with a SIOP-token and a PresentationQueryMessage

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        presentation_definition : typing.Optional[PresentationDefinition]

        scope : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresentationResponseMessage]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dcp/presentations/query",
            method="POST",
            json={
                "@context": context,
                "type": type,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
                "scope": scope,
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
                    PresentationResponseMessage,
                    parse_obj_as(
                        type_=PresentationResponseMessage,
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

    async def dcp_holder_management_controller_create_si_token(
        self, *, audience: str, scope: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DcpHolderManagementControllerCreateSiTokenResponse]:
        """
        Generates a SIOP token for the provided audience to allow it to request presentations

        Parameters
        ----------
        audience : str

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DcpHolderManagementControllerCreateSiTokenResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/dcp/holder/token",
            method="GET",
            params={
                "audience": audience,
                "scope": scope,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DcpHolderManagementControllerCreateSiTokenResponse,
                    parse_obj_as(
                        type_=DcpHolderManagementControllerCreateSiTokenResponse,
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

    async def dcp_verifier_management_controller_verify(
        self,
        *,
        presentation_definition: PresentationDefinition,
        scope: str,
        holder_id_token: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[VerifiablePresentation]]:
        """
        Request a new DCP presentation flow to start as verifier, based on a presentation defintion and a holder SIOP token

        Parameters
        ----------
        presentation_definition : PresentationDefinition

        scope : str

        holder_id_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[VerifiablePresentation]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/dcp/verifier/verify",
            method="POST",
            json={
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
                "scope": scope,
                "holderIdToken": holder_id_token,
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
                    typing.List[VerifiablePresentation],
                    parse_obj_as(
                        type_=typing.List[VerifiablePresentation],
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
