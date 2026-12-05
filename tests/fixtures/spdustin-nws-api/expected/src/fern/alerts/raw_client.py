

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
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
from ..types.problem_detail import ProblemDetail
from ..types.sigmet_collection_geo_json import SigmetCollectionGeoJson
from ..types.sigmet_geo_json import SigmetGeoJson
from ..types.sigmet_sequence_number import SigmetSequenceNumber
from ..types.time import Time
from .types.get_active_alerts_request_message_type_item import GetActiveAlertsRequestMessageTypeItem
from .types.get_active_alerts_request_region_type import GetActiveAlertsRequestRegionType
from .types.get_active_alerts_request_status_item import GetActiveAlertsRequestStatusItem
from pydantic import ValidationError


class RawAlertsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[AlertCollectionGeoJson]:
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
        HttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts/active",
            method="GET",
            params={
                "status": ",".join(map(str, status)) if isinstance(status, (list, tuple, set)) else status,
                "message_type": ",".join(map(str, message_type))
                if isinstance(message_type, (list, tuple, set))
                else message_type,
                "event": ",".join(map(str, event)) if isinstance(event, (list, tuple, set)) else event,
                "code": ",".join(map(str, code)) if isinstance(code, (list, tuple, set)) else code,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "point": point,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "region_type": region_type,
                "zone": ",".join(map(str, zone)) if isinstance(zone, (list, tuple, set)) else zone,
                "urgency": ",".join(map(str, urgency)) if isinstance(urgency, (list, tuple, set)) else urgency,
                "severity": ",".join(map(str, severity)) if isinstance(severity, (list, tuple, set)) else severity,
                "certainty": ",".join(map(str, certainty)) if isinstance(certainty, (list, tuple, set)) else certainty,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_active_alerts_count(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlertsActiveCount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertsActiveCount]
            A data structure showing the counts of active alerts broken down by various categories
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts/active/count",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertsActiveCount,
                    parse_obj_as(
                        type_=AlertsActiveCount,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_active_alerts_by_zone(
        self, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/active/zone/{encode_path_param(zone_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_active_alerts_by_area(
        self, area: AreaCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        area : AreaCode
            State or Marine Area ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/active/area/{encode_path_param(area)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_active_alerts_by_marine_region(
        self, region: MarineRegionCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        region : MarineRegionCode
            Marine region ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/active/region/{encode_path_param(region)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alert_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[AlertsTypes]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertsTypes]
            A list of recognized event types
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts/types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertsTypes,
                    parse_obj_as(
                        type_=AlertsTypes,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alert(
        self, id: AlertId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlertGeoJson]:
        """
        Parameters
        ----------
        id : AlertId
            Alert identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlertGeoJson]
            An alert record
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertGeoJson,
                    parse_obj_as(
                        type_=AlertGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cwas_by_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CenterWeatherAdvisoryCollectionGeoJson]:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CenterWeatherAdvisoryCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}/cwas",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherAdvisoryCollectionGeoJson,
                    parse_obj_as(
                        type_=CenterWeatherAdvisoryCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cwas_by_cwsu_for_date_and_sequence(
        self,
        cwsu_id: NwsCenterWeatherServiceUnitId,
        date: Date,
        sequence: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CenterWeatherAdvisoryGeoJson]:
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
        HttpResponse[CenterWeatherAdvisoryGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}/cwas/{encode_path_param(date)}/{encode_path_param(sequence)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherAdvisoryGeoJson,
                    parse_obj_as(
                        type_=CenterWeatherAdvisoryGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_sigmets(
        self,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        date: typing.Optional[Date] = None,
        atsu: typing.Optional[AtsuIdentifier] = None,
        sequence: typing.Optional[SigmetSequenceNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SigmetCollectionGeoJson]:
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
        HttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            "aviation/sigmets",
            method="GET",
            params={
                "start": start,
                "end": end,
                "date": str(date) if date is not None else None,
                "atsu": atsu,
                "sequence": sequence,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_sigmets_by_atsu(
        self, atsu: AtsuIdentifier, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SigmetCollectionGeoJson]:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_sigmets_by_atsu_for_date(
        self, atsu: AtsuIdentifier, date: Date, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SigmetCollectionGeoJson]:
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
        HttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}/{encode_path_param(date)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_sigmet(
        self, atsu: AtsuIdentifier, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SigmetGeoJson]:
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
        HttpResponse[SigmetGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}/{encode_path_param(date)}/{encode_path_param(time)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetGeoJson,
                    parse_obj_as(
                        type_=SigmetGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAlertsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[AlertCollectionGeoJson]:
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
        AsyncHttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts/active",
            method="GET",
            params={
                "status": ",".join(map(str, status)) if isinstance(status, (list, tuple, set)) else status,
                "message_type": ",".join(map(str, message_type))
                if isinstance(message_type, (list, tuple, set))
                else message_type,
                "event": ",".join(map(str, event)) if isinstance(event, (list, tuple, set)) else event,
                "code": ",".join(map(str, code)) if isinstance(code, (list, tuple, set)) else code,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "point": point,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "region_type": region_type,
                "zone": ",".join(map(str, zone)) if isinstance(zone, (list, tuple, set)) else zone,
                "urgency": ",".join(map(str, urgency)) if isinstance(urgency, (list, tuple, set)) else urgency,
                "severity": ",".join(map(str, severity)) if isinstance(severity, (list, tuple, set)) else severity,
                "certainty": ",".join(map(str, certainty)) if isinstance(certainty, (list, tuple, set)) else certainty,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_active_alerts_count(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertsActiveCount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertsActiveCount]
            A data structure showing the counts of active alerts broken down by various categories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts/active/count",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertsActiveCount,
                    parse_obj_as(
                        type_=AlertsActiveCount,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_active_alerts_by_zone(
        self, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/active/zone/{encode_path_param(zone_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_active_alerts_by_area(
        self, area: AreaCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        area : AreaCode
            State or Marine Area ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/active/area/{encode_path_param(area)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_active_alerts_by_marine_region(
        self, region: MarineRegionCode, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertCollectionGeoJson]:
        """
        Parameters
        ----------
        region : MarineRegionCode
            Marine region ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertCollectionGeoJson]
            A collection of alerts.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/active/region/{encode_path_param(region)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertCollectionGeoJson,
                    parse_obj_as(
                        type_=AlertCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alert_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertsTypes]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertsTypes]
            A list of recognized event types
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts/types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertsTypes,
                    parse_obj_as(
                        type_=AlertsTypes,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alert(
        self, id: AlertId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlertGeoJson]:
        """
        Parameters
        ----------
        id : AlertId
            Alert identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlertGeoJson]
            An alert record
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlertGeoJson,
                    parse_obj_as(
                        type_=AlertGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cwas_by_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CenterWeatherAdvisoryCollectionGeoJson]:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CenterWeatherAdvisoryCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}/cwas",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherAdvisoryCollectionGeoJson,
                    parse_obj_as(
                        type_=CenterWeatherAdvisoryCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cwas_by_cwsu_for_date_and_sequence(
        self,
        cwsu_id: NwsCenterWeatherServiceUnitId,
        date: Date,
        sequence: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CenterWeatherAdvisoryGeoJson]:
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
        AsyncHttpResponse[CenterWeatherAdvisoryGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}/cwas/{encode_path_param(date)}/{encode_path_param(sequence)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherAdvisoryGeoJson,
                    parse_obj_as(
                        type_=CenterWeatherAdvisoryGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_sigmets(
        self,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        date: typing.Optional[Date] = None,
        atsu: typing.Optional[AtsuIdentifier] = None,
        sequence: typing.Optional[SigmetSequenceNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SigmetCollectionGeoJson]:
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
        AsyncHttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "aviation/sigmets",
            method="GET",
            params={
                "start": start,
                "end": end,
                "date": str(date) if date is not None else None,
                "atsu": atsu,
                "sequence": sequence,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_sigmets_by_atsu(
        self, atsu: AtsuIdentifier, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SigmetCollectionGeoJson]:
        """
        Parameters
        ----------
        atsu : AtsuIdentifier
            ATSU identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_sigmets_by_atsu_for_date(
        self, atsu: AtsuIdentifier, date: Date, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SigmetCollectionGeoJson]:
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
        AsyncHttpResponse[SigmetCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}/{encode_path_param(date)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetCollectionGeoJson,
                    parse_obj_as(
                        type_=SigmetCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_sigmet(
        self, atsu: AtsuIdentifier, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SigmetGeoJson]:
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
        AsyncHttpResponse[SigmetGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/sigmets/{encode_path_param(atsu)}/{encode_path_param(date)}/{encode_path_param(time)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SigmetGeoJson,
                    parse_obj_as(
                        type_=SigmetGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
