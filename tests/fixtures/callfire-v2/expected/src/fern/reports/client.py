

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_delivery_report import PageDeliveryReport
from .raw_client import AsyncRawReportsClient, RawReportsClient
from .types.get_delivery_reports_request_delivery_category import GetDeliveryReportsRequestDeliveryCategory
from .types.get_delivery_reports_request_delivery_state import GetDeliveryReportsRequestDeliveryState


class ReportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReportsClient
        """
        return self._raw_client

    def get_delivery_reports(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        delivery_category: typing.Optional[GetDeliveryReportsRequestDeliveryCategory] = None,
        delivery_state: typing.Optional[GetDeliveryReportsRequestDeliveryState] = None,
        carrier: typing.Optional[str] = None,
        message_text: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDeliveryReport:
        """
        Get delivery reports

        Parameters
        ----------
        start_date : typing.Optional[str]
            ~

        end_date : typing.Optional[str]
            ~

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        campaign_id : typing.Optional[int]
            ~

        from_number : typing.Optional[str]
            ~

        to_number : typing.Optional[str]
            ~

        delivery_category : typing.Optional[GetDeliveryReportsRequestDeliveryCategory]
            ~

        delivery_state : typing.Optional[GetDeliveryReportsRequestDeliveryState]
            ~

        carrier : typing.Optional[str]
            ~

        message_text : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDeliveryReport
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.reports.get_delivery_reports()
        """
        _response = self._raw_client.get_delivery_reports(
            start_date=start_date,
            end_date=end_date,
            limit=limit,
            offset=offset,
            campaign_id=campaign_id,
            from_number=from_number,
            to_number=to_number,
            delivery_category=delivery_category,
            delivery_state=delivery_state,
            carrier=carrier,
            message_text=message_text,
            request_options=request_options,
        )
        return _response.data


class AsyncReportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReportsClient
        """
        return self._raw_client

    async def get_delivery_reports(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        delivery_category: typing.Optional[GetDeliveryReportsRequestDeliveryCategory] = None,
        delivery_state: typing.Optional[GetDeliveryReportsRequestDeliveryState] = None,
        carrier: typing.Optional[str] = None,
        message_text: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDeliveryReport:
        """
        Get delivery reports

        Parameters
        ----------
        start_date : typing.Optional[str]
            ~

        end_date : typing.Optional[str]
            ~

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        campaign_id : typing.Optional[int]
            ~

        from_number : typing.Optional[str]
            ~

        to_number : typing.Optional[str]
            ~

        delivery_category : typing.Optional[GetDeliveryReportsRequestDeliveryCategory]
            ~

        delivery_state : typing.Optional[GetDeliveryReportsRequestDeliveryState]
            ~

        carrier : typing.Optional[str]
            ~

        message_text : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageDeliveryReport
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.reports.get_delivery_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_delivery_reports(
            start_date=start_date,
            end_date=end_date,
            limit=limit,
            offset=offset,
            campaign_id=campaign_id,
            from_number=from_number,
            to_number=to_number,
            delivery_category=delivery_category,
            delivery_state=delivery_state,
            carrier=carrier,
            message_text=message_text,
            request_options=request_options,
        )
        return _response.data
