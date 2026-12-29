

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
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.location import Location
from ..types.ref_device import RefDevice
from ..types.thing_response import ThingResponse
from .types.get_things_id_request_distinct import GetThingsIdRequestDistinct
from .types.get_things_id_request_op import GetThingsIdRequestOp
from .types.get_things_id_request_options import GetThingsIdRequestOptions
from .types.get_things_id_request_timerel import GetThingsIdRequestTimerel
from .types.get_things_id_request_timeunit import GetThingsIdRequestTimeunit
from .types.get_things_request_op import GetThingsRequestOp
from .types.get_things_response import GetThingsResponse
from .types.get_things_values_request_distinct import GetThingsValuesRequestDistinct
from .types.get_things_values_request_op import GetThingsValuesRequestOp
from .types.get_things_values_request_options import GetThingsValuesRequestOptions
from .types.get_things_values_request_timerel import GetThingsValuesRequestTimerel
from .types.get_things_values_request_timeunit import GetThingsValuesRequestTimeunit
from .types.get_things_values_response import GetThingsValuesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawThingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def query_things(
        self,
        *,
        id: typing.Optional[str] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        subtype: typing.Optional[str] = None,
        tags: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        export: typing.Optional[bool] = None,
        op: typing.Optional[GetThingsRequestOp] = None,
        v_field: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetThingsResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        subtype : typing.Optional[str]

        tags : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        export : typing.Optional[bool]

        op : typing.Optional[GetThingsRequestOp]
            Operator used for numeric field filters such as `v[level]=50`.

        v_field : typing.Optional[float]
            Numeric field filter. Replace `field` with the value field name to filter on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetThingsResponse]
            Things returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "things",
            method="GET",
            params={
                "id": id,
                "type": type,
                "subtype": subtype,
                "tags": tags,
                "refdevice": refdevice,
                "limit": limit,
                "offset": offset,
                "export": export,
                "op": op,
                "v[field]": v_field,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetThingsResponse,
                    parse_obj_as(
                        type_=GetThingsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def create_thing_or_seed_things_from_file(
        self,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "things",
            method="POST",
            json={
                "id": id,
                "type": type,
                "subType": sub_type,
                "name": name,
                "alternativeName": alternative_name,
                "description": description,
                "location": convert_and_respect_annotation_metadata(
                    object_=location, annotation=Location, direction="write"
                ),
                "area": area,
                "refDevices": convert_and_respect_annotation_metadata(
                    object_=ref_devices, annotation=typing.Sequence[RefDevice], direction="write"
                ),
                "tags": tags,
                "tenant": tenant,
                "observedAt": observed_at,
                "validURN": valid_urn,
            },
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def get_thing_by_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsIdRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsIdRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsIdRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsIdRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsIdRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThingResponse]:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsIdRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsIdRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsIdRequestTimeunit]

        distinct : typing.Optional[GetThingsIdRequestDistinct]

        latest : typing.Optional[bool]

        options : typing.Optional[GetThingsIdRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThingResponse]
            Thing returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id_path_param)}",
            method="GET",
            params={
                "id": id,
                "urn": urn,
                "refdevice": refdevice,
                "n": n,
                "limit": limit,
                "offset": offset,
                "timerel": timerel,
                "timeat": serialize_datetime(timeat) if timeat is not None else None,
                "endtimeat": serialize_datetime(endtimeat) if endtimeat is not None else None,
                "value": value,
                "v": v,
                "op": op,
                "vb": vb,
                "timeunit": timeunit,
                "distinct": distinct,
                "latest": latest,
                "options": options,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThingResponse,
                    parse_obj_as(
                        type_=ThingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def update_thing(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "type": type,
                "subType": sub_type,
                "name": name,
                "alternativeName": alternative_name,
                "description": description,
                "location": convert_and_respect_annotation_metadata(
                    object_=location, annotation=Location, direction="write"
                ),
                "area": area,
                "refDevices": convert_and_respect_annotation_metadata(
                    object_=ref_devices, annotation=typing.Sequence[RefDevice], direction="write"
                ),
                "tags": tags,
                "tenant": tenant,
                "observedAt": observed_at,
                "validURN": valid_urn,
            },
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def delete_thing(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def patch_thing(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def query_thing_values(
        self,
        *,
        id: typing.Optional[str] = None,
        thingid: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsValuesRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsValuesRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsValuesRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsValuesRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsValuesRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetThingsValuesResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        thingid : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsValuesRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsValuesRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsValuesRequestTimeunit]

        distinct : typing.Optional[GetThingsValuesRequestDistinct]

        latest : typing.Optional[bool]
            Requires `thingid`; cannot be combined with `distinct` or `timeunit`.

        options : typing.Optional[GetThingsValuesRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetThingsValuesResponse]
            Values returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "things/values",
            method="GET",
            params={
                "id": id,
                "thingid": thingid,
                "urn": urn,
                "refdevice": refdevice,
                "n": n,
                "limit": limit,
                "offset": offset,
                "timerel": timerel,
                "timeat": serialize_datetime(timeat) if timeat is not None else None,
                "endtimeat": serialize_datetime(endtimeat) if endtimeat is not None else None,
                "value": value,
                "v": v,
                "op": op,
                "vb": vb,
                "timeunit": timeunit,
                "distinct": distinct,
                "latest": latest,
                "options": options,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetThingsValuesResponse,
                    parse_obj_as(
                        type_=GetThingsValuesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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


class AsyncRawThingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def query_things(
        self,
        *,
        id: typing.Optional[str] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        subtype: typing.Optional[str] = None,
        tags: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        export: typing.Optional[bool] = None,
        op: typing.Optional[GetThingsRequestOp] = None,
        v_field: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetThingsResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        subtype : typing.Optional[str]

        tags : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        export : typing.Optional[bool]

        op : typing.Optional[GetThingsRequestOp]
            Operator used for numeric field filters such as `v[level]=50`.

        v_field : typing.Optional[float]
            Numeric field filter. Replace `field` with the value field name to filter on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetThingsResponse]
            Things returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "things",
            method="GET",
            params={
                "id": id,
                "type": type,
                "subtype": subtype,
                "tags": tags,
                "refdevice": refdevice,
                "limit": limit,
                "offset": offset,
                "export": export,
                "op": op,
                "v[field]": v_field,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetThingsResponse,
                    parse_obj_as(
                        type_=GetThingsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def create_thing_or_seed_things_from_file(
        self,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "things",
            method="POST",
            json={
                "id": id,
                "type": type,
                "subType": sub_type,
                "name": name,
                "alternativeName": alternative_name,
                "description": description,
                "location": convert_and_respect_annotation_metadata(
                    object_=location, annotation=Location, direction="write"
                ),
                "area": area,
                "refDevices": convert_and_respect_annotation_metadata(
                    object_=ref_devices, annotation=typing.Sequence[RefDevice], direction="write"
                ),
                "tags": tags,
                "tenant": tenant,
                "observedAt": observed_at,
                "validURN": valid_urn,
            },
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def get_thing_by_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsIdRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsIdRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsIdRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsIdRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsIdRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThingResponse]:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsIdRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsIdRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsIdRequestTimeunit]

        distinct : typing.Optional[GetThingsIdRequestDistinct]

        latest : typing.Optional[bool]

        options : typing.Optional[GetThingsIdRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThingResponse]
            Thing returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id_path_param)}",
            method="GET",
            params={
                "id": id,
                "urn": urn,
                "refdevice": refdevice,
                "n": n,
                "limit": limit,
                "offset": offset,
                "timerel": timerel,
                "timeat": serialize_datetime(timeat) if timeat is not None else None,
                "endtimeat": serialize_datetime(endtimeat) if endtimeat is not None else None,
                "value": value,
                "v": v,
                "op": op,
                "vb": vb,
                "timeunit": timeunit,
                "distinct": distinct,
                "latest": latest,
                "options": options,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThingResponse,
                    parse_obj_as(
                        type_=ThingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def update_thing(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "type": type,
                "subType": sub_type,
                "name": name,
                "alternativeName": alternative_name,
                "description": description,
                "location": convert_and_respect_annotation_metadata(
                    object_=location, annotation=Location, direction="write"
                ),
                "area": area,
                "refDevices": convert_and_respect_annotation_metadata(
                    object_=ref_devices, annotation=typing.Sequence[RefDevice], direction="write"
                ),
                "tags": tags,
                "tenant": tenant,
                "observedAt": observed_at,
                "validURN": valid_urn,
            },
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def delete_thing(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def patch_thing(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"things/{encode_path_param(id)}",
            method="PATCH",
            json=request,
            headers={
                "content-type": "application/vnd.api+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def query_thing_values(
        self,
        *,
        id: typing.Optional[str] = None,
        thingid: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsValuesRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsValuesRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsValuesRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsValuesRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsValuesRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetThingsValuesResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        thingid : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsValuesRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsValuesRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsValuesRequestTimeunit]

        distinct : typing.Optional[GetThingsValuesRequestDistinct]

        latest : typing.Optional[bool]
            Requires `thingid`; cannot be combined with `distinct` or `timeunit`.

        options : typing.Optional[GetThingsValuesRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetThingsValuesResponse]
            Values returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "things/values",
            method="GET",
            params={
                "id": id,
                "thingid": thingid,
                "urn": urn,
                "refdevice": refdevice,
                "n": n,
                "limit": limit,
                "offset": offset,
                "timerel": timerel,
                "timeat": serialize_datetime(timeat) if timeat is not None else None,
                "endtimeat": serialize_datetime(endtimeat) if endtimeat is not None else None,
                "value": value,
                "v": v,
                "op": op,
                "vb": vb,
                "timeunit": timeunit,
                "distinct": distinct,
                "latest": latest,
                "options": options,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetThingsValuesResponse,
                    parse_obj_as(
                        type_=GetThingsValuesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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
