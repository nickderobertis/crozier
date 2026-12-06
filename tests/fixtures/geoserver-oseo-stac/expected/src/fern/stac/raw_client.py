

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.bbox import Bbox
from ..types.collections_array import CollectionsArray
from ..types.datetime_interval import DatetimeInterval
from ..types.fields import Fields
from ..types.geometry_geo_json import GeometryGeoJson
from ..types.ids import Ids
from ..types.item_collection import ItemCollection
from ..types.limit import Limit
from ..types.query import Query
from ..types.sortby import Sortby
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawStacClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_search_stac(
        self,
        *,
        bbox: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        datetime: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        collections: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sortby: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ItemCollection]:
        """
        Retrieve Items matching filters. Intended as a shorthand API for simple
        queries.

        Parameters
        ----------
        bbox : typing.Optional[typing.Union[float, typing.Sequence[float]]]
            Only features that have a geometry that intersects the bounding box are selected.
            The bounding box is provided as four or six numbers, depending on
            whether the coordinate reference system includes a vertical axis (height
            or depth):

            * Lower left corner, coordinate axis 1
            * Lower left corner, coordinate axis 2
            * Minimum value, coordinate axis 3 (optional)
            * Upper right corner, coordinate axis 1
            * Upper right corner, coordinate axis 2
            * Maximum value, coordinate axis 3 (optional)

            The coordinate reference system of the values is WGS 84
            longitude/latitude (http://www.opengis.net/def/crs/OGC/1.3/CRS84).

            For WGS 84 longitude/latitude the values are in most cases the sequence
            of minimum longitude, minimum latitude, maximum longitude and maximum
            latitude. However, in cases where the box spans the antimeridian the
            first value (west-most box edge) is larger than the third value
            (east-most box edge).

            If the vertical axis is included, the third and the sixth number are
            the bottom and the top of the 3-dimensional bounding box.

            If a feature has multiple spatial geometry properties, it is the
            decision of the server whether only a single spatial geometry property
            is used to determine the extent or all relevant geometries.

            Example: The bounding box of the New Zealand Exclusive Economic Zone in
            WGS 84 (from 160.6°E to 170°W and from 55.95°S to 25.89°S) would be
            represented in JSON as `[160.6, -55.95, -170, -25.89]` and in a query as
            `bbox=160.6,-55.95,-170,-25.89`.

        datetime : typing.Optional[str]
            Either a date-time or an interval, open or closed. Date and time expressions
            adhere to RFC 3339. Open intervals are expressed using double-dots.

            Examples:

            * A date-time: "2018-02-12T23:20:50Z"
            * A closed interval: "2018-02-12T00:00:00Z/2018-03-18T12:31:12Z"
            * Open intervals: "2018-02-12T00:00:00Z/.." or "../2018-03-18T12:31:12Z"

            Only features that have a temporal property that intersects the value of
            `datetime` are selected.

            If a feature has multiple temporal properties, it is the decision of the
            server whether only a single temporal property is used to determine
            the extent or all relevant temporal properties.

        limit : typing.Optional[int]
            The optional limit parameter limits the number of items that are presented in the response document.

            Only items are counted that are on the first level of the collection in the response document.
            Nested objects contained within the explicitly requested items shall not be counted.

            Minimum = 1. Maximum = 10000. Default = 10.

        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Array of Item ids to return. All other filter parameters that further
            restrict the number of search results are ignored

        collections : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Array of Collection IDs to include in the search for items.
            Only Items in one of the provided Collections will be searched

        sortby : typing.Optional[str]
            An array of property names, prefixed by either "+" for ascending or
            "-" for descending. If no prefix is provided, "+" is assumed.

        fields : typing.Optional[str]
            Determines the shape of the features in the response

        query : typing.Optional[str]
            query for properties in items. Use the JSON form of the queryFilter in POST.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ItemCollection]
            A feature collection.
        """
        _response = self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "bbox": ",".join(map(str, bbox)) if isinstance(bbox, (list, tuple, set)) else bbox,
                "datetime": datetime,
                "limit": limit,
                "ids": ",".join(map(str, ids)) if isinstance(ids, (list, tuple, set)) else ids,
                "collections": ",".join(map(str, collections))
                if isinstance(collections, (list, tuple, set))
                else collections,
                "sortby": sortby,
                "fields": fields,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ItemCollection,
                    parse_obj_as(
                        type_=ItemCollection,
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

    def post_search_stac(
        self,
        *,
        bbox: typing.Optional[Bbox] = OMIT,
        datetime: typing.Optional[DatetimeInterval] = OMIT,
        intersects: typing.Optional[GeometryGeoJson] = OMIT,
        collections: typing.Optional[CollectionsArray] = OMIT,
        ids: typing.Optional[Ids] = OMIT,
        limit: typing.Optional[Limit] = OMIT,
        sortby: typing.Optional[Sortby] = OMIT,
        fields: typing.Optional[Fields] = OMIT,
        query: typing.Optional[Query] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ItemCollection]:
        """
        retrieve items matching filters. Intended as the standard, full-featured
        query API.

        This method is mandatory to implement if `GET /search` is implemented.
        If this endpoint is implemented on a server, it is required to add a
        link referring to this endpoint with `rel` set to `search` and `method`
        set to `POST` to the `links` array in `GET /`.

        Parameters
        ----------
        bbox : typing.Optional[Bbox]

        datetime : typing.Optional[DatetimeInterval]

        intersects : typing.Optional[GeometryGeoJson]

        collections : typing.Optional[CollectionsArray]

        ids : typing.Optional[Ids]

        limit : typing.Optional[Limit]

        sortby : typing.Optional[Sortby]

        fields : typing.Optional[Fields]

        query : typing.Optional[Query]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ItemCollection]
            A feature collection.
        """
        _response = self._client_wrapper.httpx_client.request(
            "search",
            method="POST",
            json={
                "bbox": bbox,
                "datetime": datetime,
                "intersects": convert_and_respect_annotation_metadata(
                    object_=intersects, annotation=GeometryGeoJson, direction="write"
                ),
                "collections": collections,
                "ids": ids,
                "limit": limit,
                "sortby": convert_and_respect_annotation_metadata(object_=sortby, annotation=Sortby, direction="write"),
                "fields": convert_and_respect_annotation_metadata(object_=fields, annotation=Fields, direction="write"),
                "query": query,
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
                    ItemCollection,
                    parse_obj_as(
                        type_=ItemCollection,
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


class AsyncRawStacClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_search_stac(
        self,
        *,
        bbox: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        datetime: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        collections: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sortby: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ItemCollection]:
        """
        Retrieve Items matching filters. Intended as a shorthand API for simple
        queries.

        Parameters
        ----------
        bbox : typing.Optional[typing.Union[float, typing.Sequence[float]]]
            Only features that have a geometry that intersects the bounding box are selected.
            The bounding box is provided as four or six numbers, depending on
            whether the coordinate reference system includes a vertical axis (height
            or depth):

            * Lower left corner, coordinate axis 1
            * Lower left corner, coordinate axis 2
            * Minimum value, coordinate axis 3 (optional)
            * Upper right corner, coordinate axis 1
            * Upper right corner, coordinate axis 2
            * Maximum value, coordinate axis 3 (optional)

            The coordinate reference system of the values is WGS 84
            longitude/latitude (http://www.opengis.net/def/crs/OGC/1.3/CRS84).

            For WGS 84 longitude/latitude the values are in most cases the sequence
            of minimum longitude, minimum latitude, maximum longitude and maximum
            latitude. However, in cases where the box spans the antimeridian the
            first value (west-most box edge) is larger than the third value
            (east-most box edge).

            If the vertical axis is included, the third and the sixth number are
            the bottom and the top of the 3-dimensional bounding box.

            If a feature has multiple spatial geometry properties, it is the
            decision of the server whether only a single spatial geometry property
            is used to determine the extent or all relevant geometries.

            Example: The bounding box of the New Zealand Exclusive Economic Zone in
            WGS 84 (from 160.6°E to 170°W and from 55.95°S to 25.89°S) would be
            represented in JSON as `[160.6, -55.95, -170, -25.89]` and in a query as
            `bbox=160.6,-55.95,-170,-25.89`.

        datetime : typing.Optional[str]
            Either a date-time or an interval, open or closed. Date and time expressions
            adhere to RFC 3339. Open intervals are expressed using double-dots.

            Examples:

            * A date-time: "2018-02-12T23:20:50Z"
            * A closed interval: "2018-02-12T00:00:00Z/2018-03-18T12:31:12Z"
            * Open intervals: "2018-02-12T00:00:00Z/.." or "../2018-03-18T12:31:12Z"

            Only features that have a temporal property that intersects the value of
            `datetime` are selected.

            If a feature has multiple temporal properties, it is the decision of the
            server whether only a single temporal property is used to determine
            the extent or all relevant temporal properties.

        limit : typing.Optional[int]
            The optional limit parameter limits the number of items that are presented in the response document.

            Only items are counted that are on the first level of the collection in the response document.
            Nested objects contained within the explicitly requested items shall not be counted.

            Minimum = 1. Maximum = 10000. Default = 10.

        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Array of Item ids to return. All other filter parameters that further
            restrict the number of search results are ignored

        collections : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Array of Collection IDs to include in the search for items.
            Only Items in one of the provided Collections will be searched

        sortby : typing.Optional[str]
            An array of property names, prefixed by either "+" for ascending or
            "-" for descending. If no prefix is provided, "+" is assumed.

        fields : typing.Optional[str]
            Determines the shape of the features in the response

        query : typing.Optional[str]
            query for properties in items. Use the JSON form of the queryFilter in POST.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ItemCollection]
            A feature collection.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "bbox": ",".join(map(str, bbox)) if isinstance(bbox, (list, tuple, set)) else bbox,
                "datetime": datetime,
                "limit": limit,
                "ids": ",".join(map(str, ids)) if isinstance(ids, (list, tuple, set)) else ids,
                "collections": ",".join(map(str, collections))
                if isinstance(collections, (list, tuple, set))
                else collections,
                "sortby": sortby,
                "fields": fields,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ItemCollection,
                    parse_obj_as(
                        type_=ItemCollection,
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

    async def post_search_stac(
        self,
        *,
        bbox: typing.Optional[Bbox] = OMIT,
        datetime: typing.Optional[DatetimeInterval] = OMIT,
        intersects: typing.Optional[GeometryGeoJson] = OMIT,
        collections: typing.Optional[CollectionsArray] = OMIT,
        ids: typing.Optional[Ids] = OMIT,
        limit: typing.Optional[Limit] = OMIT,
        sortby: typing.Optional[Sortby] = OMIT,
        fields: typing.Optional[Fields] = OMIT,
        query: typing.Optional[Query] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ItemCollection]:
        """
        retrieve items matching filters. Intended as the standard, full-featured
        query API.

        This method is mandatory to implement if `GET /search` is implemented.
        If this endpoint is implemented on a server, it is required to add a
        link referring to this endpoint with `rel` set to `search` and `method`
        set to `POST` to the `links` array in `GET /`.

        Parameters
        ----------
        bbox : typing.Optional[Bbox]

        datetime : typing.Optional[DatetimeInterval]

        intersects : typing.Optional[GeometryGeoJson]

        collections : typing.Optional[CollectionsArray]

        ids : typing.Optional[Ids]

        limit : typing.Optional[Limit]

        sortby : typing.Optional[Sortby]

        fields : typing.Optional[Fields]

        query : typing.Optional[Query]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ItemCollection]
            A feature collection.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "search",
            method="POST",
            json={
                "bbox": bbox,
                "datetime": datetime,
                "intersects": convert_and_respect_annotation_metadata(
                    object_=intersects, annotation=GeometryGeoJson, direction="write"
                ),
                "collections": collections,
                "ids": ids,
                "limit": limit,
                "sortby": convert_and_respect_annotation_metadata(object_=sortby, annotation=Sortby, direction="write"),
                "fields": convert_and_respect_annotation_metadata(object_=fields, annotation=Fields, direction="write"),
                "query": query,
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
                    ItemCollection,
                    parse_obj_as(
                        type_=ItemCollection,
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
