

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_device_analytics_response import ApiResponseDeviceAnalyticsResponse
from ..types.api_response_link_analytics import ApiResponseLinkAnalytics
from ..types.api_response_trend_data import ApiResponseTrendData
from ..types.api_response_vec_geo_stats import ApiResponseVecGeoStats
from ..types.api_response_vec_referrer_stats import ApiResponseVecReferrerStats
from ..types.api_response_vec_top_link import ApiResponseVecTopLink
from ..types.group_by import GroupBy
from .raw_client import AsyncRawAnalyticsClient, RawAnalyticsClient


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

    def get_device_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDeviceAnalyticsResponse:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDeviceAnalyticsResponse
            Device statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_device_stats()
        """
        _response = self._raw_client.get_device_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def export_analytics_report(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Analytics CSV report

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.export_analytics_report()
        """
        _response = self._raw_client.export_analytics_report(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def get_geo_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecGeoStats:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecGeoStats
            Geographic statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_geo_stats()
        """
        _response = self._raw_client.get_geo_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def get_referrer_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecReferrerStats:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecReferrerStats
            Referrer statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_referrer_stats()
        """
        _response = self._raw_client.get_referrer_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def get_top_links(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecTopLink:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecTopLink
            Top links

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_top_links()
        """
        _response = self._raw_client.get_top_links(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def get_analytics_trends(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseTrendData:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTrendData
            Click trend

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_analytics_trends()
        """
        _response = self._raw_client.get_analytics_trends(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    def get_link_analytics(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseLinkAnalytics:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseLinkAnalytics
            Link analytics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_link_analytics(
            code="code",
        )
        """
        _response = self._raw_client.get_link_analytics(
            code,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_link_device_stats(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDeviceAnalyticsResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDeviceAnalyticsResponse
            Link device statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analytics.get_link_device_stats(
            code="code",
        )
        """
        _response = self._raw_client.get_link_device_stats(
            code,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
            limit=limit,
            request_options=request_options,
        )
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

    async def get_device_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDeviceAnalyticsResponse:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDeviceAnalyticsResponse
            Device statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_device_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def export_analytics_report(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Analytics CSV report

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.export_analytics_report()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_analytics_report(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_geo_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecGeoStats:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecGeoStats
            Geographic statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_geo_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_geo_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_referrer_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecReferrerStats:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecReferrerStats
            Referrer statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_referrer_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_referrer_stats(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_top_links(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseVecTopLink:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecTopLink
            Top links

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_top_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_top_links(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_analytics_trends(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseTrendData:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTrendData
            Click trend

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_analytics_trends()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_analytics_trends(
            start_date=start_date, end_date=end_date, group_by=group_by, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_link_analytics(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseLinkAnalytics:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseLinkAnalytics
            Link analytics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_link_analytics(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_link_analytics(
            code,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_link_device_stats(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDeviceAnalyticsResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDeviceAnalyticsResponse
            Link device statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analytics.get_link_device_stats(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_link_device_stats(
            code,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
            limit=limit,
            request_options=request_options,
        )
        return _response.data
