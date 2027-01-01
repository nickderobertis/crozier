

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.monitoring import Monitoring
from ..types.monitoring_count import MonitoringCount
from ..types.monitoring_request_source import MonitoringRequestSource
from .raw_client import AsyncRawFinancialAssistanceMonitoringsClient, RawFinancialAssistanceMonitoringsClient


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceMonitoringsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceMonitoringsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceMonitoringsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceMonitoringsClient
        """
        return self._raw_client

    def get_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.get_monitoring(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            monitoring_id="monitoringId",
        )
        """
        _response = self._raw_client.get_monitoring(
            municipality_id, namespace, errand_id, monitoring_id, request_options=request_options
        )
        return _response.data

    def update_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        title: str,
        start_date: dt.date,
        source: typing.Optional[MonitoringRequestSource] = OMIT,
        lifecare_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

        title : str
            Short headline for the monitoring

        start_date : dt.date
            When the watch becomes relevant (monitoringsdatum)

        source : typing.Optional[MonitoringRequestSource]
            Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.

        lifecare_id : typing.Optional[str]
            The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.

        description : typing.Optional[str]
            Free-text details of what to watch for

        end_date : typing.Optional[dt.date]
            When the watch ends — open-ended when omitted. Must not be before the start date.

        created_by : typing.Optional[str]
            The caseworker who created the monitoring

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful Operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.update_monitoring(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            monitoring_id="monitoringId",
            title="Follow up income details from CSN",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.update_monitoring(
            municipality_id,
            namespace,
            errand_id,
            monitoring_id,
            title=title,
            start_date=start_date,
            source=source,
            lifecare_id=lifecare_id,
            description=description,
            end_date=end_date,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def delete_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.delete_monitoring(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            monitoring_id="monitoringId",
        )
        """
        _response = self._raw_client.delete_monitoring(
            municipality_id, namespace, errand_id, monitoring_id, request_options=request_options
        )
        return _response.data

    def list_monitorings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Monitoring]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Monitoring]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.list_monitorings(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list_monitorings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def create_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        title: str,
        start_date: dt.date,
        source: typing.Optional[MonitoringRequestSource] = OMIT,
        lifecare_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Creates a date-bound monitoring on the errand. Returns the created monitoring and its Location.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        title : str
            Short headline for the monitoring

        start_date : dt.date
            When the watch becomes relevant (monitoringsdatum)

        source : typing.Optional[MonitoringRequestSource]
            Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.

        lifecare_id : typing.Optional[str]
            The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.

        description : typing.Optional[str]
            Free-text details of what to watch for

        end_date : typing.Optional[dt.date]
            When the watch ends — open-ended when omitted. Must not be before the start date.

        created_by : typing.Optional[str]
            The caseworker who created the monitoring

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.create_monitoring(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            title="Follow up income details from CSN",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.create_monitoring(
            municipality_id,
            namespace,
            errand_id,
            title=title,
            start_date=start_date,
            source=source,
            lifecare_id=lifecare_id,
            description=description,
            end_date=end_date,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def count_monitorings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MonitoringCount:
        """
        How many monitorings are on the errand. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MonitoringCount
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_monitorings.count_monitorings(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.count_monitorings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceMonitoringsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceMonitoringsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceMonitoringsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceMonitoringsClient
        """
        return self._raw_client

    async def get_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_monitorings.get_monitoring(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                monitoring_id="monitoringId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_monitoring(
            municipality_id, namespace, errand_id, monitoring_id, request_options=request_options
        )
        return _response.data

    async def update_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        title: str,
        start_date: dt.date,
        source: typing.Optional[MonitoringRequestSource] = OMIT,
        lifecare_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

        title : str
            Short headline for the monitoring

        start_date : dt.date
            When the watch becomes relevant (monitoringsdatum)

        source : typing.Optional[MonitoringRequestSource]
            Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.

        lifecare_id : typing.Optional[str]
            The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.

        description : typing.Optional[str]
            Free-text details of what to watch for

        end_date : typing.Optional[dt.date]
            When the watch ends — open-ended when omitted. Must not be before the start date.

        created_by : typing.Optional[str]
            The caseworker who created the monitoring

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful Operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_monitorings.update_monitoring(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                monitoring_id="monitoringId",
                title="Follow up income details from CSN",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_monitoring(
            municipality_id,
            namespace,
            errand_id,
            monitoring_id,
            title=title,
            start_date=start_date,
            source=source,
            lifecare_id=lifecare_id,
            description=description,
            end_date=end_date,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        monitoring_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        monitoring_id : str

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
            await client.financial_assistance_monitorings.delete_monitoring(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                monitoring_id="monitoringId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_monitoring(
            municipality_id, namespace, errand_id, monitoring_id, request_options=request_options
        )
        return _response.data

    async def list_monitorings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Monitoring]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Monitoring]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_monitorings.list_monitorings(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_monitorings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def create_monitoring(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        title: str,
        start_date: dt.date,
        source: typing.Optional[MonitoringRequestSource] = OMIT,
        lifecare_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Monitoring:
        """
        Creates a date-bound monitoring on the errand. Returns the created monitoring and its Location.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        title : str
            Short headline for the monitoring

        start_date : dt.date
            When the watch becomes relevant (monitoringsdatum)

        source : typing.Optional[MonitoringRequestSource]
            Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.

        lifecare_id : typing.Optional[str]
            The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.

        description : typing.Optional[str]
            Free-text details of what to watch for

        end_date : typing.Optional[dt.date]
            When the watch ends — open-ended when omitted. Must not be before the start date.

        created_by : typing.Optional[str]
            The caseworker who created the monitoring

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Monitoring
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_monitorings.create_monitoring(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                title="Follow up income details from CSN",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_monitoring(
            municipality_id,
            namespace,
            errand_id,
            title=title,
            start_date=start_date,
            source=source,
            lifecare_id=lifecare_id,
            description=description,
            end_date=end_date,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def count_monitorings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MonitoringCount:
        """
        How many monitorings are on the errand. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MonitoringCount
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_monitorings.count_monitorings(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_monitorings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data
