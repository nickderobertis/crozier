

import contextlib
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
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.feature import Feature
from ..types.feature_collection import FeatureCollection
from ..types.feature_collection_iterable import FeatureCollectionIterable
from ..types.statistics import Statistics
from .types.get_feature_request_context import GetFeatureRequestContext
from .types.get_features_by_b_box_request_clustering import GetFeaturesByBBoxRequestClustering
from .types.get_features_by_b_box_request_context import GetFeaturesByBBoxRequestContext
from .types.get_features_by_b_box_request_tweaks import GetFeaturesByBBoxRequestTweaks
from .types.get_features_by_spatial_post_request_context import GetFeaturesBySpatialPostRequestContext
from .types.get_features_by_spatial_request_context import GetFeaturesBySpatialRequestContext
from .types.get_features_by_tile_request_clustering import GetFeaturesByTileRequestClustering
from .types.get_features_by_tile_request_context import GetFeaturesByTileRequestContext
from .types.get_features_by_tile_request_mode import GetFeaturesByTileRequestMode
from .types.get_features_by_tile_request_tweaks import GetFeaturesByTileRequestTweaks
from .types.get_features_by_tile_request_type import GetFeaturesByTileRequestType
from .types.get_features_by_tile_request_viz_sampling import GetFeaturesByTileRequestVizSampling
from .types.get_features_request_context import GetFeaturesRequestContext
from .types.get_statistics_request_context import GetStatisticsRequestContext
from .types.iterate_features_request_context import IterateFeaturesRequestContext
from .types.search_for_features_request_context import SearchForFeaturesRequestContext
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawReadFeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_features(
        self,
        space_id: str,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollection]:
        """
        Returns all the features found for the provided list of IDs. The response is always a FeatureCollection, even if there are no features with the provided IDs.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
              * id=value1,value2
              * id=value1&id=value2


            not required when eraseContent=true is used.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/features",
            method="GET",
            params={
                "id": id,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "force2D": force2d,
                "context": context,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeatureRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Feature]:
        """
        Retrieves the feature with the provided identifier.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeatureRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

            Multiple versions of the same feature can be loaded when the value star '*' is used. Example:

            /features?id=F1,F2&version=*
            or
            /features/F1?version=*

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Feature]
            A feature response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/features/{encode_path_param(feature_id)}",
            method="GET",
            params={
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_statistics(
        self,
        space_id: str,
        *,
        skip_cache: typing.Optional[bool] = None,
        context: typing.Optional[GetStatisticsRequestContext] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Statistics]:
        """
        Returns statistical information about this space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        context : typing.Optional[GetStatisticsRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Statistics]
            Statistical information about a space.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/statistics",
            method="GET",
            params={
                "skipCache": skip_cache,
                "context": context,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Statistics,
                    parse_obj_as(
                        type_=Statistics,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_features_by_b_box(
        self,
        space_id: str,
        *,
        west: typing.Optional[float] = None,
        north: typing.Optional[float] = None,
        east: typing.Optional[float] = None,
        south: typing.Optional[float] = None,
        clip: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        clustering: typing.Optional[GetFeaturesByBBoxRequestClustering] = None,
        clustering_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tweaks: typing.Optional[GetFeaturesByBBoxRequestTweaks] = None,
        tweaks_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesByBBoxRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollection]:
        """
        Return the features which are inside a bounding box stipulated by west, north, east and south parameters.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        west : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the west (left) border of the bounding box.

        north : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the north (top) border of the bounding box.

        east : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the east (right) border of the bounding box.

        south : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the south (bottom) border of the bounding box.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        clustering : typing.Optional[GetFeaturesByBBoxRequestClustering]
            The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
            Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
            Possible values are:

              * "hexbin"

                The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
                Each hexagon has an address being described by the H3 addressing scheme.
                For more information on this topic see: https://eng.uber.com/h3/

              * "quadbin"

                The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
                and count the features in it. This clustering mode works also for very large spaces and
                can be used for getting an overview where data is present in a given space. Furthermore,
                a property filter on one property is applicable.

        clustering_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Some parameters for the chosen clustering algorithm.

            Depending on the chosen clustering algorithm, there could be different mandatory and/or
            optional parameters to specify the behavior of the algorithm.

            ### Clustering-Parameter reference

            NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

            **Clustering-type: "hexbin":**

            There are several parameters needed by the H3 based hexbin algorithm.
            For more information on this topic see: https://eng.uber.com/h3/

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
            | resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
            | relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
            | property    | String  | NO        | A property of the original features for which to calculate statistics |
            | pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
            | singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
            | sampling    | String  | NO        | samplingratio of underlying dataset  |
            |             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

            **Clustering-type: "quadbin":**

            There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
            | noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
            | resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
            | countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
            |             |         |           | real = real feature counts. Best accuracy, but slow.                  |
            |             |         |           |     Not recommended for big result sets                       |
            |             |         |           |                                                                       |
            |             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
            |             |         |           |     Recommended for big result sets                           |
            |             |         |           |                                                                       |
            |             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
            |             |         |           |     If the estimation is low a real count gets applied. Fits to the |
            |             |         |           |     most use cases                                        |
            |             |         |           |                                                                       |
            |             |         |           | bool = test if data exists in tile but does not count features  |
            |             |         |           |     The returned count property set to 1, for non empty tiles |

        tweaks : typing.Optional[GetFeaturesByBBoxRequestTweaks]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
            Possible values are:

              * "sampling"
                Delivery of geometry distributed data-samples.

              * "simplification"
                Delivery of simplified geometries

        tweaks_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

            ### Tweaks-Parameter reference

            **Tweaks-type: "sampling":**

            With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | distribution, geometrysize     |
            | strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

            **Tweaks-type: "simplification":**

            With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
            | strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

            **Tweaks-type: "ensure":**

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
            | samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesByBBoxRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/bbox",
            method="GET",
            params={
                "west": west,
                "north": north,
                "east": east,
                "south": south,
                "clip": clip,
                "limit": limit,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "clustering": clustering,
                "clusteringParams": clustering_params,
                "tweaks": tweaks,
                "tweaksParams": tweaks_params,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    @contextlib.contextmanager
    def get_features_by_tile(
        self,
        space_id: str,
        type: GetFeaturesByTileRequestType,
        tile_id: str,
        *,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        clustering: typing.Optional[GetFeaturesByTileRequestClustering] = None,
        clustering_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tweaks: typing.Optional[GetFeaturesByTileRequestTweaks] = None,
        tweaks_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        margin: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        force2d: typing.Optional[bool] = None,
        mode: typing.Optional[GetFeaturesByTileRequestMode] = None,
        viz_sampling: typing.Optional[GetFeaturesByTileRequestVizSampling] = None,
        context: typing.Optional[GetFeaturesByTileRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        List the features selected by tile type and tile id.

        One of the tile types can be used:
          * quadkey
          * web
          * tms
          * here

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        type : GetFeaturesByTileRequestType
            The type of tile identifier. "quadkey" - Virtual Earth, "web" - Web Mercator, "tms" - OSGEO Tile Map Service, "here" - Here Tile Schema.

        tile_id : str
            The tile identifier can be provided as quadkey (__1__), Web Mercator level,x,y coordinates (__1_1_0__) or OSGEO Tile Map Service level,x,y (__1_1_0__).

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        clustering : typing.Optional[GetFeaturesByTileRequestClustering]
            The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
            Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
            Possible values are:

              * "hexbin"

                The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
                Each hexagon has an address being described by the H3 addressing scheme.
                For more information on this topic see: https://eng.uber.com/h3/

              * "quadbin"

                The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
                and count the features in it. This clustering mode works also for very large spaces and
                can be used for getting an overview where data is present in a given space. Furthermore,
                a property filter on one property is applicable.

        clustering_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Some parameters for the chosen clustering algorithm.

            Depending on the chosen clustering algorithm, there could be different mandatory and/or
            optional parameters to specify the behavior of the algorithm.

            ### Clustering-Parameter reference

            NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

            **Clustering-type: "hexbin":**

            There are several parameters needed by the H3 based hexbin algorithm.
            For more information on this topic see: https://eng.uber.com/h3/

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
            | resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
            | relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
            | property    | String  | NO        | A property of the original features for which to calculate statistics |
            | pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
            | singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
            | sampling    | String  | NO        | samplingratio of underlying dataset  |
            |             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

            **Clustering-type: "quadbin":**

            There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
            | noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
            | resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
            | countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
            |             |         |           | real = real feature counts. Best accuracy, but slow.                  |
            |             |         |           |     Not recommended for big result sets                       |
            |             |         |           |                                                                       |
            |             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
            |             |         |           |     Recommended for big result sets                           |
            |             |         |           |                                                                       |
            |             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
            |             |         |           |     If the estimation is low a real count gets applied. Fits to the |
            |             |         |           |     most use cases                                        |
            |             |         |           |                                                                       |
            |             |         |           | bool = test if data exists in tile but does not count features  |
            |             |         |           |     The returned count property set to 1, for non empty tiles |

        tweaks : typing.Optional[GetFeaturesByTileRequestTweaks]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
            Possible values are:

              * "sampling"
                Delivery of geometry distributed data-samples.

              * "simplification"
                Delivery of simplified geometries

        tweaks_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

            ### Tweaks-Parameter reference

            **Tweaks-type: "sampling":**

            With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | distribution, geometrysize     |
            | strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

            **Tweaks-type: "simplification":**

            With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
            | strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

            **Tweaks-type: "ensure":**

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
            | samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |

        margin : typing.Optional[int]
            Margin in pixels on the respective projected level around the tile. Default is 0.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        mode : typing.Optional[GetFeaturesByTileRequestMode]
            Optimize resultset and geometries for dispaly. mode = [raw|viz]

            Note: when using mode=viz, the value of "limit" parameter will be set to its max value (100000) if not specified otherwise.

        viz_sampling : typing.Optional[GetFeaturesByTileRequestVizSampling]
            Choose sampling strength in case of mode = viz.
            vizSampling = [low|med|high|off] - default: med.

        context : typing.Optional[GetFeaturesByTileRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            A FeatureCollection in GeoJSON or MVT response format. The response format can be selected by using the header "Accept". Possible values for the header "Accept" are: "application/geo+json" and "application/vnd.mapbox-vector-tile". When the header "Accept" is not informed, the default response type GeoJSON is assumed. Appending ".mvt" to the end of the tile address selects automatically the MVT response type.
        """
        with self._client_wrapper.httpx_client.stream(
            f"spaces/{encode_path_param(space_id)}/tile/{encode_path_param(type)}/{encode_path_param(tile_id)}",
            method="GET",
            params={
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "clustering": clustering,
                "clusteringParams": clustering_params,
                "tweaks": tweaks,
                "tweaksParams": tweaks_params,
                "margin": margin,
                "limit": limit,
                "force2D": force2d,
                "mode": mode,
                "vizSampling": viz_sampling,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_features_by_spatial(
        self,
        space_id: str,
        *,
        lat: typing.Optional[float] = None,
        lon: typing.Optional[float] = None,
        ref_space_id: typing.Optional[str] = None,
        ref_feature_id: typing.Optional[str] = None,
        h3index: typing.Optional[str] = None,
        radius: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesBySpatialRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollection]:
        """
        List the features which are inside the specified radius.
        The origin radius point is calculated based either on latitude & longitude or by
        specifying a features geometry. As third option it is possible to use a H3 index
        as input geometry.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        lat : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the center Point.

        lon : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the center Point.

        ref_space_id : typing.Optional[str]
            The space where the feature, referenced by refFeatureId, is stored.
            Required if refFeatureId is used.

        ref_feature_id : typing.Optional[str]
            The unique identifier of a feature in the referenced space.
            The feature's geometry is used as a reference in the spatial search.

        h3index : typing.Optional[str]
            H3 index

        radius : typing.Optional[int]
            Radius in meters which defines the diameter of the search request.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesBySpatialRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/spatial",
            method="GET",
            params={
                "lat": lat,
                "lon": lon,
                "refSpaceId": ref_space_id,
                "refFeatureId": ref_feature_id,
                "h3Index": h3index,
                "radius": radius,
                "limit": limit,
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_features_by_spatial_post(
        self,
        space_id: str,
        *,
        radius: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesBySpatialPostRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollection]:
        """
        List the features which are inside the specified radius.
        The origin point is calculated based on the geometry provided as payload.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        radius : typing.Optional[int]
            Radius in meters which defines the diameter of the search request.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesBySpatialPostRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/spatial",
            method="POST",
            params={
                "radius": radius,
                "limit": limit,
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            json={},
            headers={
                "content-type": "application/geo+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def search_for_features(
        self,
        space_id: str,
        *,
        limit: typing.Optional[int] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[SearchForFeaturesRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollection]:
        """
        Searches for features in the space. The results are unordered and the request does not allow continuation of the search, which is the main difference when compared to the _iterate_ request.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[SearchForFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/search",
            method="GET",
            params={
                "limit": limit,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def iterate_features(
        self,
        space_id: str,
        *,
        limit: typing.Optional[int] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        part: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        skip_cache: typing.Optional[bool] = None,
        handle: typing.Optional[str] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[IterateFeaturesRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureCollectionIterable]:
        """
        Iterates all of the features in the space. The features in the response are ordered so that no feature is returned twice. If there are more features which could be loaded, the response FeatureCollection contains the root attribute _handle_. The value of this attribute can be passed as a query parameter for the following request in order to continue the iteration from the marked position.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Specifies the sort order by a list of properties. Ascending assumed if no sort direction (:asc, :desc) is specified

            Example: ?sort=p.name:asc,p.color:desc

        part : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Requests disjunct parts of iteration results (used with sort). List of two integers "part,total".
            part=1,4 read as first part out of 4, ... until part=4,4 .

            Example: ?part=7,9

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        handle : typing.Optional[str]
            The handle to continue the iteration.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[IterateFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureCollectionIterable]
            A FeatureCollection with handle response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/iterate",
            method="GET",
            params={
                "limit": limit,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "part": ",".join(map(str, part)) if isinstance(part, (list, tuple, set)) else part,
                "skipCache": skip_cache,
                "handle": handle,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollectionIterable,
                    parse_obj_as(
                        type_=FeatureCollectionIterable,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawReadFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_features(
        self,
        space_id: str,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollection]:
        """
        Returns all the features found for the provided list of IDs. The response is always a FeatureCollection, even if there are no features with the provided IDs.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
              * id=value1,value2
              * id=value1&id=value2


            not required when eraseContent=true is used.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/features",
            method="GET",
            params={
                "id": id,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "force2D": force2d,
                "context": context,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeatureRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Feature]:
        """
        Retrieves the feature with the provided identifier.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeatureRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

            Multiple versions of the same feature can be loaded when the value star '*' is used. Example:

            /features?id=F1,F2&version=*
            or
            /features/F1?version=*

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Feature]
            A feature response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/features/{encode_path_param(feature_id)}",
            method="GET",
            params={
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_statistics(
        self,
        space_id: str,
        *,
        skip_cache: typing.Optional[bool] = None,
        context: typing.Optional[GetStatisticsRequestContext] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Statistics]:
        """
        Returns statistical information about this space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        context : typing.Optional[GetStatisticsRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Statistics]
            Statistical information about a space.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/statistics",
            method="GET",
            params={
                "skipCache": skip_cache,
                "context": context,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Statistics,
                    parse_obj_as(
                        type_=Statistics,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_features_by_b_box(
        self,
        space_id: str,
        *,
        west: typing.Optional[float] = None,
        north: typing.Optional[float] = None,
        east: typing.Optional[float] = None,
        south: typing.Optional[float] = None,
        clip: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        clustering: typing.Optional[GetFeaturesByBBoxRequestClustering] = None,
        clustering_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tweaks: typing.Optional[GetFeaturesByBBoxRequestTweaks] = None,
        tweaks_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesByBBoxRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollection]:
        """
        Return the features which are inside a bounding box stipulated by west, north, east and south parameters.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        west : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the west (left) border of the bounding box.

        north : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the north (top) border of the bounding box.

        east : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the east (right) border of the bounding box.

        south : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the south (bottom) border of the bounding box.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        clustering : typing.Optional[GetFeaturesByBBoxRequestClustering]
            The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
            Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
            Possible values are:

              * "hexbin"

                The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
                Each hexagon has an address being described by the H3 addressing scheme.
                For more information on this topic see: https://eng.uber.com/h3/

              * "quadbin"

                The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
                and count the features in it. This clustering mode works also for very large spaces and
                can be used for getting an overview where data is present in a given space. Furthermore,
                a property filter on one property is applicable.

        clustering_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Some parameters for the chosen clustering algorithm.

            Depending on the chosen clustering algorithm, there could be different mandatory and/or
            optional parameters to specify the behavior of the algorithm.

            ### Clustering-Parameter reference

            NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

            **Clustering-type: "hexbin":**

            There are several parameters needed by the H3 based hexbin algorithm.
            For more information on this topic see: https://eng.uber.com/h3/

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
            | resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
            | relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
            | property    | String  | NO        | A property of the original features for which to calculate statistics |
            | pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
            | singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
            | sampling    | String  | NO        | samplingratio of underlying dataset  |
            |             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

            **Clustering-type: "quadbin":**

            There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
            | noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
            | resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
            | countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
            |             |         |           | real = real feature counts. Best accuracy, but slow.                  |
            |             |         |           |     Not recommended for big result sets                       |
            |             |         |           |                                                                       |
            |             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
            |             |         |           |     Recommended for big result sets                           |
            |             |         |           |                                                                       |
            |             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
            |             |         |           |     If the estimation is low a real count gets applied. Fits to the |
            |             |         |           |     most use cases                                        |
            |             |         |           |                                                                       |
            |             |         |           | bool = test if data exists in tile but does not count features  |
            |             |         |           |     The returned count property set to 1, for non empty tiles |

        tweaks : typing.Optional[GetFeaturesByBBoxRequestTweaks]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
            Possible values are:

              * "sampling"
                Delivery of geometry distributed data-samples.

              * "simplification"
                Delivery of simplified geometries

        tweaks_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

            ### Tweaks-Parameter reference

            **Tweaks-type: "sampling":**

            With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | distribution, geometrysize     |
            | strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

            **Tweaks-type: "simplification":**

            With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
            | strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

            **Tweaks-type: "ensure":**

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
            | samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesByBBoxRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/bbox",
            method="GET",
            params={
                "west": west,
                "north": north,
                "east": east,
                "south": south,
                "clip": clip,
                "limit": limit,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "clustering": clustering,
                "clusteringParams": clustering_params,
                "tweaks": tweaks,
                "tweaksParams": tweaks_params,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    @contextlib.asynccontextmanager
    async def get_features_by_tile(
        self,
        space_id: str,
        type: GetFeaturesByTileRequestType,
        tile_id: str,
        *,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        clustering: typing.Optional[GetFeaturesByTileRequestClustering] = None,
        clustering_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tweaks: typing.Optional[GetFeaturesByTileRequestTweaks] = None,
        tweaks_params: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        margin: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        force2d: typing.Optional[bool] = None,
        mode: typing.Optional[GetFeaturesByTileRequestMode] = None,
        viz_sampling: typing.Optional[GetFeaturesByTileRequestVizSampling] = None,
        context: typing.Optional[GetFeaturesByTileRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        List the features selected by tile type and tile id.

        One of the tile types can be used:
          * quadkey
          * web
          * tms
          * here

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        type : GetFeaturesByTileRequestType
            The type of tile identifier. "quadkey" - Virtual Earth, "web" - Web Mercator, "tms" - OSGEO Tile Map Service, "here" - Here Tile Schema.

        tile_id : str
            The tile identifier can be provided as quadkey (__1__), Web Mercator level,x,y coordinates (__1_1_0__) or OSGEO Tile Map Service level,x,y (__1_1_0__).

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        clustering : typing.Optional[GetFeaturesByTileRequestClustering]
            The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
            Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
            Possible values are:

              * "hexbin"

                The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
                Each hexagon has an address being described by the H3 addressing scheme.
                For more information on this topic see: https://eng.uber.com/h3/

              * "quadbin"

                The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
                and count the features in it. This clustering mode works also for very large spaces and
                can be used for getting an overview where data is present in a given space. Furthermore,
                a property filter on one property is applicable.

        clustering_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Some parameters for the chosen clustering algorithm.

            Depending on the chosen clustering algorithm, there could be different mandatory and/or
            optional parameters to specify the behavior of the algorithm.

            ### Clustering-Parameter reference

            NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

            **Clustering-type: "hexbin":**

            There are several parameters needed by the H3 based hexbin algorithm.
            For more information on this topic see: https://eng.uber.com/h3/

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
            | resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
            | relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
            | property    | String  | NO        | A property of the original features for which to calculate statistics |
            | pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
            | singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
            | sampling    | String  | NO        | samplingratio of underlying dataset  |
            |             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

            **Clustering-type: "quadbin":**

            There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
            | noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
            | resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
            | countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
            |             |         |           | real = real feature counts. Best accuracy, but slow.                  |
            |             |         |           |     Not recommended for big result sets                       |
            |             |         |           |                                                                       |
            |             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
            |             |         |           |     Recommended for big result sets                           |
            |             |         |           |                                                                       |
            |             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
            |             |         |           |     If the estimation is low a real count gets applied. Fits to the |
            |             |         |           |     most use cases                                        |
            |             |         |           |                                                                       |
            |             |         |           | bool = test if data exists in tile but does not count features  |
            |             |         |           |     The returned count property set to 1, for non empty tiles |

        tweaks : typing.Optional[GetFeaturesByTileRequestTweaks]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
            Possible values are:

              * "sampling"
                Delivery of geometry distributed data-samples.

              * "simplification"
                Delivery of simplified geometries

        tweaks_params : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

            ### Tweaks-Parameter reference

            **Tweaks-type: "sampling":**

            With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | distribution, geometrysize     |
            | strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

            **Tweaks-type: "simplification":**

            With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
            | strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

            **Tweaks-type: "ensure":**

            | Parameter   | Type    | Mandatory | Meaning                                                               |
            |-------------|---------|-----------|-----------------------------------------------------------------------|
            | defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
            | samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |

        margin : typing.Optional[int]
            Margin in pixels on the respective projected level around the tile. Default is 0.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        mode : typing.Optional[GetFeaturesByTileRequestMode]
            Optimize resultset and geometries for dispaly. mode = [raw|viz]

            Note: when using mode=viz, the value of "limit" parameter will be set to its max value (100000) if not specified otherwise.

        viz_sampling : typing.Optional[GetFeaturesByTileRequestVizSampling]
            Choose sampling strength in case of mode = viz.
            vizSampling = [low|med|high|off] - default: med.

        context : typing.Optional[GetFeaturesByTileRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            A FeatureCollection in GeoJSON or MVT response format. The response format can be selected by using the header "Accept". Possible values for the header "Accept" are: "application/geo+json" and "application/vnd.mapbox-vector-tile". When the header "Accept" is not informed, the default response type GeoJSON is assumed. Appending ".mvt" to the end of the tile address selects automatically the MVT response type.
        """
        async with self._client_wrapper.httpx_client.stream(
            f"spaces/{encode_path_param(space_id)}/tile/{encode_path_param(type)}/{encode_path_param(tile_id)}",
            method="GET",
            params={
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "clustering": clustering,
                "clusteringParams": clustering_params,
                "tweaks": tweaks,
                "tweaksParams": tweaks_params,
                "margin": margin,
                "limit": limit,
                "force2D": force2d,
                "mode": mode,
                "vizSampling": viz_sampling,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Error,
                                parse_obj_as(
                                    type_=Error,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_features_by_spatial(
        self,
        space_id: str,
        *,
        lat: typing.Optional[float] = None,
        lon: typing.Optional[float] = None,
        ref_space_id: typing.Optional[str] = None,
        ref_feature_id: typing.Optional[str] = None,
        h3index: typing.Optional[str] = None,
        radius: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesBySpatialRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollection]:
        """
        List the features which are inside the specified radius.
        The origin radius point is calculated based either on latitude & longitude or by
        specifying a features geometry. As third option it is possible to use a H3 index
        as input geometry.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        lat : typing.Optional[float]
            The latitude in WGS'84 decimal degree (-90 to +90) of the center Point.

        lon : typing.Optional[float]
            The longitude in WGS'84 decimal degree (-180 to +180) of the center Point.

        ref_space_id : typing.Optional[str]
            The space where the feature, referenced by refFeatureId, is stored.
            Required if refFeatureId is used.

        ref_feature_id : typing.Optional[str]
            The unique identifier of a feature in the referenced space.
            The feature's geometry is used as a reference in the spatial search.

        h3index : typing.Optional[str]
            H3 index

        radius : typing.Optional[int]
            Radius in meters which defines the diameter of the search request.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesBySpatialRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/spatial",
            method="GET",
            params={
                "lat": lat,
                "lon": lon,
                "refSpaceId": ref_space_id,
                "refFeatureId": ref_feature_id,
                "h3Index": h3index,
                "radius": radius,
                "limit": limit,
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_features_by_spatial_post(
        self,
        space_id: str,
        *,
        radius: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        clip: typing.Optional[bool] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[GetFeaturesBySpatialPostRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollection]:
        """
        List the features which are inside the specified radius.
        The origin point is calculated based on the geometry provided as payload.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        radius : typing.Optional[int]
            Radius in meters which defines the diameter of the search request.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        clip : typing.Optional[bool]
            If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[GetFeaturesBySpatialPostRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/spatial",
            method="POST",
            params={
                "radius": radius,
                "limit": limit,
                "clip": clip,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            json={},
            headers={
                "content-type": "application/geo+json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def search_for_features(
        self,
        space_id: str,
        *,
        limit: typing.Optional[int] = None,
        params: typing.Optional[typing.Dict[str, typing.Any]] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        skip_cache: typing.Optional[bool] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[SearchForFeaturesRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollection]:
        """
        Searches for features in the space. The results are unordered and the request does not allow continuation of the search, which is the main difference when compared to the _iterate_ request.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

            The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

            Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

            Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

            The format should follow the specification below
              * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


            For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

            While in the following example
              * ?p.property_name_1=value_1,value_2


            The resulting Features list contains all elements having value_1 OR value_2.

            Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
              * ?p.property_name_1>=10
              * ?p.property_name_1=gte=10


            The available operators are:
              - "=" - equals
              - "!=" - not equals
              - "=.null" - is null
              - "!=.null" - is not null
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than
              - "@>" or "=cs=" - Array contains

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[SearchForFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        author : typing.Optional[str]
            Filter the results per author.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollection]
            An array of features response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/search",
            method="GET",
            params={
                "limit": limit,
                "params": params,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "skipCache": skip_cache,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
                "author": author,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollection,
                    parse_obj_as(
                        type_=FeatureCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def iterate_features(
        self,
        space_id: str,
        *,
        limit: typing.Optional[int] = None,
        selection: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        part: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        skip_cache: typing.Optional[bool] = None,
        handle: typing.Optional[str] = None,
        force2d: typing.Optional[bool] = None,
        context: typing.Optional[IterateFeaturesRequestContext] = None,
        version: typing.Optional[str] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureCollectionIterable]:
        """
        Iterates all of the features in the space. The features in the response are ordered so that no feature is returned twice. If there are more features which could be loaded, the response FeatureCollection contains the root attribute _handle_. The value of this attribute can be passed as a query parameter for the following request in order to continue the iteration from the marked position.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        selection : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of properties to be returned in the features result list. Multiple attributes can be
            specified by using comma(,).

            Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
              - !geometry : special value to omit geometries

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Specifies the sort order by a list of properties. Ascending assumed if no sort direction (:asc, :desc) is specified

            Example: ?sort=p.name:asc,p.color:desc

        part : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Requests disjunct parts of iteration results (used with sort). List of two integers "part,total".
            part=1,4 read as first part out of 4, ... until part=4,4 .

            Example: ?part=7,9

        skip_cache : typing.Optional[bool]
            If set to _true_ the response is not returned from cache. Default is _false_.

        handle : typing.Optional[str]
            The handle to continue the iteration.

        force2d : typing.Optional[bool]
            If set to _true_ the features in the response have only X's and Y's as coordinates.

        context : typing.Optional[IterateFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version : typing.Optional[str]
            The query parameter used to specify the version of a feature or feature collection to be loaded.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureCollectionIterable]
            A FeatureCollection with handle response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}/iterate",
            method="GET",
            params={
                "limit": limit,
                "selection": ",".join(map(str, selection)) if isinstance(selection, (list, tuple, set)) else selection,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "part": ",".join(map(str, part)) if isinstance(part, (list, tuple, set)) else part,
                "skipCache": skip_cache,
                "handle": handle,
                "force2D": force2d,
                "context": context,
                "version": version,
                "versionRef": version_ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureCollectionIterable,
                    parse_obj_as(
                        type_=FeatureCollectionIterable,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
