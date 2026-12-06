

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.feature_collection_geo_json import FeatureCollectionGeoJson
from ..types.feature_geo_json import FeatureGeoJson
from .raw_client import AsyncRawDataClient, RawDataClient
from .types.get_features_request_filter_lang import GetFeaturesRequestFilterLang


class DataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDataClient
        """
        return self._raw_client

    def get_features(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        bbox: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        datetime: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        filter_lang: typing.Optional[GetFeaturesRequestFilterLang] = None,
        sortby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        crs: typing.Optional[str] = None,
        bbox_crs: typing.Optional[str] = None,
        other_parameters: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FeatureCollectionGeoJson:
        """
        Fetch features of the feature collection with id `collectionId`.

        Every feature in a dataset belongs to a collection. A dataset may
        consist of multiple feature collections. A feature collection is often a
        collection of features of a similar type, based on a common schema.

        Use content negotiation to request HTML or GeoJSON.

        Parameters
        ----------
        collection_id : str
            local identifier of a collection

        limit : typing.Optional[int]
            The optional limit parameter limits the number of items that are presented in the response document.

            Only items are counted that are on the first level of the collection in the response document.
            Nested objects contained within the explicitly requested items shall not be counted.

            Minimum = 1. Maximum = 10000. Default = 10.

        bbox : typing.Optional[typing.Union[float, typing.Sequence[float]]]
            Only features that have a geometry that intersects the bounding box are selected.
            The bounding box is provided as four or six numbers, depending on whether the
            coordinate reference system includes a vertical axis (height or depth):

            * Lower left corner, coordinate axis 1
            * Lower left corner, coordinate axis 2
            * Minimum value, coordinate axis 3 (optional)
            * Upper right corner, coordinate axis 1
            * Upper right corner, coordinate axis 2
            * Maximum value, coordinate axis 3 (optional)

            The coordinate reference system of the values is WGS 84 longitude/latitude
            (http://www.opengis.net/def/crs/OGC/1.3/CRS84) unless a different coordinate
            reference system is specified in the parameter `bbox-crs`.

            For WGS 84 longitude/latitude the values are in most cases the sequence of
            minimum longitude, minimum latitude, maximum longitude and maximum latitude.
            However, in cases where the box spans the antimeridian the first value
            (west-most box edge) is larger than the third value (east-most box edge).

            If the vertical axis is included, the third and the sixth number are
            the bottom and the top of the 3-dimensional bounding box.

            If a feature has multiple spatial geometry properties, it is the decision of the
            server whether only a single spatial geometry property is used to determine
            the extent or all relevant geometries.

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

        filter : typing.Optional[str]
            Defines a filter that will be applied on items, only items matching the filter will be returned

        filter_lang : typing.Optional[GetFeaturesRequestFilterLang]
            Filter encoding used in the filter parameter

        sortby : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        crs : typing.Optional[str]

        bbox_crs : typing.Optional[str]

        other_parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureCollectionGeoJson
            The response is a document consisting of features in the collection.
            The features included in the response are determined by the server
            based on the query parameters of the request. To support access to
            larger collections without overloading the client, the API supports
            paged access with links to the next page, if more features are selected
            that the page size.

            The `bbox` and `datetime` parameter can be used to select only a
            subset of the features in the collection (the features that are in the
            bounding box or time interval). The `bbox` parameter matches all features
            in the collection that are not associated with a location, too. The
            `datetime` parameter matches all features in the collection that are
            not associated with a time stamp or interval, too.

            The `limit` parameter may be used to control the subset of the
            selected features that should be returned in the response, the page size.
            Each page may include information about the number of selected and
            returned features (`numberMatched` and `numberReturned`) as well as
            links to support paging (link relation `next`).

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data.get_features(
            collection_id="collectionId",
        )
        """
        _response = self._raw_client.get_features(
            collection_id,
            limit=limit,
            bbox=bbox,
            datetime=datetime,
            filter=filter,
            filter_lang=filter_lang,
            sortby=sortby,
            crs=crs,
            bbox_crs=bbox_crs,
            other_parameters=other_parameters,
            request_options=request_options,
        )
        return _response.data

    def get_feature(
        self,
        collection_id: str,
        feature_id: str,
        *,
        crs: typing.Optional[str] = None,
        other_parameters: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FeatureGeoJson:
        """
        Fetch the feature with id `featureId` in the feature collection
        with id `collectionId`.

        Use content negotiation to request HTML or GeoJSON.

        Parameters
        ----------
        collection_id : str
            local identifier of a collection

        feature_id : str
            local identifier of a feature

        crs : typing.Optional[str]

        other_parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureGeoJson
            fetch the feature with id `featureId` in the feature collection
            with id `collectionId`

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data.get_feature(
            collection_id="collectionId",
            feature_id="featureId",
        )
        """
        _response = self._raw_client.get_feature(
            collection_id, feature_id, crs=crs, other_parameters=other_parameters, request_options=request_options
        )
        return _response.data


class AsyncDataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDataClient
        """
        return self._raw_client

    async def get_features(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        bbox: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        datetime: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        filter_lang: typing.Optional[GetFeaturesRequestFilterLang] = None,
        sortby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        crs: typing.Optional[str] = None,
        bbox_crs: typing.Optional[str] = None,
        other_parameters: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FeatureCollectionGeoJson:
        """
        Fetch features of the feature collection with id `collectionId`.

        Every feature in a dataset belongs to a collection. A dataset may
        consist of multiple feature collections. A feature collection is often a
        collection of features of a similar type, based on a common schema.

        Use content negotiation to request HTML or GeoJSON.

        Parameters
        ----------
        collection_id : str
            local identifier of a collection

        limit : typing.Optional[int]
            The optional limit parameter limits the number of items that are presented in the response document.

            Only items are counted that are on the first level of the collection in the response document.
            Nested objects contained within the explicitly requested items shall not be counted.

            Minimum = 1. Maximum = 10000. Default = 10.

        bbox : typing.Optional[typing.Union[float, typing.Sequence[float]]]
            Only features that have a geometry that intersects the bounding box are selected.
            The bounding box is provided as four or six numbers, depending on whether the
            coordinate reference system includes a vertical axis (height or depth):

            * Lower left corner, coordinate axis 1
            * Lower left corner, coordinate axis 2
            * Minimum value, coordinate axis 3 (optional)
            * Upper right corner, coordinate axis 1
            * Upper right corner, coordinate axis 2
            * Maximum value, coordinate axis 3 (optional)

            The coordinate reference system of the values is WGS 84 longitude/latitude
            (http://www.opengis.net/def/crs/OGC/1.3/CRS84) unless a different coordinate
            reference system is specified in the parameter `bbox-crs`.

            For WGS 84 longitude/latitude the values are in most cases the sequence of
            minimum longitude, minimum latitude, maximum longitude and maximum latitude.
            However, in cases where the box spans the antimeridian the first value
            (west-most box edge) is larger than the third value (east-most box edge).

            If the vertical axis is included, the third and the sixth number are
            the bottom and the top of the 3-dimensional bounding box.

            If a feature has multiple spatial geometry properties, it is the decision of the
            server whether only a single spatial geometry property is used to determine
            the extent or all relevant geometries.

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

        filter : typing.Optional[str]
            Defines a filter that will be applied on items, only items matching the filter will be returned

        filter_lang : typing.Optional[GetFeaturesRequestFilterLang]
            Filter encoding used in the filter parameter

        sortby : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        crs : typing.Optional[str]

        bbox_crs : typing.Optional[str]

        other_parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureCollectionGeoJson
            The response is a document consisting of features in the collection.
            The features included in the response are determined by the server
            based on the query parameters of the request. To support access to
            larger collections without overloading the client, the API supports
            paged access with links to the next page, if more features are selected
            that the page size.

            The `bbox` and `datetime` parameter can be used to select only a
            subset of the features in the collection (the features that are in the
            bounding box or time interval). The `bbox` parameter matches all features
            in the collection that are not associated with a location, too. The
            `datetime` parameter matches all features in the collection that are
            not associated with a time stamp or interval, too.

            The `limit` parameter may be used to control the subset of the
            selected features that should be returned in the response, the page size.
            Each page may include information about the number of selected and
            returned features (`numberMatched` and `numberReturned`) as well as
            links to support paging (link relation `next`).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data.get_features(
                collection_id="collectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_features(
            collection_id,
            limit=limit,
            bbox=bbox,
            datetime=datetime,
            filter=filter,
            filter_lang=filter_lang,
            sortby=sortby,
            crs=crs,
            bbox_crs=bbox_crs,
            other_parameters=other_parameters,
            request_options=request_options,
        )
        return _response.data

    async def get_feature(
        self,
        collection_id: str,
        feature_id: str,
        *,
        crs: typing.Optional[str] = None,
        other_parameters: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FeatureGeoJson:
        """
        Fetch the feature with id `featureId` in the feature collection
        with id `collectionId`.

        Use content negotiation to request HTML or GeoJSON.

        Parameters
        ----------
        collection_id : str
            local identifier of a collection

        feature_id : str
            local identifier of a feature

        crs : typing.Optional[str]

        other_parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeatureGeoJson
            fetch the feature with id `featureId` in the feature collection
            with id `collectionId`

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data.get_feature(
                collection_id="collectionId",
                feature_id="featureId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_feature(
            collection_id, feature_id, crs=crs, other_parameters=other_parameters, request_options=request_options
        )
        return _response.data
