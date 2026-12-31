

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from .types.get_confidential_profile_response import GetConfidentialProfileResponse
from .types.get_confidential_session_response import GetConfidentialSessionResponse
from .types.open_confidential_session_response import OpenConfidentialSessionResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawConfidentialClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_confidential_profile(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetConfidentialProfileResponse]:
        """
        Returns the signed `confidential_profile` artifact for a TEE service. The profile describes the attestation platform, measurement, and encryption parameters that a requester must verify before opening a confidential session.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hash of the confidential profile artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetConfidentialProfileResponse]
            Signed confidential profile artifact.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/confidential/profiles/{encode_path_param(artifact_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetConfidentialProfileResponse,
                    parse_obj_as(
                        type_=GetConfidentialProfileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def open_confidential_session(
        self,
        *,
        profile_hash: typing.Optional[str] = OMIT,
        requester_public_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OpenConfidentialSessionResponse]:
        """
        Opens a TEE session for confidential workloads. The provider generates an ephemeral key pair inside the TEE, obtains an attestation bundle, and returns the signed session artifact alongside the attestation. The requester must verify the attestation measurement matches the expected value from the profile before encrypting any input.

        Parameters
        ----------
        profile_hash : typing.Optional[str]
            Hash of the confidential profile to use for this session.

        requester_public_key : typing.Optional[str]
            Requester's ephemeral curve25519 public key (hex). The provider will encrypt session output using this key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OpenConfidentialSessionResponse]
            Session opened. Contains profile, session artifact, and attestation.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/confidential/sessions",
            method="POST",
            json={
                "profile_hash": profile_hash,
                "requester_public_key": requester_public_key,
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
                    OpenConfidentialSessionResponse,
                    parse_obj_as(
                        type_=OpenConfidentialSessionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_confidential_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetConfidentialSessionResponse]:
        """
        Returns the current state of a confidential session, including the session artifact and attestation bundle. Use this to re-fetch session details if needed (e.g. after a restart).

        Parameters
        ----------
        session_id : str
            Session identifier returned by `POST /v1/provider/confidential/sessions`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetConfidentialSessionResponse]
            Session details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/confidential/sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetConfidentialSessionResponse,
                    parse_obj_as(
                        type_=GetConfidentialSessionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawConfidentialClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_confidential_profile(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetConfidentialProfileResponse]:
        """
        Returns the signed `confidential_profile` artifact for a TEE service. The profile describes the attestation platform, measurement, and encryption parameters that a requester must verify before opening a confidential session.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hash of the confidential profile artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetConfidentialProfileResponse]
            Signed confidential profile artifact.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/confidential/profiles/{encode_path_param(artifact_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetConfidentialProfileResponse,
                    parse_obj_as(
                        type_=GetConfidentialProfileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def open_confidential_session(
        self,
        *,
        profile_hash: typing.Optional[str] = OMIT,
        requester_public_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OpenConfidentialSessionResponse]:
        """
        Opens a TEE session for confidential workloads. The provider generates an ephemeral key pair inside the TEE, obtains an attestation bundle, and returns the signed session artifact alongside the attestation. The requester must verify the attestation measurement matches the expected value from the profile before encrypting any input.

        Parameters
        ----------
        profile_hash : typing.Optional[str]
            Hash of the confidential profile to use for this session.

        requester_public_key : typing.Optional[str]
            Requester's ephemeral curve25519 public key (hex). The provider will encrypt session output using this key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OpenConfidentialSessionResponse]
            Session opened. Contains profile, session artifact, and attestation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/confidential/sessions",
            method="POST",
            json={
                "profile_hash": profile_hash,
                "requester_public_key": requester_public_key,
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
                    OpenConfidentialSessionResponse,
                    parse_obj_as(
                        type_=OpenConfidentialSessionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_confidential_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetConfidentialSessionResponse]:
        """
        Returns the current state of a confidential session, including the session artifact and attestation bundle. Use this to re-fetch session details if needed (e.g. after a restart).

        Parameters
        ----------
        session_id : str
            Session identifier returned by `POST /v1/provider/confidential/sessions`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetConfidentialSessionResponse]
            Session details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/confidential/sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetConfidentialSessionResponse,
                    parse_obj_as(
                        type_=GetConfidentialSessionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
