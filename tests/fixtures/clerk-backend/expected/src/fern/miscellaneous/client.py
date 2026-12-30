

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMiscellaneousClient, RawMiscellaneousClient


class MiscellaneousClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMiscellaneousClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMiscellaneousClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMiscellaneousClient
        """
        return self._raw_client

    def getinterstitialmarkup(
        self,
        *,
        frontend_api: typing.Optional[str] = None,
        publishable_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The Clerk interstitial endpoint serves an html page that loads clerk.js in order to check the user's authentication state.
        It is used by Clerk SDKs when the user's authentication state cannot be immediately determined.

        Parameters
        ----------
        frontend_api : typing.Optional[str]
            The Frontend API key of your instance

        publishable_key : typing.Optional[str]
            The publishable key of your instance

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.miscellaneous.getinterstitialmarkup()
        """
        _response = self._raw_client.getinterstitialmarkup(
            frontend_api=frontend_api, publishable_key=publishable_key, request_options=request_options
        )
        return _response.data


class AsyncMiscellaneousClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMiscellaneousClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMiscellaneousClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMiscellaneousClient
        """
        return self._raw_client

    async def getinterstitialmarkup(
        self,
        *,
        frontend_api: typing.Optional[str] = None,
        publishable_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The Clerk interstitial endpoint serves an html page that loads clerk.js in order to check the user's authentication state.
        It is used by Clerk SDKs when the user's authentication state cannot be immediately determined.

        Parameters
        ----------
        frontend_api : typing.Optional[str]
            The Frontend API key of your instance

        publishable_key : typing.Optional[str]
            The publishable key of your instance

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.miscellaneous.getinterstitialmarkup()


        asyncio.run(main())
        """
        _response = await self._raw_client.getinterstitialmarkup(
            frontend_api=frontend_api, publishable_key=publishable_key, request_options=request_options
        )
        return _response.data
