

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key_create_response import ApiKeyCreateResponse
from ..types.api_key_detail_response import ApiKeyDetailResponse
from ..types.api_key_list_response import ApiKeyListResponse
from ..types.api_key_scope import ApiKeyScope
from ..types.null_data_response import NullDataResponse
from .raw_client import AsyncRawApiKeysClient, RawApiKeysClient


OMIT = typing.cast(typing.Any, ...)


class ApiKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiKeysClient
        """
        return self._raw_client

    def get_all_api_keys(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyListResponse:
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
        ApiKeyListResponse
            A list of API keys.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.get_all_api_keys()
        """
        _response = self._raw_client.get_all_api_keys(
            limit=limit, offset=offset, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_api_key(
        self,
        *,
        name: str,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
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
        ApiKeyCreateResponse
            API key created successfully.

        Examples
        --------
        from fern import ApiKeyScope, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.create_api_key(
            name="My Documentation Key",
            scopes=[ApiKeyScope.USER_READ, ApiKeyScope.RESUME_READ],
        )
        """
        _response = self._raw_client.create_api_key(
            name=name, scopes=scopes, rate_limit=rate_limit, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    def rotate_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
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
        ApiKeyCreateResponse
            API key rotated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.rotate_api_key(
            id="id",
        )
        """
        _response = self._raw_client.rotate_api_key(
            id, name=name, scopes=scopes, rate_limit=rate_limit, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    def revoke_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NullDataResponse:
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
        NullDataResponse
            API key revoked successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.revoke_api_key(
            id="id",
        )
        """
        _response = self._raw_client.revoke_api_key(id, request_options=request_options)
        return _response.data

    def get_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyDetailResponse:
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
        ApiKeyDetailResponse
            API key fetched successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.get_api_key(
            id="id",
        )
        """
        _response = self._raw_client.get_api_key(id, request_options=request_options)
        return _response.data

    def delete_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NullDataResponse:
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
        NullDataResponse
            API key deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.api_keys.delete_api_key(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_key(id, request_options=request_options)
        return _response.data


class AsyncApiKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiKeysClient
        """
        return self._raw_client

    async def get_all_api_keys(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyListResponse:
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
        ApiKeyListResponse
            A list of API keys.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.get_all_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_api_keys(
            limit=limit, offset=offset, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_api_key(
        self,
        *,
        name: str,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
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
        ApiKeyCreateResponse
            API key created successfully.

        Examples
        --------
        import asyncio

        from fern import ApiKeyScope, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.create_api_key(
                name="My Documentation Key",
                scopes=[ApiKeyScope.USER_READ, ApiKeyScope.RESUME_READ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_api_key(
            name=name, scopes=scopes, rate_limit=rate_limit, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    async def rotate_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[ApiKeyScope]] = OMIT,
        rate_limit: typing.Optional[int] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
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
        ApiKeyCreateResponse
            API key rotated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.rotate_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rotate_api_key(
            id, name=name, scopes=scopes, rate_limit=rate_limit, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    async def revoke_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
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
        NullDataResponse
            API key revoked successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.revoke_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_api_key(id, request_options=request_options)
        return _response.data

    async def get_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyDetailResponse:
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
        ApiKeyDetailResponse
            API key fetched successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.get_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_key(id, request_options=request_options)
        return _response.data

    async def delete_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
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
        NullDataResponse
            API key deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.api_keys.delete_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_key(id, request_options=request_options)
        return _response.data
