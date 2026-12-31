

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.null_data_response import NullDataResponse
from ..types.public_share_response import PublicShareResponse
from ..types.share_link_list_response import ShareLinkListResponse
from ..types.share_link_response import ShareLinkResponse
from ..types.shared_document_ids_response import SharedDocumentIdsResponse
from .raw_client import AsyncRawSharesClient, RawSharesClient


OMIT = typing.cast(typing.Any, ...)


class SharesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharesClient
        """
        return self._raw_client

    def create_share_link(
        self,
        *,
        document_id: str,
        snapshot: typing.Dict[str, typing.Any],
        password: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        no_expiry: typing.Optional[bool] = OMIT,
        update_slug: typing.Optional[bool] = OMIT,
        remove_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareLinkResponse:
        """
        Creates (or replaces, if one already exists for this document) a public share link for a
        document. Optionally password-protected — passwords are scrypt-hashed and never returned in
        any response — and optionally set to expire.

        The caller **must have claimed a username first**, since it forms the public URL
        (`/{username}/{slug}`); without one the request fails with `400`. Requires the
        `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        snapshot : typing.Dict[str, typing.Any]
            Static content snapshot captured at share time.

        password : typing.Optional[str]
            When provided, the link is scrypt-hashed and requires this password to view.

        expires_at : typing.Optional[dt.datetime]

        no_expiry : typing.Optional[bool]

        update_slug : typing.Optional[bool]
            Regenerate the public slug instead of reusing the existing one (if a link already exists for this document).

        remove_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareLinkResponse
            Share link created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.create_share_link(
            document_id="doc_123",
            snapshot={"key": "value"},
            no_expiry=True,
        )
        """
        _response = self._raw_client.create_share_link(
            document_id=document_id,
            snapshot=snapshot,
            password=password,
            expires_at=expires_at,
            no_expiry=no_expiry,
            update_slug=update_slug,
            remove_password=remove_password,
            request_options=request_options,
        )
        return _response.data

    def list_shared_document_ids(
        self, *, ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedDocumentIdsResponse:
        """
        Given a comma-separated list of document IDs, returns which of them currently have an active (non-expired) share link. Useful for badging a document list in the UI.

        Parameters
        ----------
        ids : typing.Optional[str]
            Comma-separated document IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedDocumentIdsResponse
            Shared document ids fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.list_shared_document_ids()
        """
        _response = self._raw_client.list_shared_document_ids(ids=ids, request_options=request_options)
        return _response.data

    def list_share_links_for_document(
        self,
        document_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareLinkListResponse:
        """
        Returns the (at most one) share link for a document, offset-paginated for shape consistency with other list endpoints.

        Parameters
        ----------
        document_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareLinkListResponse
            Share links fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.list_share_links_for_document(
            document_id="documentId",
        )
        """
        _response = self._raw_client.list_share_links_for_document(
            document_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def revoke_share_link(
        self, document_id: str, share_link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
        """
        Deletes the share link, immediately breaking its public URL. `data` is `null` on success.
        Requires the `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        share_link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Share link revoked successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.revoke_share_link(
            document_id="documentId",
            share_link_id="shareLinkId",
        )
        """
        _response = self._raw_client.revoke_share_link(document_id, share_link_id, request_options=request_options)
        return _response.data

    def get_public_share_link(
        self, username: str, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicShareResponse:
        """
        Returns the shared document's title and snapshot, unless the link is password-protected — in
        which case only `passwordRequired: true` is returned and the caller must call
        `POST /shares/public/{username}/{slug}/verify` with the password.

        No user session is required, but the request is still gated: it must carry an API key, or
        originate from a whitelisted first-party origin. A bare request from an unrecognised origin
        is rejected with `401`.

        Parameters
        ----------
        username : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicShareResponse
            Shared document fetched successfully (or password required)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.get_public_share_link(
            username="username",
            slug="slug",
        )
        """
        _response = self._raw_client.get_public_share_link(username, slug, request_options=request_options)
        return _response.data

    def verify_public_share_link_password(
        self, username: str, slug: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicShareResponse:
        """
        Verifies a password-protected share link's password using a timing-safe comparison against
        the stored scrypt hash, and returns the full snapshot on success.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin, same as the read endpoint.

        **Rate limited to 3 attempts per 5 minutes per IP** — considerably tighter than the rest of
        the API, to make these links impractical to brute-force.

        Parameters
        ----------
        username : str

        slug : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicShareResponse
            Shared document unlocked successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.shares.verify_public_share_link_password(
            username="username",
            slug="slug",
            password="password",
        )
        """
        _response = self._raw_client.verify_public_share_link_password(
            username, slug, password=password, request_options=request_options
        )
        return _response.data


class AsyncSharesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharesClient
        """
        return self._raw_client

    async def create_share_link(
        self,
        *,
        document_id: str,
        snapshot: typing.Dict[str, typing.Any],
        password: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        no_expiry: typing.Optional[bool] = OMIT,
        update_slug: typing.Optional[bool] = OMIT,
        remove_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareLinkResponse:
        """
        Creates (or replaces, if one already exists for this document) a public share link for a
        document. Optionally password-protected — passwords are scrypt-hashed and never returned in
        any response — and optionally set to expire.

        The caller **must have claimed a username first**, since it forms the public URL
        (`/{username}/{slug}`); without one the request fails with `400`. Requires the
        `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        snapshot : typing.Dict[str, typing.Any]
            Static content snapshot captured at share time.

        password : typing.Optional[str]
            When provided, the link is scrypt-hashed and requires this password to view.

        expires_at : typing.Optional[dt.datetime]

        no_expiry : typing.Optional[bool]

        update_slug : typing.Optional[bool]
            Regenerate the public slug instead of reusing the existing one (if a link already exists for this document).

        remove_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareLinkResponse
            Share link created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.create_share_link(
                document_id="doc_123",
                snapshot={"key": "value"},
                no_expiry=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_share_link(
            document_id=document_id,
            snapshot=snapshot,
            password=password,
            expires_at=expires_at,
            no_expiry=no_expiry,
            update_slug=update_slug,
            remove_password=remove_password,
            request_options=request_options,
        )
        return _response.data

    async def list_shared_document_ids(
        self, *, ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedDocumentIdsResponse:
        """
        Given a comma-separated list of document IDs, returns which of them currently have an active (non-expired) share link. Useful for badging a document list in the UI.

        Parameters
        ----------
        ids : typing.Optional[str]
            Comma-separated document IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedDocumentIdsResponse
            Shared document ids fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.list_shared_document_ids()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_shared_document_ids(ids=ids, request_options=request_options)
        return _response.data

    async def list_share_links_for_document(
        self,
        document_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareLinkListResponse:
        """
        Returns the (at most one) share link for a document, offset-paginated for shape consistency with other list endpoints.

        Parameters
        ----------
        document_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareLinkListResponse
            Share links fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.list_share_links_for_document(
                document_id="documentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_share_links_for_document(
            document_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def revoke_share_link(
        self, document_id: str, share_link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
        """
        Deletes the share link, immediately breaking its public URL. `data` is `null` on success.
        Requires the `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        share_link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Share link revoked successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.revoke_share_link(
                document_id="documentId",
                share_link_id="shareLinkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_share_link(
            document_id, share_link_id, request_options=request_options
        )
        return _response.data

    async def get_public_share_link(
        self, username: str, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicShareResponse:
        """
        Returns the shared document's title and snapshot, unless the link is password-protected — in
        which case only `passwordRequired: true` is returned and the caller must call
        `POST /shares/public/{username}/{slug}/verify` with the password.

        No user session is required, but the request is still gated: it must carry an API key, or
        originate from a whitelisted first-party origin. A bare request from an unrecognised origin
        is rejected with `401`.

        Parameters
        ----------
        username : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicShareResponse
            Shared document fetched successfully (or password required)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.get_public_share_link(
                username="username",
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_share_link(username, slug, request_options=request_options)
        return _response.data

    async def verify_public_share_link_password(
        self, username: str, slug: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicShareResponse:
        """
        Verifies a password-protected share link's password using a timing-safe comparison against
        the stored scrypt hash, and returns the full snapshot on success.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin, same as the read endpoint.

        **Rate limited to 3 attempts per 5 minutes per IP** — considerably tighter than the rest of
        the API, to make these links impractical to brute-force.

        Parameters
        ----------
        username : str

        slug : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicShareResponse
            Shared document unlocked successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares.verify_public_share_link_password(
                username="username",
                slug="slug",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_public_share_link_password(
            username, slug, password=password, request_options=request_options
        )
        return _response.data
