

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alert_certainty import AlertCertainty
from ..types.alert_collection_geo_json import AlertCollectionGeoJson
from ..types.alert_geo_json import AlertGeoJson
from ..types.alert_id import AlertId
from ..types.alert_severity import AlertSeverity
from ..types.alert_urgency import AlertUrgency
from ..types.alerts_active_count import AlertsActiveCount
from ..types.alerts_types import AlertsTypes
from ..types.area_code import AreaCode
from ..types.atsu_identifier import AtsuIdentifier
from ..types.center_weather_advisory_collection_geo_json import CenterWeatherAdvisoryCollectionGeoJson
from ..types.center_weather_advisory_geo_json import CenterWeatherAdvisoryGeoJson
from ..types.date import Date
from ..types.marine_region_code import MarineRegionCode
from ..types.nws_center_weather_service_unit_id import NwsCenterWeatherServiceUnitId
from ..types.nws_zone_id import NwsZoneId
from ..types.point_string import PointString
from ..types.sigmet_collection_geo_json import SigmetCollectionGeoJson
from ..types.sigmet_geo_json import SigmetGeoJson
from ..types.sigmet_sequence_number import SigmetSequenceNumber
from ..types.time import Time
from .raw_client import AsyncRawAlertsClient, RawAlertsClient
from .types.get_active_alerts_request_message_type_item import GetActiveAlertsRequestMessageTypeItem
from .types.get_active_alerts_request_region_type import GetActiveAlertsRequestRegionType
from .types.get_active_alerts_request_status_item import GetActiveAlertsRequestStatusItem


class AlertsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAlertsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAlertsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAlertsClient
        """
        return self._raw_client

    def get_active_alerts(
        self,
        *,
        status: typing.Optional[
            typing.Union[GetActiveAlertsRequestStatusItem, typing.Sequence[GetActiveAlertsRequestStatusItem]]
        ] = None,
        message_type: typing.Optional[
            typing.Union[GetActiveAlertsRequestMessageTypeItem, typing.Sequence[GetActiveAlertsRequestMessageTypeItem]]
        ] = None,
        event: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        point: typing.Optional[PointString] = None,
        region: typing.Optional[typing.Union[MarineRegionCode, typing.Sequence[MarineRegionCode]]] = None,
        region_type: typing.Optional[GetActiveAlertsRequestRegionType] = None,
        zone: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        urgency: typing.Optional[typing.Union[AlertUrgency, typing.Sequence[AlertUrgency]]] = None,
        severity: typing.Optional[typing.Union[AlertSeverity, typing.Sequence[AlertSeverity]]] = None,
        certainty: typing.Optional[typing.Union[AlertCertainty, typing.Sequence[AlertCertainty]]] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        status : typing.Optional[typing.Union[GetActiveAlertsRequestStatusItem, typing.Sequence[GetActiveAlertsRequestStatusItem]]]
            Status (actual, exercise, system, test, draft)

        message_type : typing.Optional[typing.Union[GetActiveAlertsRequestMessageTypeItem, typing.Sequence[GetActiveAlertsRequestMessageTypeItem]]]
            Message type (alert, update, cancel)

        event : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Event name

        code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Event code

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/territory code or marine area code This parameter is incompatible with the following parameters: point, region, region_type, zone

        point : typing.Optional[PointString]
            Point (latitude,longitude) This parameter is incompatible with the following parameters: area, region, region_type, zone

        region : typing.Optional[typing.Union[MarineRegionCode, typing.Sequence[MarineRegionCode]]]
            Marine region code This parameter is incompatible with the following parameters: area, point, region_type, zone

        region_type : typing.Optional[GetActiveAlertsRequestRegionType]
            Region type (land or marine) This parameter is incompatible with the following parameters: area, point, region, zone

        zone : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county) This parameter is incompatible with the following parameters: area, point, region, region_type

        urgency : typing.Optional[typing.Union[AlertUrgency, typing.Sequence[AlertUrgency]]]
            Urgency (immediate, expected, future, past, unknown)

        severity : typing.Optional[typing.Union[AlertSeverity, typing.Sequence[AlertSeverity]]]
            Severity (extreme, severe, moderate, minor, unknown)

        certainty : typing.Optional[typing.Union[AlertCertainty, typing.Sequence[AlertCertainty]]]
            Certainty (observed, likely, possible, unlikely, unknown)

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_active_alerts()
        """
        _response = self._raw_client.get_active_alerts(
            status=status,
            message_type=message_type,
            event=event,
            code=code,
            area=area,
            point=point,
            region=region,
            region_type=region_type,
            zone=zone,
            urgency=urgency,
            severity=severity,
            certainty=certainty,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_active_alerts_count(self, *, request_options: typing.Optional[RequestOptions] = None) -> AlertsActiveCount:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertsActiveCount
            A data structure showing the counts of active alerts broken down by various categories

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_active_alerts_count()
        """
        _response = self._raw_client.get_active_alerts_count(request_options=request_options)
        return _response.data

    def get_active_alerts_by_zone(
        self, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_active_alerts_by_zone(
            zone_id="zoneId",
        )
        """
        _response = self._raw_client.get_active_alerts_by_zone(zone_id, request_options=request_options)
        return _response.data

    def get_active_alerts_by_area(
        self, area: AreaCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        area : AreaCode
            State or Marine Area ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        from fern import AreaCode, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_active_alerts_by_area(
            area=AreaCode.AL,
        )
        """
        _response = self._raw_client.get_active_alerts_by_area(area, request_options=request_options)
        return _response.data

    def get_active_alerts_by_marine_region(
        self, region: MarineRegionCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        region : MarineRegionCode
            Marine region ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        from fern import FernApi, MarineRegionCode

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_active_alerts_by_marine_region(
            region=MarineRegionCode.AL,
        )
        """
        _response = self._raw_client.get_active_alerts_by_marine_region(region, request_options=request_options)
        return _response.data

    def get_alert_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> AlertsTypes:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertsTypes
            A list of recognized event types

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_alert_types()
        """
        _response = self._raw_client.get_alert_types(request_options=request_options)
        return _response.data

    def get_alert(self, id: AlertId, *, request_options: typing.Optional[RequestOptions] = None) -> AlertGeoJson:
        """
        Parameters
        ----------
        id : AlertId
            Alert identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertGeoJson
            An alert record

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_alert(
            id="urn:oid:2.49.0.1.840.0.404b3149af6da23b497bb9705fadc6ead564a967.005.1",
        )
        """
        _response = self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    def get_cwas_by_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CenterWeatherAdvisoryCollectionGeoJson:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherAdvisoryCollectionGeoJson
            success

        Examples
        --------
        from fern import FernApi, NwsCenterWeatherServiceUnitId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_cwas_by_cwsu(
            cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
        )
        """
        _response = self._raw_client.get_cwas_by_cwsu(cwsu_id, request_options=request_options)
        return _response.data

    def get_cwas_by_cwsu_for_date_and_sequence(
        self,
        cwsu_id: NwsCenterWeatherServiceUnitId,
        date: Date,
        sequence: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CenterWeatherAdvisoryGeoJson:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        date : Date
            Date (YYYY-MM-DD format)

        sequence : int
            Sequence number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherAdvisoryGeoJson
            success

        Examples
        --------
        import datetime

        from fern import FernApi, NwsCenterWeatherServiceUnitId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_cwas_by_cwsu_for_date_and_sequence(
            cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
            date=datetime.date.fromisoformat(
                "2025-02-23",
            ),
            sequence=1,
        )
        """
        _response = self._raw_client.get_cwas_by_cwsu_for_date_and_sequence(
            cwsu_id, date, sequence, request_options=request_options
        )
        return _response.data

    def get_sigmets(
        self,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        date: typing.Optional[Date] = None,
        atsu: typing.Optional[AtsuIdentifier] = None,
        sequence: typing.Optional[SigmetSequenceNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        date : typing.Optional[Date]
            Date (YYYY-MM-DD format)

        atsu : typing.Optional[AtsuIdentifier]
            ATSU identifier

        sequence : typing.Optional[SigmetSequenceNumber]
            SIGMET sequence number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_sigmets(
            start="0419",
            end="0419",
            date=datetime.date.fromisoformat(
                "2025-02-23",
            ),
            atsu="KKCI",
            sequence="29W",
        )
        """
        _response = self._raw_client.get_sigmets(
            start=start, end=end, date=date, atsu=atsu, sequence=sequence, request_options=request_options
        )
        return _response.data

    def get_sigmets_by_atsu(
        self, atsu: AtsuIdentifier, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_sigmets_by_atsu(
            atsu="KKCI",
        )
        """
        _response = self._raw_client.get_sigmets_by_atsu(atsu, request_options=request_options)
        return _response.data

    def get_sigmets_by_atsu_for_date(
        self, atsu: AtsuIdentifier, date: Date, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        date : Date
            Date (YYYY-MM-DD format)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_sigmets_by_atsu_for_date(
            atsu="KKCI",
            date=datetime.date.fromisoformat(
                "2025-02-23",
            ),
        )
        """
        _response = self._raw_client.get_sigmets_by_atsu_for_date(atsu, date, request_options=request_options)
        return _response.data

    def get_sigmet(
        self, atsu: AtsuIdentifier, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        date : Date
            Date (YYYY-MM-DD format)

        time : Time
            Time (HHMM format). This time is always specified in UTC (Zulu) time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetGeoJson
            success

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alerts.get_sigmet(
            atsu="KKCI",
            date=datetime.date.fromisoformat(
                "2025-02-23",
            ),
            time="0419",
        )
        """
        _response = self._raw_client.get_sigmet(atsu, date, time, request_options=request_options)
        return _response.data


class AsyncAlertsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAlertsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAlertsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAlertsClient
        """
        return self._raw_client

    async def get_active_alerts(
        self,
        *,
        status: typing.Optional[
            typing.Union[GetActiveAlertsRequestStatusItem, typing.Sequence[GetActiveAlertsRequestStatusItem]]
        ] = None,
        message_type: typing.Optional[
            typing.Union[GetActiveAlertsRequestMessageTypeItem, typing.Sequence[GetActiveAlertsRequestMessageTypeItem]]
        ] = None,
        event: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        point: typing.Optional[PointString] = None,
        region: typing.Optional[typing.Union[MarineRegionCode, typing.Sequence[MarineRegionCode]]] = None,
        region_type: typing.Optional[GetActiveAlertsRequestRegionType] = None,
        zone: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        urgency: typing.Optional[typing.Union[AlertUrgency, typing.Sequence[AlertUrgency]]] = None,
        severity: typing.Optional[typing.Union[AlertSeverity, typing.Sequence[AlertSeverity]]] = None,
        certainty: typing.Optional[typing.Union[AlertCertainty, typing.Sequence[AlertCertainty]]] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        status : typing.Optional[typing.Union[GetActiveAlertsRequestStatusItem, typing.Sequence[GetActiveAlertsRequestStatusItem]]]
            Status (actual, exercise, system, test, draft)

        message_type : typing.Optional[typing.Union[GetActiveAlertsRequestMessageTypeItem, typing.Sequence[GetActiveAlertsRequestMessageTypeItem]]]
            Message type (alert, update, cancel)

        event : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Event name

        code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Event code

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/territory code or marine area code This parameter is incompatible with the following parameters: point, region, region_type, zone

        point : typing.Optional[PointString]
            Point (latitude,longitude) This parameter is incompatible with the following parameters: area, region, region_type, zone

        region : typing.Optional[typing.Union[MarineRegionCode, typing.Sequence[MarineRegionCode]]]
            Marine region code This parameter is incompatible with the following parameters: area, point, region_type, zone

        region_type : typing.Optional[GetActiveAlertsRequestRegionType]
            Region type (land or marine) This parameter is incompatible with the following parameters: area, point, region, zone

        zone : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county) This parameter is incompatible with the following parameters: area, point, region, region_type

        urgency : typing.Optional[typing.Union[AlertUrgency, typing.Sequence[AlertUrgency]]]
            Urgency (immediate, expected, future, past, unknown)

        severity : typing.Optional[typing.Union[AlertSeverity, typing.Sequence[AlertSeverity]]]
            Severity (extreme, severe, moderate, minor, unknown)

        certainty : typing.Optional[typing.Union[AlertCertainty, typing.Sequence[AlertCertainty]]]
            Certainty (observed, likely, possible, unlikely, unknown)

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_active_alerts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_alerts(
            status=status,
            message_type=message_type,
            event=event,
            code=code,
            area=area,
            point=point,
            region=region,
            region_type=region_type,
            zone=zone,
            urgency=urgency,
            severity=severity,
            certainty=certainty,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_active_alerts_count(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertsActiveCount:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertsActiveCount
            A data structure showing the counts of active alerts broken down by various categories

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_active_alerts_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_alerts_count(request_options=request_options)
        return _response.data

    async def get_active_alerts_by_zone(
        self, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_active_alerts_by_zone(
                zone_id="zoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_alerts_by_zone(zone_id, request_options=request_options)
        return _response.data

    async def get_active_alerts_by_area(
        self, area: AreaCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        area : AreaCode
            State or Marine Area ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        import asyncio

        from fern import AreaCode, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_active_alerts_by_area(
                area=AreaCode.AL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_alerts_by_area(area, request_options=request_options)
        return _response.data

    async def get_active_alerts_by_marine_region(
        self, region: MarineRegionCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlertCollectionGeoJson:
        """
        Parameters
        ----------
        region : MarineRegionCode
            Marine region ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertCollectionGeoJson
            A collection of alerts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MarineRegionCode

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_active_alerts_by_marine_region(
                region=MarineRegionCode.AL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_alerts_by_marine_region(region, request_options=request_options)
        return _response.data

    async def get_alert_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> AlertsTypes:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertsTypes
            A list of recognized event types

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_alert_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert_types(request_options=request_options)
        return _response.data

    async def get_alert(self, id: AlertId, *, request_options: typing.Optional[RequestOptions] = None) -> AlertGeoJson:
        """
        Parameters
        ----------
        id : AlertId
            Alert identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertGeoJson
            An alert record

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_alert(
                id="urn:oid:2.49.0.1.840.0.404b3149af6da23b497bb9705fadc6ead564a967.005.1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    async def get_cwas_by_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CenterWeatherAdvisoryCollectionGeoJson:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherAdvisoryCollectionGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsCenterWeatherServiceUnitId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_cwas_by_cwsu(
                cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cwas_by_cwsu(cwsu_id, request_options=request_options)
        return _response.data

    async def get_cwas_by_cwsu_for_date_and_sequence(
        self,
        cwsu_id: NwsCenterWeatherServiceUnitId,
        date: Date,
        sequence: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CenterWeatherAdvisoryGeoJson:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        date : Date
            Date (YYYY-MM-DD format)

        sequence : int
            Sequence number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherAdvisoryGeoJson
            success

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, NwsCenterWeatherServiceUnitId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_cwas_by_cwsu_for_date_and_sequence(
                cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
                date=datetime.date.fromisoformat(
                    "2025-02-23",
                ),
                sequence=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cwas_by_cwsu_for_date_and_sequence(
            cwsu_id, date, sequence, request_options=request_options
        )
        return _response.data

    async def get_sigmets(
        self,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        date: typing.Optional[Date] = None,
        atsu: typing.Optional[AtsuIdentifier] = None,
        sequence: typing.Optional[SigmetSequenceNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        date : typing.Optional[Date]
            Date (YYYY-MM-DD format)

        atsu : typing.Optional[AtsuIdentifier]
            ATSU identifier

        sequence : typing.Optional[SigmetSequenceNumber]
            SIGMET sequence number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_sigmets(
                start="0419",
                end="0419",
                date=datetime.date.fromisoformat(
                    "2025-02-23",
                ),
                atsu="KKCI",
                sequence="29W",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sigmets(
            start=start, end=end, date=date, atsu=atsu, sequence=sequence, request_options=request_options
        )
        return _response.data

    async def get_sigmets_by_atsu(
        self, atsu: AtsuIdentifier, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_sigmets_by_atsu(
                atsu="KKCI",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sigmets_by_atsu(atsu, request_options=request_options)
        return _response.data

    async def get_sigmets_by_atsu_for_date(
        self, atsu: AtsuIdentifier, date: Date, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetCollectionGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        date : Date
            Date (YYYY-MM-DD format)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetCollectionGeoJson
            success

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_sigmets_by_atsu_for_date(
                atsu="KKCI",
                date=datetime.date.fromisoformat(
                    "2025-02-23",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sigmets_by_atsu_for_date(atsu, date, request_options=request_options)
        return _response.data

    async def get_sigmet(
        self, atsu: AtsuIdentifier, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SigmetGeoJson:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        date : Date
            Date (YYYY-MM-DD format)

        time : Time
            Time (HHMM format). This time is always specified in UTC (Zulu) time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SigmetGeoJson
            success

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alerts.get_sigmet(
                atsu="KKCI",
                date=datetime.date.fromisoformat(
                    "2025-02-23",
                ),
                time="0419",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sigmet(atsu, date, time, request_options=request_options)
        return _response.data
