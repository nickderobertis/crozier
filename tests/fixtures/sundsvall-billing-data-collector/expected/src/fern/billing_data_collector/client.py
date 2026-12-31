

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_scheduled_billing import PageScheduledBilling
from ..types.scheduled_billing import ScheduledBilling
from ..types.scheduled_billing_invoiced_in import ScheduledBillingInvoicedIn
from ..types.scheduled_billing_source import ScheduledBillingSource
from .raw_client import AsyncRawBillingDataCollectorClient, RawBillingDataCollectorClient
from .types.event_request_event_type import EventRequestEventType
from .types.get_scheduled_billing_external_id_request_source import GetScheduledBillingExternalIdRequestSource
from .types.handle_event_request_source import HandleEventRequestSource


OMIT = typing.cast(typing.Any, ...)


class BillingDataCollectorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBillingDataCollectorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBillingDataCollectorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBillingDataCollectorClient
        """
        return self._raw_client

    def get_scheduled_billing(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            id of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.get_scheduled_billing(
            municipality_id="municipalityId",
            id="b82bd8ac-1507-4d9a-958d-369261eecc14",
        )
        """
        _response = self._raw_client.get_scheduled_billing(municipality_id, id, request_options=request_options)
        return _response.data

    def update_scheduled_billing(
        self,
        municipality_id: str,
        id_: str,
        *,
        external_id: str,
        source: ScheduledBillingSource,
        billing_days_of_month: typing.Sequence[int],
        billing_months: typing.Sequence[int],
        id: typing.Optional[str] = OMIT,
        last_billed: typing.Optional[dt.datetime] = OMIT,
        next_scheduled_billing: typing.Optional[dt.date] = OMIT,
        paused: typing.Optional[bool] = OMIT,
        invoiced_in: typing.Optional[ScheduledBillingInvoicedIn] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            id of scheduled billing

        external_id : str
            External id in source system

        source : ScheduledBillingSource
            Source system where billing data is collected

        billing_days_of_month : typing.Sequence[int]

        billing_months : typing.Sequence[int]

        id : typing.Optional[str]
            Unique id for scheduled billing

        last_billed : typing.Optional[dt.datetime]
            Timestamp when of last successful billing

        next_scheduled_billing : typing.Optional[dt.date]
            Date of next scheduled billing if still active

        paused : typing.Optional[bool]
            If set to true, scheduled billing will not be triggered

        invoiced_in : typing.Optional[ScheduledBillingInvoicedIn]
            Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        from fern import FernApi, ScheduledBillingSource

        client = FernApi()
        client.billing_data_collector.update_scheduled_billing(
            municipality_id="municipalityId",
            id_="b82bd8ac-1507-4d9a-958d-369261eecc14",
            external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
            source=ScheduledBillingSource.CONTRACT,
            billing_days_of_month=[1],
            billing_months=[1],
        )
        """
        _response = self._raw_client.update_scheduled_billing(
            municipality_id,
            id_,
            external_id=external_id,
            source=source,
            billing_days_of_month=billing_days_of_month,
            billing_months=billing_months,
            id=id,
            last_billed=last_billed,
            next_scheduled_billing=next_scheduled_billing,
            paused=paused,
            invoiced_in=invoiced_in,
            request_options=request_options,
        )
        return _response.data

    def delete_scheduled_billing(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            id of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.delete_scheduled_billing(
            municipality_id="municipalityId",
            id="b82bd8ac-1507-4d9a-958d-369261eecc14",
        )
        """
        _response = self._raw_client.delete_scheduled_billing(municipality_id, id, request_options=request_options)
        return _response.data

    def handle_event(
        self,
        municipality_id_path_param: str,
        source: HandleEventRequestSource,
        *,
        id: str,
        event_type: EventRequestEventType,
        municipality_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id_path_param : str
            Municipality id

        source : HandleEventRequestSource
            Source system sending the event

        id : str
            External id

        event_type : EventRequestEventType
            Event type

        municipality_id : typing.Optional[str]
            Municipality id (taken from the path parameter when this event is delivered via the events endpoint)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.billing_data_collector import (
            EventRequestEventType,
            HandleEventRequestSource,
        )

        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.handle_event(
            municipality_id_path_param="municipalityId",
            source=HandleEventRequestSource.CONTRACT,
            id="2026-00001",
            event_type=EventRequestEventType.CREATED,
        )
        """
        _response = self._raw_client.handle_event(
            municipality_id_path_param,
            source,
            id=id,
            event_type=event_type,
            municipality_id=municipality_id,
            request_options=request_options,
        )
        return _response.data

    def trigger_billing(
        self,
        municipality_id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        family_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        start_date : dt.date

        end_date : dt.date

        family_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            FamilyIds to trigger billing for. If not provided, billing will be triggered for all supported familyIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Accepted

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.trigger_billing(
            municipality_id="municipalityId",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.trigger_billing(
            municipality_id,
            start_date=start_date,
            end_date=end_date,
            family_ids=family_ids,
            request_options=request_options,
        )
        return _response.data

    def trigger_billing1(
        self, municipality_id: str, flow_instance_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        flow_instance_id : str
            flowInstanceId to trigger billing for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.trigger_billing1(
            municipality_id="municipalityId",
            flow_instance_id="flowInstanceId",
        )
        """
        _response = self._raw_client.trigger_billing1(
            municipality_id, flow_instance_id, request_options=request_options
        )
        return _response.data

    def get_scheduled_billings(
        self,
        municipality_id: str,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageScheduledBilling
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.get_scheduled_billings(
            municipality_id="municipalityId",
        )
        """
        _response = self._raw_client.get_scheduled_billings(
            municipality_id, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    def add_scheduled_billing(
        self,
        municipality_id: str,
        *,
        external_id: str,
        source: ScheduledBillingSource,
        billing_days_of_month: typing.Sequence[int],
        billing_months: typing.Sequence[int],
        id: typing.Optional[str] = OMIT,
        last_billed: typing.Optional[dt.datetime] = OMIT,
        next_scheduled_billing: typing.Optional[dt.date] = OMIT,
        paused: typing.Optional[bool] = OMIT,
        invoiced_in: typing.Optional[ScheduledBillingInvoicedIn] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_id : str
            External id in source system

        source : ScheduledBillingSource
            Source system where billing data is collected

        billing_days_of_month : typing.Sequence[int]

        billing_months : typing.Sequence[int]

        id : typing.Optional[str]
            Unique id for scheduled billing

        last_billed : typing.Optional[dt.datetime]
            Timestamp when of last successful billing

        next_scheduled_billing : typing.Optional[dt.date]
            Date of next scheduled billing if still active

        paused : typing.Optional[bool]
            If set to true, scheduled billing will not be triggered

        invoiced_in : typing.Optional[ScheduledBillingInvoicedIn]
            Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, ScheduledBillingSource

        client = FernApi()
        client.billing_data_collector.add_scheduled_billing(
            municipality_id="municipalityId",
            external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
            source=ScheduledBillingSource.CONTRACT,
            billing_days_of_month=[1],
            billing_months=[1],
        )
        """
        _response = self._raw_client.add_scheduled_billing(
            municipality_id,
            external_id=external_id,
            source=source,
            billing_days_of_month=billing_days_of_month,
            billing_months=billing_months,
            id=id,
            last_billed=last_billed,
            next_scheduled_billing=next_scheduled_billing,
            paused=paused,
            invoiced_in=invoiced_in,
            request_options=request_options,
        )
        return _response.data

    def get_scheduled_billing_external_id(
        self,
        municipality_id: str,
        source: GetScheduledBillingExternalIdRequestSource,
        external_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        source : GetScheduledBillingExternalIdRequestSource
            Source system where data is collected

        external_id : str
            externalId of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        from fern.billing_data_collector import (
            GetScheduledBillingExternalIdRequestSource,
        )

        from fern import FernApi

        client = FernApi()
        client.billing_data_collector.get_scheduled_billing_external_id(
            municipality_id="municipalityId",
            source=GetScheduledBillingExternalIdRequestSource.CONTRACT,
            external_id="b82bd8ac-1507-4d9a-958d-369261eecc14",
        )
        """
        _response = self._raw_client.get_scheduled_billing_external_id(
            municipality_id, source, external_id, request_options=request_options
        )
        return _response.data


class AsyncBillingDataCollectorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBillingDataCollectorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBillingDataCollectorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBillingDataCollectorClient
        """
        return self._raw_client

    async def get_scheduled_billing(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            id of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.get_scheduled_billing(
                municipality_id="municipalityId",
                id="b82bd8ac-1507-4d9a-958d-369261eecc14",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scheduled_billing(municipality_id, id, request_options=request_options)
        return _response.data

    async def update_scheduled_billing(
        self,
        municipality_id: str,
        id_: str,
        *,
        external_id: str,
        source: ScheduledBillingSource,
        billing_days_of_month: typing.Sequence[int],
        billing_months: typing.Sequence[int],
        id: typing.Optional[str] = OMIT,
        last_billed: typing.Optional[dt.datetime] = OMIT,
        next_scheduled_billing: typing.Optional[dt.date] = OMIT,
        paused: typing.Optional[bool] = OMIT,
        invoiced_in: typing.Optional[ScheduledBillingInvoicedIn] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            id of scheduled billing

        external_id : str
            External id in source system

        source : ScheduledBillingSource
            Source system where billing data is collected

        billing_days_of_month : typing.Sequence[int]

        billing_months : typing.Sequence[int]

        id : typing.Optional[str]
            Unique id for scheduled billing

        last_billed : typing.Optional[dt.datetime]
            Timestamp when of last successful billing

        next_scheduled_billing : typing.Optional[dt.date]
            Date of next scheduled billing if still active

        paused : typing.Optional[bool]
            If set to true, scheduled billing will not be triggered

        invoiced_in : typing.Optional[ScheduledBillingInvoicedIn]
            Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ScheduledBillingSource

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.update_scheduled_billing(
                municipality_id="municipalityId",
                id_="b82bd8ac-1507-4d9a-958d-369261eecc14",
                external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
                source=ScheduledBillingSource.CONTRACT,
                billing_days_of_month=[1],
                billing_months=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_scheduled_billing(
            municipality_id,
            id_,
            external_id=external_id,
            source=source,
            billing_days_of_month=billing_days_of_month,
            billing_months=billing_months,
            id=id,
            last_billed=last_billed,
            next_scheduled_billing=next_scheduled_billing,
            paused=paused,
            invoiced_in=invoiced_in,
            request_options=request_options,
        )
        return _response.data

    async def delete_scheduled_billing(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            id of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.delete_scheduled_billing(
                municipality_id="municipalityId",
                id="b82bd8ac-1507-4d9a-958d-369261eecc14",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_scheduled_billing(
            municipality_id, id, request_options=request_options
        )
        return _response.data

    async def handle_event(
        self,
        municipality_id_path_param: str,
        source: HandleEventRequestSource,
        *,
        id: str,
        event_type: EventRequestEventType,
        municipality_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id_path_param : str
            Municipality id

        source : HandleEventRequestSource
            Source system sending the event

        id : str
            External id

        event_type : EventRequestEventType
            Event type

        municipality_id : typing.Optional[str]
            Municipality id (taken from the path parameter when this event is delivered via the events endpoint)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.billing_data_collector import (
            EventRequestEventType,
            HandleEventRequestSource,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.handle_event(
                municipality_id_path_param="municipalityId",
                source=HandleEventRequestSource.CONTRACT,
                id="2026-00001",
                event_type=EventRequestEventType.CREATED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_event(
            municipality_id_path_param,
            source,
            id=id,
            event_type=event_type,
            municipality_id=municipality_id,
            request_options=request_options,
        )
        return _response.data

    async def trigger_billing(
        self,
        municipality_id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        family_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        start_date : dt.date

        end_date : dt.date

        family_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            FamilyIds to trigger billing for. If not provided, billing will be triggered for all supported familyIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Accepted

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.trigger_billing(
                municipality_id="municipalityId",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_billing(
            municipality_id,
            start_date=start_date,
            end_date=end_date,
            family_ids=family_ids,
            request_options=request_options,
        )
        return _response.data

    async def trigger_billing1(
        self, municipality_id: str, flow_instance_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        flow_instance_id : str
            flowInstanceId to trigger billing for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.trigger_billing1(
                municipality_id="municipalityId",
                flow_instance_id="flowInstanceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_billing1(
            municipality_id, flow_instance_id, request_options=request_options
        )
        return _response.data

    async def get_scheduled_billings(
        self,
        municipality_id: str,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageScheduledBilling
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.get_scheduled_billings(
                municipality_id="municipalityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scheduled_billings(
            municipality_id, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    async def add_scheduled_billing(
        self,
        municipality_id: str,
        *,
        external_id: str,
        source: ScheduledBillingSource,
        billing_days_of_month: typing.Sequence[int],
        billing_months: typing.Sequence[int],
        id: typing.Optional[str] = OMIT,
        last_billed: typing.Optional[dt.datetime] = OMIT,
        next_scheduled_billing: typing.Optional[dt.date] = OMIT,
        paused: typing.Optional[bool] = OMIT,
        invoiced_in: typing.Optional[ScheduledBillingInvoicedIn] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_id : str
            External id in source system

        source : ScheduledBillingSource
            Source system where billing data is collected

        billing_days_of_month : typing.Sequence[int]

        billing_months : typing.Sequence[int]

        id : typing.Optional[str]
            Unique id for scheduled billing

        last_billed : typing.Optional[dt.datetime]
            Timestamp when of last successful billing

        next_scheduled_billing : typing.Optional[dt.date]
            Date of next scheduled billing if still active

        paused : typing.Optional[bool]
            If set to true, scheduled billing will not be triggered

        invoiced_in : typing.Optional[ScheduledBillingInvoicedIn]
            Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ScheduledBillingSource

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.add_scheduled_billing(
                municipality_id="municipalityId",
                external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
                source=ScheduledBillingSource.CONTRACT,
                billing_days_of_month=[1],
                billing_months=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_scheduled_billing(
            municipality_id,
            external_id=external_id,
            source=source,
            billing_days_of_month=billing_days_of_month,
            billing_months=billing_months,
            id=id,
            last_billed=last_billed,
            next_scheduled_billing=next_scheduled_billing,
            paused=paused,
            invoiced_in=invoiced_in,
            request_options=request_options,
        )
        return _response.data

    async def get_scheduled_billing_external_id(
        self,
        municipality_id: str,
        source: GetScheduledBillingExternalIdRequestSource,
        external_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduledBilling:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        source : GetScheduledBillingExternalIdRequestSource
            Source system where data is collected

        external_id : str
            externalId of scheduled billing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduledBilling
            Successful

        Examples
        --------
        import asyncio

        from fern.billing_data_collector import (
            GetScheduledBillingExternalIdRequestSource,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.billing_data_collector.get_scheduled_billing_external_id(
                municipality_id="municipalityId",
                source=GetScheduledBillingExternalIdRequestSource.CONTRACT,
                external_id="b82bd8ac-1507-4d9a-958d-369261eecc14",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scheduled_billing_external_id(
            municipality_id, source, external_id, request_options=request_options
        )
        return _response.data
