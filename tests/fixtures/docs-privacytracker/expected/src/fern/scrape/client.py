

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.scrape_result import ScrapeResult
from .raw_client import AsyncRawScrapeClient, RawScrapeClient


OMIT = typing.cast(typing.Any, ...)


class ScrapeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScrapeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScrapeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScrapeClient
        """
        return self._raw_client

    def scrape_app_store_privacy_labels(
        self,
        *,
        urls: typing.Sequence[str],
        resync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapeResult:
        """
        Fetches each App Store URL, parses the privacy section, and persists
        the result. With `resync: true`, re-scrapes apps already in the DB and
        produces change notifications.

        Parameters
        ----------
        urls : typing.Sequence[str]

        resync : typing.Optional[bool]
            Re-scrape an app already in the database (produces change notifications).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapeResult
            Scrape complete.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.scrape.scrape_app_store_privacy_labels(
            urls=[
                "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580"
            ],
        )
        """
        _response = self._raw_client.scrape_app_store_privacy_labels(
            urls=urls, resync=resync, request_options=request_options
        )
        return _response.data


class AsyncScrapeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScrapeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScrapeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScrapeClient
        """
        return self._raw_client

    async def scrape_app_store_privacy_labels(
        self,
        *,
        urls: typing.Sequence[str],
        resync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapeResult:
        """
        Fetches each App Store URL, parses the privacy section, and persists
        the result. With `resync: true`, re-scrapes apps already in the DB and
        produces change notifications.

        Parameters
        ----------
        urls : typing.Sequence[str]

        resync : typing.Optional[bool]
            Re-scrape an app already in the database (produces change notifications).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapeResult
            Scrape complete.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.scrape.scrape_app_store_privacy_labels(
                urls=[
                    "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580"
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.scrape_app_store_privacy_labels(
            urls=urls, resync=resync, request_options=request_options
        )
        return _response.data
