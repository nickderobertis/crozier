

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.recommendations import Recommendations
from .raw_client import AsyncRawRecommendationsClient, RawRecommendationsClient


class RecommendationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRecommendationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRecommendationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRecommendationsClient
        """
        return self._raw_client

    def give_api_recommendations_for_a_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Recommendations:
        """
        This API can be used to get recommended APIs for a user who logs into the API Developer Portal

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Recommendations
            OK.
            Requested recommendations are returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recommendations.give_api_recommendations_for_a_user()
        """
        _response = self._raw_client.give_api_recommendations_for_a_user(request_options=request_options)
        return _response.data


class AsyncRecommendationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRecommendationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRecommendationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRecommendationsClient
        """
        return self._raw_client

    async def give_api_recommendations_for_a_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Recommendations:
        """
        This API can be used to get recommended APIs for a user who logs into the API Developer Portal

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Recommendations
            OK.
            Requested recommendations are returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recommendations.give_api_recommendations_for_a_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.give_api_recommendations_for_a_user(request_options=request_options)
        return _response.data
