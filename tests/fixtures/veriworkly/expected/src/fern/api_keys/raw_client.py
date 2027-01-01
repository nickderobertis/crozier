

import datetime as dt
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
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.api_key_create_response import ApiKeyCreateResponse
from ..types.api_key_detail_response import ApiKeyDetailResponse
from ..types.api_key_list_response import ApiKeyListResponse
from ..types.api_key_scope import ApiKeyScope
from ..types.error_response import ErrorResponse
from ..types.null_data_response import NullDataResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApiKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_api_keys(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKeyListResponse]:
        """
        Lists the caller's API keys, newest first.

        **No form of the secret is returned here — not even a masked one.** Each entry carries only
        `keyPrefix`, the first 8 characters of the key, which is enough to tell keys apart in a list.
        If you lose a secret, rotate the key.

        Session-authenticated only — an API key cannot be used to manage API keys.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyListResponse]
            A list of API keys.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/api-keys",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyListResponse,
                    parse_obj_as(
                        type_=ApiKeyListResponse,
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

    def create_api_key(
        self,
        *,
        name: str,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKeyCreateResponse]:
        """
        Generates a new API key. **The full secret is returned exactly once, in this response.** It
        is stored only as an HMAC-SHA256 hash and can never be retrieved again — save it immediately.

        Session-authenticated only — an API key cannot be used to mint API keys.

        Parameters
        ----------
        name : str
            A descriptive name for the API key.

        scopes : typing.Optional[typing.Sequence[ApiKeyScope]]
            Scopes granted to the new key. Defaults to `["user:read"]` when omitted. Any
            value outside the listed set is rejected with `400`.

        rate_limit : typing.Optional[int]
            Requests allowed per 15-minute window. Defaults to 20; values above 20 are
            silently clamped down to 20 rather than rejected.

        expires_at : typing.Optional[dt.datetime]
            ISO timestamp for expiry. Defaults to 365 days from creation when omitted — keys
            are never issued without an expiry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyCreateResponse]
            API key created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/api-keys",
            method="POST",
            json={
                "name": name,
                "scopes": scopes,
                "rateLimit": rate_limit,
                "expiresAt": expires_at,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rotate_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKeyCreateResponse]:
        """
        Revokes the target key and issues a replacement in one transaction. The old secret stops
        working immediately.

        Every field in the body is optional — send `{}` to rotate the secret while carrying over the
        existing name, scopes, and rate limit. As with creation, the new secret is returned exactly
        once. The response also carries `rotatedFromId`, the id of the key that was replaced.

        Only an active, unrevoked key can be rotated; anything else returns `404`.

        Parameters
        ----------
        id : str
            The ID of the API key to rotate.

        name : typing.Optional[str]
            Replacement name. Carried over from the old key when omitted or blank.

        scopes : typing.Optional[typing.Sequence[ApiKeyScope]]
            Scopes for the replacement key. Carried over from the old key when omitted.

        rate_limit : typing.Optional[int]
            Requests allowed per 15-minute window. Carried over when omitted; values above 20
            are silently clamped down to 20.

        expires_at : typing.Optional[dt.datetime]
            New expiry. Carried over from the old key when omitted, falling back to 365 days
            from now if the old key had none.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyCreateResponse]
            API key rotated successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}/rotate",
            method="POST",
            json={
                "name": name,
                "scopes": scopes,
                "rateLimit": rate_limit,
                "expiresAt": expires_at,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def revoke_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NullDataResponse]:
        """
        Immediately disables an API key without deleting its record — `isActive` becomes false and
        `revokedAt` is stamped. The cached authentication record is purged at the same time, so the
        secret stops working right away rather than after the cache expires.

        A revoked key cannot be reactivated; rotate or create a new one instead. `data` is `null` on
        success.

        Parameters
        ----------
        id : str
            The ID of the API key to revoke.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NullDataResponse]
            API key revoked successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiKeyDetailResponse]:
        """
        Returns the full metadata record for one of the caller's keys — name, scopes, rate limit,
        expiry, revocation state, and last-used timestamp.

        **The secret is not returned**, and cannot be: only an HMAC-SHA256 hash of it is stored. If
        you have lost a key's value, rotate it. `keyPrefix` and `keySuffix` are the only fragments
        kept, and neither is enough to reconstruct the key.

        Session-authenticated only — an API key cannot be used to manage API keys.

        Parameters
        ----------
        id : str
            The ID of the API key to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyDetailResponse]
            API key fetched successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyDetailResponse,
                    parse_obj_as(
                        type_=ApiKeyDetailResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NullDataResponse]:
        """
        Permanently removes an API key and its record. Use `POST /api-keys/{id}/revoke` instead if
        you want to keep the audit trail.

        `data` is `null` on success.

        Parameters
        ----------
        id : str
            The ID of the API key to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NullDataResponse]
            API key deleted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawApiKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_api_keys(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKeyListResponse]:
        """
        Lists the caller's API keys, newest first.

        **No form of the secret is returned here — not even a masked one.** Each entry carries only
        `keyPrefix`, the first 8 characters of the key, which is enough to tell keys apart in a list.
        If you lose a secret, rotate the key.

        Session-authenticated only — an API key cannot be used to manage API keys.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyListResponse]
            A list of API keys.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/api-keys",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyListResponse,
                    parse_obj_as(
                        type_=ApiKeyListResponse,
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

    async def create_api_key(
        self,
        *,
        name: str,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKeyCreateResponse]:
        """
        Generates a new API key. **The full secret is returned exactly once, in this response.** It
        is stored only as an HMAC-SHA256 hash and can never be retrieved again — save it immediately.

        Session-authenticated only — an API key cannot be used to mint API keys.

        Parameters
        ----------
        name : str
            A descriptive name for the API key.

        scopes : typing.Optional[typing.Sequence[ApiKeyScope]]
            Scopes granted to the new key. Defaults to `["user:read"]` when omitted. Any
            value outside the listed set is rejected with `400`.

        rate_limit : typing.Optional[int]
            Requests allowed per 15-minute window. Defaults to 20; values above 20 are
            silently clamped down to 20 rather than rejected.

        expires_at : typing.Optional[dt.datetime]
            ISO timestamp for expiry. Defaults to 365 days from creation when omitted — keys
            are never issued without an expiry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyCreateResponse]
            API key created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/api-keys",
            method="POST",
            json={
                "name": name,
                "scopes": scopes,
                "rateLimit": rate_limit,
                "expiresAt": expires_at,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rotate_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKeyCreateResponse]:
        """
        Revokes the target key and issues a replacement in one transaction. The old secret stops
        working immediately.

        Every field in the body is optional — send `{}` to rotate the secret while carrying over the
        existing name, scopes, and rate limit. As with creation, the new secret is returned exactly
        once. The response also carries `rotatedFromId`, the id of the key that was replaced.

        Only an active, unrevoked key can be rotated; anything else returns `404`.

        Parameters
        ----------
        id : str
            The ID of the API key to rotate.

        name : typing.Optional[str]
            Replacement name. Carried over from the old key when omitted or blank.

        scopes : typing.Optional[typing.Sequence[ApiKeyScope]]
            Scopes for the replacement key. Carried over from the old key when omitted.

        rate_limit : typing.Optional[int]
            Requests allowed per 15-minute window. Carried over when omitted; values above 20
            are silently clamped down to 20.

        expires_at : typing.Optional[dt.datetime]
            New expiry. Carried over from the old key when omitted, falling back to 365 days
            from now if the old key had none.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyCreateResponse]
            API key rotated successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}/rotate",
            method="POST",
            json={
                "name": name,
                "scopes": scopes,
                "rateLimit": rate_limit,
                "expiresAt": expires_at,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def revoke_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NullDataResponse]:
        """
        Immediately disables an API key without deleting its record — `isActive` becomes false and
        `revokedAt` is stamped. The cached authentication record is purged at the same time, so the
        secret stops working right away rather than after the cache expires.

        A revoked key cannot be reactivated; rotate or create a new one instead. `data` is `null` on
        success.

        Parameters
        ----------
        id : str
            The ID of the API key to revoke.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NullDataResponse]
            API key revoked successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiKeyDetailResponse]:
        """
        Returns the full metadata record for one of the caller's keys — name, scopes, rate limit,
        expiry, revocation state, and last-used timestamp.

        **The secret is not returned**, and cannot be: only an HMAC-SHA256 hash of it is stored. If
        you have lost a key's value, rotate it. `keyPrefix` and `keySuffix` are the only fragments
        kept, and neither is enough to reconstruct the key.

        Session-authenticated only — an API key cannot be used to manage API keys.

        Parameters
        ----------
        id : str
            The ID of the API key to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyDetailResponse]
            API key fetched successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyDetailResponse,
                    parse_obj_as(
                        type_=ApiKeyDetailResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NullDataResponse]:
        """
        Permanently removes an API key and its record. Use `POST /api-keys/{id}/revoke` instead if
        you want to keep the audit trail.

        `data` is `null` on success.

        Parameters
        ----------
        id : str
            The ID of the API key to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NullDataResponse]
            API key deleted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/api-keys/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
