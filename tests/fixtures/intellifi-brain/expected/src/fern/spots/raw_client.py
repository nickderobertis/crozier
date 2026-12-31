

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.config import Config
from ..types.config_request import ConfigRequest
from ..types.geo_coords import GeoCoords
from ..types.id import Id
from ..types.id_read_only import IdReadOnly
from ..types.is_online import IsOnline
from ..types.item_protocol import ItemProtocol
from ..types.item_type import ItemType
from ..types.request_counter import RequestCounter
from ..types.response_default_resource import ResponseDefaultResource
from ..types.senses import Senses
from ..types.senses_request import SensesRequest
from ..types.serial_number import SerialNumber
from ..types.spot_base_antenna_report_locations_item import SpotBaseAntennaReportLocationsItem
from ..types.spot_get import SpotGet
from ..types.spot_set import SpotSet
from ..types.spot_set_create_operator import SpotSetCreateOperator
from ..types.spot_set_create_restrictions import SpotSetCreateRestrictions
from ..types.spot_set_create_type import SpotSetCreateType
from ..types.spot_set_create_value import SpotSetCreateValue
from ..types.technology import Technology
from ..types.time_created import TimeCreated
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from .types.get_spots_response import GetSpotsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSpotsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_spots(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        is_online: typing.Optional[IsOnline] = None,
        request_counter: typing.Optional[RequestCounter] = None,
        serial_number: typing.Optional[SerialNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSpotsResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        is_online : typing.Optional[IsOnline]
            Filter based on the online status.

        request_counter : typing.Optional[RequestCounter]
            Filter based on the amount of request made

        serial_number : typing.Optional[SerialNumber]
            Filter based on the serial number.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSpotsResponse]
            A JSON object containing a list of spots
        """
        _response = self._client_wrapper.httpx_client.request(
            "spots",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "is_online": is_online,
                "request_counter": request_counter,
                "serial_number": serial_number,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSpotsResponse,
                    parse_obj_as(
                        type_=GetSpotsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_spot_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SpotGet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpotGet]
            A JSON object containing the spot
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotGet,
                    parse_obj_as(
                        type_=SpotGet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_spot(
        self,
        id_path_param: str,
        *,
        report_location: typing.Optional[Id] = OMIT,
        antenna_report_locations: typing.Optional[typing.Sequence[SpotBaseAntennaReportLocationsItem]] = OMIT,
        config: typing.Optional[Config] = OMIT,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        geo_coords: typing.Optional[GeoCoords] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_online: typing.Optional[IsOnline] = OMIT,
        request_counter: typing.Optional[RequestCounter] = OMIT,
        senses: typing.Optional[Senses] = OMIT,
        senses_request: typing.Optional[SensesRequest] = OMIT,
        serial_number: typing.Optional[SerialNumber] = OMIT,
        status: typing.Optional[typing.Any] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_path_param : str
            Unique identifier

        report_location : typing.Optional[Id]

        antenna_report_locations : typing.Optional[typing.Sequence[SpotBaseAntennaReportLocationsItem]]
            You may configure this field to an object which couples individual antenna ports to locations.

        config : typing.Optional[Config]

        config_request : typing.Optional[ConfigRequest]

        geo_coords : typing.Optional[GeoCoords]

        id : typing.Optional[IdReadOnly]

        is_online : typing.Optional[IsOnline]

        request_counter : typing.Optional[RequestCounter]

        senses : typing.Optional[Senses]

        senses_request : typing.Optional[SensesRequest]

        serial_number : typing.Optional[SerialNumber]

        status : typing.Optional[typing.Any]
            An object with specific information about the spot, directly send by the spot itself when the connection is created.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "report_location": report_location,
                "antenna_report_locations": convert_and_respect_annotation_metadata(
                    object_=antenna_report_locations,
                    annotation=typing.Sequence[SpotBaseAntennaReportLocationsItem],
                    direction="write",
                ),
                "config": config,
                "config_request": config_request,
                "geo_coords": convert_and_respect_annotation_metadata(
                    object_=geo_coords, annotation=GeoCoords, direction="write"
                ),
                "id": id,
                "is_online": is_online,
                "request_counter": request_counter,
                "senses": senses,
                "senses_request": senses_request,
                "serial_number": serial_number,
                "status": status,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_spot_sets_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SpotSet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpotSet]
            A JSON object containing the spotset
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotSet,
                    parse_obj_as(
                        type_=SpotSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def add_spot_set(
        self,
        id_: str,
        *,
        area_code: typing.Optional[int] = OMIT,
        type: typing.Optional[SpotSetCreateType] = OMIT,
        length_bits: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        mask: typing.Optional[str] = OMIT,
        end: typing.Optional[str] = OMIT,
        start: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        operator: typing.Optional[SpotSetCreateOperator] = OMIT,
        value: typing.Optional[SpotSetCreateValue] = OMIT,
        itemlist_id: typing.Optional[Id] = OMIT,
        limit: typing.Optional[int] = OMIT,
        mutation: typing.Optional[str] = OMIT,
        restrictions: typing.Optional[SpotSetCreateRestrictions] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        total: typing.Optional[int] = OMIT,
        item_protocol: typing.Optional[ItemProtocol] = OMIT,
        item_technology: typing.Optional[Technology] = OMIT,
        item_type: typing.Optional[ItemType] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        setid: typing.Optional[int] = OMIT,
        spot_id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        area_code : typing.Optional[int]
            Area Code

        type : typing.Optional[SpotSetCreateType]
            Spot set type `areacode`; Matches Item with the same Area Code as specified by this set

        length_bits : typing.Optional[int]
            The length of the item code in bits

        code : typing.Optional[str]
            Item code

        mask : typing.Optional[str]
            Mask which part of the code should match.

        end : typing.Optional[str]
            End of the code range

        start : typing.Optional[str]
            Start of the code range

        key : typing.Optional[str]
            Extended data property key

        operator : typing.Optional[SpotSetCreateOperator]
            Operator

        value : typing.Optional[SpotSetCreateValue]
            Extended data property value.

        itemlist_id : typing.Optional[Id]

        limit : typing.Optional[int]
            Number, list limit, default `1000` if not specified.

        mutation : typing.Optional[str]
            Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.

        restrictions : typing.Optional[SpotSetCreateRestrictions]
            Restrict changes spot and brain.

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        total : typing.Optional[int]
            Total amount of items in this set

        item_protocol : typing.Optional[ItemProtocol]

        item_technology : typing.Optional[Technology]

        item_type : typing.Optional[ItemType]

        created_by : typing.Optional[str]
            Who was responsible for the creation of this spot list. Value determines who's allowed to manages this object.

        id : typing.Optional[IdReadOnly]

        setid : typing.Optional[int]
            Spot set unique identifier. Must be unique within a single device

        spot_id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id_)}/sets",
            method="POST",
            json={
                "area_code": area_code,
                "type": type,
                "length_bits": length_bits,
                "code": code,
                "mask": mask,
                "end": end,
                "start": start,
                "key": key,
                "operator": operator,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=SpotSetCreateValue, direction="write"
                ),
                "itemlist_id": itemlist_id,
                "limit": limit,
                "mutation": mutation,
                "restrictions": convert_and_respect_annotation_metadata(
                    object_=restrictions, annotation=SpotSetCreateRestrictions, direction="write"
                ),
                "sha1": sha1,
                "total": total,
                "item_protocol": item_protocol,
                "item_technology": item_technology,
                "item_type": item_type,
                "created_by": created_by,
                "id": id,
                "setid": setid,
                "spot_id": spot_id,
                "time_created": time_created,
                "time_updated": time_updated,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_spot_set_by_id(
        self, id: str, set_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SpotSet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        set_id : str
            Unique spot set identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpotSet]
            A JSON object containing the spotset
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets/{encode_path_param(set_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotSet,
                    parse_obj_as(
                        type_=SpotSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_spot_set(
        self,
        id: str,
        set_id: str,
        *,
        delete: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        set_id : str
            Unique spot set identifier

        delete : typing.Optional[bool]
            Request to delete a set. Remove request needs to be synchronized to the device, so it may take some time before the resource is being removed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets/{encode_path_param(set_id)}",
            method="PUT",
            json={
                "delete": delete,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSpotsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_spots(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        is_online: typing.Optional[IsOnline] = None,
        request_counter: typing.Optional[RequestCounter] = None,
        serial_number: typing.Optional[SerialNumber] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSpotsResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        is_online : typing.Optional[IsOnline]
            Filter based on the online status.

        request_counter : typing.Optional[RequestCounter]
            Filter based on the amount of request made

        serial_number : typing.Optional[SerialNumber]
            Filter based on the serial number.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSpotsResponse]
            A JSON object containing a list of spots
        """
        _response = await self._client_wrapper.httpx_client.request(
            "spots",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "is_online": is_online,
                "request_counter": request_counter,
                "serial_number": serial_number,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSpotsResponse,
                    parse_obj_as(
                        type_=GetSpotsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_spot_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SpotGet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpotGet]
            A JSON object containing the spot
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotGet,
                    parse_obj_as(
                        type_=SpotGet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_spot(
        self,
        id_path_param: str,
        *,
        report_location: typing.Optional[Id] = OMIT,
        antenna_report_locations: typing.Optional[typing.Sequence[SpotBaseAntennaReportLocationsItem]] = OMIT,
        config: typing.Optional[Config] = OMIT,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        geo_coords: typing.Optional[GeoCoords] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_online: typing.Optional[IsOnline] = OMIT,
        request_counter: typing.Optional[RequestCounter] = OMIT,
        senses: typing.Optional[Senses] = OMIT,
        senses_request: typing.Optional[SensesRequest] = OMIT,
        serial_number: typing.Optional[SerialNumber] = OMIT,
        status: typing.Optional[typing.Any] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_path_param : str
            Unique identifier

        report_location : typing.Optional[Id]

        antenna_report_locations : typing.Optional[typing.Sequence[SpotBaseAntennaReportLocationsItem]]
            You may configure this field to an object which couples individual antenna ports to locations.

        config : typing.Optional[Config]

        config_request : typing.Optional[ConfigRequest]

        geo_coords : typing.Optional[GeoCoords]

        id : typing.Optional[IdReadOnly]

        is_online : typing.Optional[IsOnline]

        request_counter : typing.Optional[RequestCounter]

        senses : typing.Optional[Senses]

        senses_request : typing.Optional[SensesRequest]

        serial_number : typing.Optional[SerialNumber]

        status : typing.Optional[typing.Any]
            An object with specific information about the spot, directly send by the spot itself when the connection is created.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "report_location": report_location,
                "antenna_report_locations": convert_and_respect_annotation_metadata(
                    object_=antenna_report_locations,
                    annotation=typing.Sequence[SpotBaseAntennaReportLocationsItem],
                    direction="write",
                ),
                "config": config,
                "config_request": config_request,
                "geo_coords": convert_and_respect_annotation_metadata(
                    object_=geo_coords, annotation=GeoCoords, direction="write"
                ),
                "id": id,
                "is_online": is_online,
                "request_counter": request_counter,
                "senses": senses,
                "senses_request": senses_request,
                "serial_number": serial_number,
                "status": status,
                "time_created": time_created,
                "time_updated": time_updated,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_spot_sets_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SpotSet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpotSet]
            A JSON object containing the spotset
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotSet,
                    parse_obj_as(
                        type_=SpotSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def add_spot_set(
        self,
        id_: str,
        *,
        area_code: typing.Optional[int] = OMIT,
        type: typing.Optional[SpotSetCreateType] = OMIT,
        length_bits: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        mask: typing.Optional[str] = OMIT,
        end: typing.Optional[str] = OMIT,
        start: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        operator: typing.Optional[SpotSetCreateOperator] = OMIT,
        value: typing.Optional[SpotSetCreateValue] = OMIT,
        itemlist_id: typing.Optional[Id] = OMIT,
        limit: typing.Optional[int] = OMIT,
        mutation: typing.Optional[str] = OMIT,
        restrictions: typing.Optional[SpotSetCreateRestrictions] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        total: typing.Optional[int] = OMIT,
        item_protocol: typing.Optional[ItemProtocol] = OMIT,
        item_technology: typing.Optional[Technology] = OMIT,
        item_type: typing.Optional[ItemType] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        setid: typing.Optional[int] = OMIT,
        spot_id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        area_code : typing.Optional[int]
            Area Code

        type : typing.Optional[SpotSetCreateType]
            Spot set type `areacode`; Matches Item with the same Area Code as specified by this set

        length_bits : typing.Optional[int]
            The length of the item code in bits

        code : typing.Optional[str]
            Item code

        mask : typing.Optional[str]
            Mask which part of the code should match.

        end : typing.Optional[str]
            End of the code range

        start : typing.Optional[str]
            Start of the code range

        key : typing.Optional[str]
            Extended data property key

        operator : typing.Optional[SpotSetCreateOperator]
            Operator

        value : typing.Optional[SpotSetCreateValue]
            Extended data property value.

        itemlist_id : typing.Optional[Id]

        limit : typing.Optional[int]
            Number, list limit, default `1000` if not specified.

        mutation : typing.Optional[str]
            Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.

        restrictions : typing.Optional[SpotSetCreateRestrictions]
            Restrict changes spot and brain.

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        total : typing.Optional[int]
            Total amount of items in this set

        item_protocol : typing.Optional[ItemProtocol]

        item_technology : typing.Optional[Technology]

        item_type : typing.Optional[ItemType]

        created_by : typing.Optional[str]
            Who was responsible for the creation of this spot list. Value determines who's allowed to manages this object.

        id : typing.Optional[IdReadOnly]

        setid : typing.Optional[int]
            Spot set unique identifier. Must be unique within a single device

        spot_id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id_)}/sets",
            method="POST",
            json={
                "area_code": area_code,
                "type": type,
                "length_bits": length_bits,
                "code": code,
                "mask": mask,
                "end": end,
                "start": start,
                "key": key,
                "operator": operator,
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=SpotSetCreateValue, direction="write"
                ),
                "itemlist_id": itemlist_id,
                "limit": limit,
                "mutation": mutation,
                "restrictions": convert_and_respect_annotation_metadata(
                    object_=restrictions, annotation=SpotSetCreateRestrictions, direction="write"
                ),
                "sha1": sha1,
                "total": total,
                "item_protocol": item_protocol,
                "item_technology": item_technology,
                "item_type": item_type,
                "created_by": created_by,
                "id": id,
                "setid": setid,
                "spot_id": spot_id,
                "time_created": time_created,
                "time_updated": time_updated,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_spot_set_by_id(
        self, id: str, set_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SpotSet]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        set_id : str
            Unique spot set identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpotSet]
            A JSON object containing the spotset
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets/{encode_path_param(set_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpotSet,
                    parse_obj_as(
                        type_=SpotSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_spot_set(
        self,
        id: str,
        set_id: str,
        *,
        delete: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        set_id : str
            Unique spot set identifier

        delete : typing.Optional[bool]
            Request to delete a set. Remove request needs to be synchronized to the device, so it may take some time before the resource is being removed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spots/{encode_path_param(id)}/sets/{encode_path_param(set_id)}",
            method="PUT",
            json={
                "delete": delete,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
