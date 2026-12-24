

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAnalyticsClient, RawAnalyticsClient
from .types.get_admin_analytics_collections_response_item import GetAdminAnalyticsCollectionsResponseItem
from .types.get_admin_analytics_endpoints_response_item import GetAdminAnalyticsEndpointsResponseItem
from .types.get_admin_analytics_monthly_response_item import GetAdminAnalyticsMonthlyResponseItem
from .types.get_admin_analytics_storage_response import GetAdminAnalyticsStorageResponse
from .types.get_admin_analytics_top_users_response_item import GetAdminAnalyticsTopUsersResponseItem
from .types.get_admin_analytics_user_growth_response_item import GetAdminAnalyticsUserGrowthResponseItem
from .types.get_admin_users_user_id_analytics_response import GetAdminUsersUserIdAnalyticsResponse


class AnalyticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAnalyticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAnalyticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAnalyticsClient
        """
        return self._raw_client

    def get_monthly_analytics_trends(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsMonthlyResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsMonthlyResponseItem]
            Monthly trends data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_monthly_analytics_trends()
        """
        _response = self._raw_client.get_monthly_analytics_trends(request_options=request_options)
        return _response.data

    def get_top_users_by_usage(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsTopUsersResponseItem]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsTopUsersResponseItem]
            Top users data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_top_users_by_usage()
        """
        _response = self._raw_client.get_top_users_by_usage(limit=limit, request_options=request_options)
        return _response.data

    def get_collection_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsCollectionsResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsCollectionsResponseItem]
            Collection statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_collection_analytics()
        """
        _response = self._raw_client.get_collection_analytics(request_options=request_options)
        return _response.data

    def get_endpoint_usage_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsEndpointsResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsEndpointsResponseItem]
            Endpoint usage data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_endpoint_usage_statistics()
        """
        _response = self._raw_client.get_endpoint_usage_statistics(request_options=request_options)
        return _response.data

    def get_user_growth_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsUserGrowthResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsUserGrowthResponseItem]
            User growth data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_user_growth_analytics()
        """
        _response = self._raw_client.get_user_growth_analytics(request_options=request_options)
        return _response.data

    def get_storage_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminAnalyticsStorageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminAnalyticsStorageResponse
            Storage analytics data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_storage_analytics()
        """
        _response = self._raw_client.get_storage_analytics(request_options=request_options)
        return _response.data

    def get_detailed_user_analytics(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminUsersUserIdAnalyticsResponse:
        """
        Parameters
        ----------
        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminUsersUserIdAnalyticsResponse
            Detailed user analytics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.get_detailed_user_analytics(
            user_id=1,
        )
        """
        _response = self._raw_client.get_detailed_user_analytics(user_id, request_options=request_options)
        return _response.data


class AsyncAnalyticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAnalyticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAnalyticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAnalyticsClient
        """
        return self._raw_client

    async def get_monthly_analytics_trends(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsMonthlyResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsMonthlyResponseItem]
            Monthly trends data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_monthly_analytics_trends()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_monthly_analytics_trends(request_options=request_options)
        return _response.data

    async def get_top_users_by_usage(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsTopUsersResponseItem]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsTopUsersResponseItem]
            Top users data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_top_users_by_usage()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_top_users_by_usage(limit=limit, request_options=request_options)
        return _response.data

    async def get_collection_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsCollectionsResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsCollectionsResponseItem]
            Collection statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_collection_analytics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_analytics(request_options=request_options)
        return _response.data

    async def get_endpoint_usage_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsEndpointsResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsEndpointsResponseItem]
            Endpoint usage data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_endpoint_usage_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_endpoint_usage_statistics(request_options=request_options)
        return _response.data

    async def get_user_growth_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAdminAnalyticsUserGrowthResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAdminAnalyticsUserGrowthResponseItem]
            User growth data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_user_growth_analytics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_growth_analytics(request_options=request_options)
        return _response.data

    async def get_storage_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminAnalyticsStorageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminAnalyticsStorageResponse
            Storage analytics data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_storage_analytics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage_analytics(request_options=request_options)
        return _response.data

    async def get_detailed_user_analytics(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminUsersUserIdAnalyticsResponse:
        """
        Parameters
        ----------
        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminUsersUserIdAnalyticsResponse
            Detailed user analytics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_detailed_user_analytics(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_detailed_user_analytics(user_id, request_options=request_options)
        return _response.data
