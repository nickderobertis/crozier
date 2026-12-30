

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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

    def get_recs_catalog_csv(
        self, catalog_id: str, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Download a CSV with all current catalog data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog you want to download

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
        client.recommendations.get_recs_catalog_csv(
            catalog_id="catalog_id",
            date="date",
        )
        """
        _response = self._raw_client.get_recs_catalog_csv(catalog_id, date, request_options=request_options)
        return _response.data

    def get_recs_output_csv(
        self,
        catalog_id: str,
        recommender_id: str,
        date: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Download a CSV with all computed recommendations output data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog which contains the Recommender

        recommender_id : str
            The Recommender ID of the Recommender you want to get output from

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
        client.recommendations.get_recs_output_csv(
            catalog_id="catalog_id",
            recommender_id="recommender_id",
            date="date",
        )
        """
        _response = self._raw_client.get_recs_output_csv(
            catalog_id, recommender_id, date, request_options=request_options
        )
        return _response.data

    def get_recs_stats_csv(
        self, catalog_id: str, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Download a CSV with summary stats data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog you want to download stats for

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
        client.recommendations.get_recs_stats_csv(
            catalog_id="catalog_id",
            date="date",
        )
        """
        _response = self._raw_client.get_recs_stats_csv(catalog_id, date, request_options=request_options)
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

    async def get_recs_catalog_csv(
        self, catalog_id: str, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Download a CSV with all current catalog data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog you want to download

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
            await client.recommendations.get_recs_catalog_csv(
                catalog_id="catalog_id",
                date="date",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_recs_catalog_csv(catalog_id, date, request_options=request_options)
        return _response.data

    async def get_recs_output_csv(
        self,
        catalog_id: str,
        recommender_id: str,
        date: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Download a CSV with all computed recommendations output data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog which contains the Recommender

        recommender_id : str
            The Recommender ID of the Recommender you want to get output from

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
            await client.recommendations.get_recs_output_csv(
                catalog_id="catalog_id",
                recommender_id="recommender_id",
                date="date",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_recs_output_csv(
            catalog_id, recommender_id, date, request_options=request_options
        )
        return _response.data

    async def get_recs_stats_csv(
        self, catalog_id: str, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Download a CSV with summary stats data

        Parameters
        ----------
        catalog_id : str
            The Catalog ID of the Catalog you want to download stats for

        date : str
            A string in JSON format that includes all the fields to create a Custom Event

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
            await client.recommendations.get_recs_stats_csv(
                catalog_id="catalog_id",
                date="date",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_recs_stats_csv(catalog_id, date, request_options=request_options)
        return _response.data
