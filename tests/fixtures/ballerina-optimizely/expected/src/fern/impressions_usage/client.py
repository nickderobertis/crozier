

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.impressions_usage import ImpressionsUsage
from ..types.impressions_usage_summary import ImpressionsUsageSummary
from .raw_client import AsyncRawImpressionsUsageClient, RawImpressionsUsageClient
from .types.get_impressions_usage_request_request_platforms_item import GetImpressionsUsageRequestRequestPlatformsItem


class ImpressionsUsageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImpressionsUsageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImpressionsUsageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImpressionsUsageClient
        """
        return self._raw_client

    def get_impressions_usage_request(
        self,
        account_id: int,
        *,
        usage_date_from: str,
        usage_date_to: str,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        platforms: typing.Optional[
            typing.Union[
                GetImpressionsUsageRequestRequestPlatformsItem,
                typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem],
            ]
        ] = None,
        query: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ImpressionsUsage]:
        """
        (BETA) Get Impressions Usage by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        usage_date_from : str
            Start date of date range

        usage_date_to : str
            End date of date range

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        platforms : typing.Optional[typing.Union[GetImpressionsUsageRequestRequestPlatformsItem, typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem]]]
            The platform of the Project

        query : typing.Optional[str]
            Search by experiment_id, project_id.

        sort : typing.Optional[str]
            The property to sort by.

        order : typing.Optional[str]
            The property to sort by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImpressionsUsage]
            Return Impression Usage info for account

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.impressions_usage.get_impressions_usage_request(
            account_id=1,
            usage_date_from="usage_date_from",
            usage_date_to="usage_date_to",
        )
        """
        _response = self._raw_client.get_impressions_usage_request(
            account_id,
            usage_date_from=usage_date_from,
            usage_date_to=usage_date_to,
            per_page=per_page,
            page=page,
            platforms=platforms,
            query=query,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def get_impressions_usage_summary_request(
        self, account_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImpressionsUsageSummary:
        """
        (BETA) Get Impressions Usage Summary by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImpressionsUsageSummary
            Return Impression Usage Summary for account

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.impressions_usage.get_impressions_usage_summary_request(
            account_id=1,
        )
        """
        _response = self._raw_client.get_impressions_usage_summary_request(account_id, request_options=request_options)
        return _response.data


class AsyncImpressionsUsageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImpressionsUsageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImpressionsUsageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImpressionsUsageClient
        """
        return self._raw_client

    async def get_impressions_usage_request(
        self,
        account_id: int,
        *,
        usage_date_from: str,
        usage_date_to: str,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        platforms: typing.Optional[
            typing.Union[
                GetImpressionsUsageRequestRequestPlatformsItem,
                typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem],
            ]
        ] = None,
        query: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ImpressionsUsage]:
        """
        (BETA) Get Impressions Usage by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        usage_date_from : str
            Start date of date range

        usage_date_to : str
            End date of date range

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        platforms : typing.Optional[typing.Union[GetImpressionsUsageRequestRequestPlatformsItem, typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem]]]
            The platform of the Project

        query : typing.Optional[str]
            Search by experiment_id, project_id.

        sort : typing.Optional[str]
            The property to sort by.

        order : typing.Optional[str]
            The property to sort by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImpressionsUsage]
            Return Impression Usage info for account

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.impressions_usage.get_impressions_usage_request(
                account_id=1,
                usage_date_from="usage_date_from",
                usage_date_to="usage_date_to",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_impressions_usage_request(
            account_id,
            usage_date_from=usage_date_from,
            usage_date_to=usage_date_to,
            per_page=per_page,
            page=page,
            platforms=platforms,
            query=query,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def get_impressions_usage_summary_request(
        self, account_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImpressionsUsageSummary:
        """
        (BETA) Get Impressions Usage Summary by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImpressionsUsageSummary
            Return Impression Usage Summary for account

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.impressions_usage.get_impressions_usage_summary_request(
                account_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_impressions_usage_summary_request(
            account_id, request_options=request_options
        )
        return _response.data
