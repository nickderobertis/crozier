

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.null_data_response import NullDataResponse
from ..types.portfolio_analytics_response import PortfolioAnalyticsResponse
from ..types.portfolio_draft_response import PortfolioDraftResponse
from ..types.portfolio_me_response import PortfolioMeResponse
from ..types.portfolio_preview_response import PortfolioPreviewResponse
from ..types.portfolio_public_list_response import PortfolioPublicListResponse
from ..types.portfolio_public_response import PortfolioPublicResponse
from ..types.portfolio_publish_response import PortfolioPublishResponse
from ..types.portfolio_subdomain_availability_response import PortfolioSubdomainAvailabilityResponse
from ..types.portfolio_unpublish_response import PortfolioUnpublishResponse
from .raw_client import AsyncRawPortfoliosClient, RawPortfoliosClient


OMIT = typing.cast(typing.Any, ...)


class PortfoliosClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPortfoliosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPortfoliosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPortfoliosClient
        """
        return self._raw_client

    def list_public_portfolios(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioPublicListResponse:
        """
        Lists the subdomains of every portfolio currently in `LIVE` or `GRACE` status, most recently
        updated first. Returns subdomain and timestamp only — no portfolio content.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`. Cached for 5 minutes.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublicListResponse
            Portfolios fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.list_public_portfolios()
        """
        _response = self._raw_client.list_public_portfolios(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def get_public_portfolio(
        self, subdomain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioPublicResponse:
        """
        Returns the published snapshot for a live portfolio subdomain.

        Returns `404` for a suspended portfolio, or one whose grace period has just expired — that
        lookup also flips the record to `SUSPENDED` as a side effect. Cached for up to 10 minutes,
        shortened to the remaining grace window for portfolios in `GRACE`.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublicResponse
            Portfolio fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.get_public_portfolio(
            subdomain="subdomain",
        )
        """
        _response = self._raw_client.get_public_portfolio(subdomain, request_options=request_options)
        return _response.data

    def record_portfolio_view(
        self,
        subdomain: str,
        *,
        referrer: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NullDataResponse:
        """
        Records an analytics view for a published portfolio. Responds `202 Accepted` with
        `data: null` — the count is not persisted synchronously.

        Views are buffered in Redis, deduplicated per viewer IP for 30 minutes, and flushed to
        Postgres by a scheduled job. A repeat view inside that window is accepted and silently
        dropped, so a `202` does not guarantee the count increased.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        referrer : typing.Optional[str]
            Full referring URL. Only its hostname is stored, lowercased and truncated to 255
            characters; an unparseable value is recorded as an empty host.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            View accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.record_portfolio_view(
            subdomain="subdomain",
        )
        """
        _response = self._raw_client.record_portfolio_view(
            subdomain, referrer=referrer, request_options=request_options
        )
        return _response.data

    def get_my_portfolio(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortfolioMeResponse:
        """
        Returns the caller's current portfolio draft document (if any), publication status, and
        billing summary in one call. Session-authenticated only — this route does not accept an API
        key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioMeResponse
            Portfolio state fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.get_my_portfolio()
        """
        _response = self._raw_client.get_my_portfolio(request_options=request_options)
        return _response.data

    def save_portfolio_draft(
        self,
        *,
        subdomain: str,
        snapshot: typing.Dict[str, typing.Any],
        document_id: typing.Optional[str] = OMIT,
        revision: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioDraftResponse:
        """
        Creates or updates the caller's single PORTFOLIO document with a new content snapshot.
        Uses optimistic concurrency via `revision` once a draft already exists. Session-authenticated
        only.

        The response is a trimmed projection of the document, not a full `Document` record.

        Parameters
        ----------
        subdomain : str

        snapshot : typing.Dict[str, typing.Any]
            Portfolio content. The draft schema is more permissive than the publish schema (empty strings allowed) so incomplete drafts can still be saved.

        document_id : typing.Optional[str]
            Omit to create (or continue) the user's single PORTFOLIO document.

        revision : typing.Optional[int]
            Required once a draft already exists, for optimistic concurrency (409 on mismatch).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioDraftResponse
            Draft saved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.save_portfolio_draft(
            subdomain="subdomain",
            snapshot={"key": "value"},
        )
        """
        _response = self._raw_client.save_portfolio_draft(
            subdomain=subdomain,
            snapshot=snapshot,
            document_id=document_id,
            revision=revision,
            request_options=request_options,
        )
        return _response.data

    def check_portfolio_subdomain_availability(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioSubdomainAvailabilityResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioSubdomainAvailabilityResponse
            Availability checked successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.check_portfolio_subdomain_availability(
            slug="slug",
        )
        """
        _response = self._raw_client.check_portfolio_subdomain_availability(slug, request_options=request_options)
        return _response.data

    def preview_portfolio(
        self, document_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioPreviewResponse:
        """
        Returns the caller's own portfolio draft for rendering a preview, without publishing it.
        The response is a trimmed projection of the document, not a full `Document` record — it has
        no `slug`. Session-authenticated only.

        Parameters
        ----------
        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPreviewResponse
            Draft fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.preview_portfolio(
            document_id="documentId",
        )
        """
        _response = self._raw_client.preview_portfolio(document_id, request_options=request_options)
        return _response.data

    def publish_portfolio(
        self,
        *,
        document_id: str,
        subdomain: str,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioPublishResponse:
        """
        Publishes the given draft revision to its chosen subdomain, making it publicly reachable.
        Premium templates (`nimbus`, `cipher`) require an active Creator Pro subscription.

        **Current-state caveat:** in production, publishing is gated behind a hardcoded
        `ADMIN_EMAIL` check independent of plan tier (`isAdminUser`) — regular users can save drafts,
        preview, and manage everything except actually flipping a portfolio live. This is a
        temporary rollout restriction, not a permanent product limitation. Only administrators can
        exercise this endpoint end-to-end in production today; it is unrestricted in development.

        Parameters
        ----------
        document_id : str

        subdomain : str

        revision : int
            Must match the draft's current revision (save the latest draft first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublishResponse
            Portfolio published successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.publish_portfolio(
            document_id="documentId",
            subdomain="subdomain",
            revision=1,
        )
        """
        _response = self._raw_client.publish_portfolio(
            document_id=document_id, subdomain=subdomain, revision=revision, request_options=request_options
        )
        return _response.data

    def unpublish_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioUnpublishResponse:
        """
        Takes a published portfolio offline — status becomes `SUSPENDED` with reason
        `user_unpublished`, and the underlying document reverts to `PRIVATE` visibility. The document
        itself is not deleted, so the portfolio can be republished later.

        Idempotent: if the caller has never published, the call still succeeds and returns
        `data: null`. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioUnpublishResponse
            Portfolio unpublished successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.unpublish_portfolio()
        """
        _response = self._raw_client.unpublish_portfolio(request_options=request_options)
        return _response.data

    def get_portfolio_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioAnalyticsResponse:
        """
        Views for the last 30 days plus top referrer hosts. Returns all-zero data if the caller has never published.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAnalyticsResponse
            Analytics fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolios.get_portfolio_analytics()
        """
        _response = self._raw_client.get_portfolio_analytics(request_options=request_options)
        return _response.data


class AsyncPortfoliosClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPortfoliosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPortfoliosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPortfoliosClient
        """
        return self._raw_client

    async def list_public_portfolios(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioPublicListResponse:
        """
        Lists the subdomains of every portfolio currently in `LIVE` or `GRACE` status, most recently
        updated first. Returns subdomain and timestamp only — no portfolio content.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`. Cached for 5 minutes.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublicListResponse
            Portfolios fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.list_public_portfolios()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_public_portfolios(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def get_public_portfolio(
        self, subdomain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioPublicResponse:
        """
        Returns the published snapshot for a live portfolio subdomain.

        Returns `404` for a suspended portfolio, or one whose grace period has just expired — that
        lookup also flips the record to `SUSPENDED` as a side effect. Cached for up to 10 minutes,
        shortened to the remaining grace window for portfolios in `GRACE`.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublicResponse
            Portfolio fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.get_public_portfolio(
                subdomain="subdomain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_portfolio(subdomain, request_options=request_options)
        return _response.data

    async def record_portfolio_view(
        self,
        subdomain: str,
        *,
        referrer: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NullDataResponse:
        """
        Records an analytics view for a published portfolio. Responds `202 Accepted` with
        `data: null` — the count is not persisted synchronously.

        Views are buffered in Redis, deduplicated per viewer IP for 30 minutes, and flushed to
        Postgres by a scheduled job. A repeat view inside that window is accepted and silently
        dropped, so a `202` does not guarantee the count increased.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        referrer : typing.Optional[str]
            Full referring URL. Only its hostname is stored, lowercased and truncated to 255
            characters; an unparseable value is recorded as an empty host.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            View accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.record_portfolio_view(
                subdomain="subdomain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record_portfolio_view(
            subdomain, referrer=referrer, request_options=request_options
        )
        return _response.data

    async def get_my_portfolio(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortfolioMeResponse:
        """
        Returns the caller's current portfolio draft document (if any), publication status, and
        billing summary in one call. Session-authenticated only — this route does not accept an API
        key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioMeResponse
            Portfolio state fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.get_my_portfolio()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_portfolio(request_options=request_options)
        return _response.data

    async def save_portfolio_draft(
        self,
        *,
        subdomain: str,
        snapshot: typing.Dict[str, typing.Any],
        document_id: typing.Optional[str] = OMIT,
        revision: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioDraftResponse:
        """
        Creates or updates the caller's single PORTFOLIO document with a new content snapshot.
        Uses optimistic concurrency via `revision` once a draft already exists. Session-authenticated
        only.

        The response is a trimmed projection of the document, not a full `Document` record.

        Parameters
        ----------
        subdomain : str

        snapshot : typing.Dict[str, typing.Any]
            Portfolio content. The draft schema is more permissive than the publish schema (empty strings allowed) so incomplete drafts can still be saved.

        document_id : typing.Optional[str]
            Omit to create (or continue) the user's single PORTFOLIO document.

        revision : typing.Optional[int]
            Required once a draft already exists, for optimistic concurrency (409 on mismatch).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioDraftResponse
            Draft saved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.save_portfolio_draft(
                subdomain="subdomain",
                snapshot={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_portfolio_draft(
            subdomain=subdomain,
            snapshot=snapshot,
            document_id=document_id,
            revision=revision,
            request_options=request_options,
        )
        return _response.data

    async def check_portfolio_subdomain_availability(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioSubdomainAvailabilityResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioSubdomainAvailabilityResponse
            Availability checked successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.check_portfolio_subdomain_availability(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_portfolio_subdomain_availability(slug, request_options=request_options)
        return _response.data

    async def preview_portfolio(
        self, document_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioPreviewResponse:
        """
        Returns the caller's own portfolio draft for rendering a preview, without publishing it.
        The response is a trimmed projection of the document, not a full `Document` record — it has
        no `slug`. Session-authenticated only.

        Parameters
        ----------
        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPreviewResponse
            Draft fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.preview_portfolio(
                document_id="documentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_portfolio(document_id, request_options=request_options)
        return _response.data

    async def publish_portfolio(
        self,
        *,
        document_id: str,
        subdomain: str,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioPublishResponse:
        """
        Publishes the given draft revision to its chosen subdomain, making it publicly reachable.
        Premium templates (`nimbus`, `cipher`) require an active Creator Pro subscription.

        **Current-state caveat:** in production, publishing is gated behind a hardcoded
        `ADMIN_EMAIL` check independent of plan tier (`isAdminUser`) — regular users can save drafts,
        preview, and manage everything except actually flipping a portfolio live. This is a
        temporary rollout restriction, not a permanent product limitation. Only administrators can
        exercise this endpoint end-to-end in production today; it is unrestricted in development.

        Parameters
        ----------
        document_id : str

        subdomain : str

        revision : int
            Must match the draft's current revision (save the latest draft first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioPublishResponse
            Portfolio published successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.publish_portfolio(
                document_id="documentId",
                subdomain="subdomain",
                revision=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_portfolio(
            document_id=document_id, subdomain=subdomain, revision=revision, request_options=request_options
        )
        return _response.data

    async def unpublish_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioUnpublishResponse:
        """
        Takes a published portfolio offline — status becomes `SUSPENDED` with reason
        `user_unpublished`, and the underlying document reverts to `PRIVATE` visibility. The document
        itself is not deleted, so the portfolio can be republished later.

        Idempotent: if the caller has never published, the call still succeeds and returns
        `data: null`. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioUnpublishResponse
            Portfolio unpublished successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.unpublish_portfolio()


        asyncio.run(main())
        """
        _response = await self._raw_client.unpublish_portfolio(request_options=request_options)
        return _response.data

    async def get_portfolio_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortfolioAnalyticsResponse:
        """
        Views for the last 30 days plus top referrer hosts. Returns all-zero data if the caller has never published.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAnalyticsResponse
            Analytics fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolios.get_portfolio_analytics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_portfolio_analytics(request_options=request_options)
        return _response.data
