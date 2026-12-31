

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.profile_import_quota_response import ProfileImportQuotaResponse
from ..types.profile_import_response import ProfileImportResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProfileImportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_import_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProfileImportQuotaResponse]:
        """
        Returns the caller's current GitHub and LinkedIn import quota status in one call.

        - **GitHub import** is a real GitHub OAuth-backed integration (up to 30 of the account's most
          recently updated repositories, deterministically mapped to skills by repository language —
          no AI is involved). Free users get 1 import/day and may only import their own OAuth-connected
          GitHub account. Paid users (any active AI Credits or Portfolio Pro/Bundle plan) may import
          any public GitHub username, but are still capped at a hidden 50 imports/day — this protects
          the single shared `config.github.token` request budget used by every paid import and the
          GitHub sync cron job from being exhausted by one account.
        - **LinkedIn import** is not a LinkedIn API integration — it's an AI parse of raw text the
          user pastes in (copied profile text, or text extracted from an exported PDF). Free users get
          1 import/month; paid users get unlimited imports.

        Both import types share a single `replaceMaster` request flag and always create a brand-new
        RESUME document from the imported data, in addition to optionally overwriting the master
        profile.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfileImportQuotaResponse]
            Quota status fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/quota",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfileImportQuotaResponse,
                    parse_obj_as(
                        type_=ProfileImportQuotaResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def import_github(
        self,
        *,
        username_or_url: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProfileImportResponse]:
        """
        Imports a GitHub profile and repositories directly via the GitHub REST API (no AI parsing) and
        creates a new RESUME document from the result. Free users can only import their own
        OAuth-connected GitHub account (`usernameOrUrl` is ignored in that case); paid users may import
        any public username, subject to the hidden 50/day shared-token cap described on
        `GET /profiles/import/quota`.

        Parameters
        ----------
        username_or_url : str
            A GitHub username or profile URL. Free users may only import their own OAuth-connected
            account (this value is ignored server-side and the caller's authenticated GitHub login is
            used instead); paid users may import any public username.

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfileImportResponse]
            GitHub profile imported successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/github",
            method="POST",
            json={
                "usernameOrUrl": username_or_url,
                "replaceMaster": replace_master,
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
                    ProfileImportResponse,
                    parse_obj_as(
                        type_=ProfileImportResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def import_linkedin(
        self,
        *,
        profile_text: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProfileImportResponse]:
        """
        Parses raw copy-pasted LinkedIn profile text (or text extracted from an exported PDF) using AI
        and creates a new RESUME document from the result. This is an AI-parsed paste, not a LinkedIn
        API integration. Free users get 1 import/month; paid users (AI Credits or Portfolio Pro/Bundle)
        get unlimited imports.

        Parameters
        ----------
        profile_text : str
            Raw copy-pasted text from a LinkedIn profile export or PDF (parsed by AI, not fetched via any LinkedIn API).

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfileImportResponse]
            LinkedIn profile imported successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/linkedin",
            method="POST",
            json={
                "profileText": profile_text,
                "replaceMaster": replace_master,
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
                    ProfileImportResponse,
                    parse_obj_as(
                        type_=ProfileImportResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawProfileImportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_import_quota(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProfileImportQuotaResponse]:
        """
        Returns the caller's current GitHub and LinkedIn import quota status in one call.

        - **GitHub import** is a real GitHub OAuth-backed integration (up to 30 of the account's most
          recently updated repositories, deterministically mapped to skills by repository language —
          no AI is involved). Free users get 1 import/day and may only import their own OAuth-connected
          GitHub account. Paid users (any active AI Credits or Portfolio Pro/Bundle plan) may import
          any public GitHub username, but are still capped at a hidden 50 imports/day — this protects
          the single shared `config.github.token` request budget used by every paid import and the
          GitHub sync cron job from being exhausted by one account.
        - **LinkedIn import** is not a LinkedIn API integration — it's an AI parse of raw text the
          user pastes in (copied profile text, or text extracted from an exported PDF). Free users get
          1 import/month; paid users get unlimited imports.

        Both import types share a single `replaceMaster` request flag and always create a brand-new
        RESUME document from the imported data, in addition to optionally overwriting the master
        profile.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfileImportQuotaResponse]
            Quota status fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/quota",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfileImportQuotaResponse,
                    parse_obj_as(
                        type_=ProfileImportQuotaResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def import_github(
        self,
        *,
        username_or_url: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProfileImportResponse]:
        """
        Imports a GitHub profile and repositories directly via the GitHub REST API (no AI parsing) and
        creates a new RESUME document from the result. Free users can only import their own
        OAuth-connected GitHub account (`usernameOrUrl` is ignored in that case); paid users may import
        any public username, subject to the hidden 50/day shared-token cap described on
        `GET /profiles/import/quota`.

        Parameters
        ----------
        username_or_url : str
            A GitHub username or profile URL. Free users may only import their own OAuth-connected
            account (this value is ignored server-side and the caller's authenticated GitHub login is
            used instead); paid users may import any public username.

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfileImportResponse]
            GitHub profile imported successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/github",
            method="POST",
            json={
                "usernameOrUrl": username_or_url,
                "replaceMaster": replace_master,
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
                    ProfileImportResponse,
                    parse_obj_as(
                        type_=ProfileImportResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def import_linkedin(
        self,
        *,
        profile_text: str,
        replace_master: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProfileImportResponse]:
        """
        Parses raw copy-pasted LinkedIn profile text (or text extracted from an exported PDF) using AI
        and creates a new RESUME document from the result. This is an AI-parsed paste, not a LinkedIn
        API integration. Free users get 1 import/month; paid users (AI Credits or Portfolio Pro/Bundle)
        get unlimited imports.

        Parameters
        ----------
        profile_text : str
            Raw copy-pasted text from a LinkedIn profile export or PDF (parsed by AI, not fetched via any LinkedIn API).

        replace_master : typing.Optional[bool]
            When true, also overwrites the user's master profile with the imported content.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfileImportResponse]
            LinkedIn profile imported successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/profiles/import/linkedin",
            method="POST",
            json={
                "profileText": profile_text,
                "replaceMaster": replace_master,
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
                    ProfileImportResponse,
                    parse_obj_as(
                        type_=ProfileImportResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
