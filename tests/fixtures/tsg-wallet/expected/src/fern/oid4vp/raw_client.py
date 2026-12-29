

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
from ..errors.forbidden_error import ForbiddenError
from ..types.credential_query import CredentialQuery
from ..types.credential_set_query import CredentialSetQuery
from ..types.error_dto import ErrorDto
from ..types.vp_token import VpToken
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOid4VpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def oid4vp_verifier_controller_get_authorization_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Get the Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/oid4vp/ar/{encode_path_param(id)}",
            method="GET",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def oid4vp_verifier_controller_status(
        self, *, vp_token: VpToken, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Submit an Authorization Response according to the OID4VP 1.0 specification using form-urlencoded format.

        Parameters
        ----------
        vp_token : VpToken
            VP Token with credential ID to presentations mapping

        state : str
            State parameter from the authorization request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/oid4vp/authorize",
            method="POST",
            data={
                "vp_token": convert_and_respect_annotation_metadata(
                    object_=vp_token, annotation=VpToken, direction="write"
                ),
                "state": state,
            },
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def oid4vp_verifier_management_controller_create(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Add an Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/oid4vp/verifier/create",
            method="POST",
            json={
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[CredentialQuery], direction="write"
                ),
                "credential_sets": convert_and_respect_annotation_metadata(
                    object_=credential_sets, annotation=typing.Sequence[CredentialSetQuery], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def oid4vp_verifier_management_controller_create_public(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Add an Authorization Request according to the OID4VP specification, allowed for unauthenticated requests.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/oid4vp/verifier/create/public",
            method="POST",
            json={
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[CredentialQuery], direction="write"
                ),
                "credential_sets": convert_and_respect_annotation_metadata(
                    object_=credential_sets, annotation=typing.Sequence[CredentialSetQuery], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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


class AsyncRawOid4VpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def oid4vp_verifier_controller_get_authorization_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Get the Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/oid4vp/ar/{encode_path_param(id)}",
            method="GET",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def oid4vp_verifier_controller_status(
        self, *, vp_token: VpToken, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Submit an Authorization Response according to the OID4VP 1.0 specification using form-urlencoded format.

        Parameters
        ----------
        vp_token : VpToken
            VP Token with credential ID to presentations mapping

        state : str
            State parameter from the authorization request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/oid4vp/authorize",
            method="POST",
            data={
                "vp_token": convert_and_respect_annotation_metadata(
                    object_=vp_token, annotation=VpToken, direction="write"
                ),
                "state": state,
            },
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def oid4vp_verifier_management_controller_create(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Add an Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/oid4vp/verifier/create",
            method="POST",
            json={
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[CredentialQuery], direction="write"
                ),
                "credential_sets": convert_and_respect_annotation_metadata(
                    object_=credential_sets, annotation=typing.Sequence[CredentialSetQuery], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def oid4vp_verifier_management_controller_create_public(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Add an Authorization Request according to the OID4VP specification, allowed for unauthenticated requests.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/oid4vp/verifier/create/public",
            method="POST",
            json={
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Sequence[CredentialQuery], direction="write"
                ),
                "credential_sets": convert_and_respect_annotation_metadata(
                    object_=credential_sets, annotation=typing.Sequence[CredentialSetQuery], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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
