



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bbox import Bbox
    from .bbox_filter import BboxFilter
    from .collection import Collection
    from .collections import Collections
    from .collections_array import CollectionsArray
    from .collections_filter import CollectionsFilter
    from .conf_classes import ConfClasses
    from .datetime import Datetime
    from .datetime_filter import DatetimeFilter
    from .datetime_interval import DatetimeInterval
    from .exception import Exception
    from .extent import Extent
    from .extent_spatial import ExtentSpatial
    from .extent_spatial_crs import ExtentSpatialCrs
    from .extent_temporal import ExtentTemporal
    from .extent_temporal_trs import ExtentTemporalTrs
    from .feature_collection_geo_json import FeatureCollectionGeoJson
    from .feature_collection_geo_json_type import FeatureCollectionGeoJsonType
    from .feature_geo_json import FeatureGeoJson
    from .feature_geo_json_id import FeatureGeoJsonId
    from .feature_geo_json_type import FeatureGeoJsonType
    from .fields import Fields
    from .fields_filter import FieldsFilter
    from .geometry_geo_json import (
        GeometryGeoJson,
        GeometryGeoJson_GeometryCollection,
        GeometryGeoJson_LineString,
        GeometryGeoJson_MultiLineString,
        GeometryGeoJson_MultiPoint,
        GeometryGeoJson_MultiPolygon,
        GeometryGeoJson_Point,
        GeometryGeoJson_Polygon,
    )
    from .geometrycollection_geo_json import GeometrycollectionGeoJson
    from .ids import Ids
    from .ids_filter import IdsFilter
    from .intersects_filter import IntersectsFilter
    from .item import Item
    from .item_assets import ItemAssets
    from .item_assets_value import ItemAssetsValue
    from .item_collection import ItemCollection
    from .item_collection_context import ItemCollectionContext
    from .item_collection_links import ItemCollectionLinks
    from .item_collection_type import ItemCollectionType
    from .item_id import ItemId
    from .item_properties import ItemProperties
    from .item_type import ItemType
    from .landing_page import LandingPage
    from .limit import Limit
    from .limit_filter import LimitFilter
    from .linestring_geo_json import LinestringGeoJson
    from .link import Link
    from .multilinestring_geo_json import MultilinestringGeoJson
    from .multipoint_geo_json import MultipointGeoJson
    from .multipolygon_geo_json import MultipolygonGeoJson
    from .number_matched import NumberMatched
    from .number_returned import NumberReturned
    from .point_geo_json import PointGeoJson
    from .polygon_geo_json import PolygonGeoJson
    from .query import Query
    from .query_filter import QueryFilter
    from .queryable import Queryable
    from .queryable_type import QueryableType
    from .queryables import Queryables
    from .sort_filter import SortFilter
    from .sortable import Sortable
    from .sortable_type import SortableType
    from .sortables import Sortables
    from .sortby import Sortby
    from .sortby_item import SortbyItem
    from .sortby_item_direction import SortbyItemDirection
    from .stac_extensions import StacExtensions
    from .stac_version import StacVersion
    from .time_stamp import TimeStamp
_dynamic_imports: typing.Dict[str, str] = {
    "Bbox": ".bbox",
    "BboxFilter": ".bbox_filter",
    "Collection": ".collection",
    "Collections": ".collections",
    "CollectionsArray": ".collections_array",
    "CollectionsFilter": ".collections_filter",
    "ConfClasses": ".conf_classes",
    "Datetime": ".datetime",
    "DatetimeFilter": ".datetime_filter",
    "DatetimeInterval": ".datetime_interval",
    "Exception": ".exception",
    "Extent": ".extent",
    "ExtentSpatial": ".extent_spatial",
    "ExtentSpatialCrs": ".extent_spatial_crs",
    "ExtentTemporal": ".extent_temporal",
    "ExtentTemporalTrs": ".extent_temporal_trs",
    "FeatureCollectionGeoJson": ".feature_collection_geo_json",
    "FeatureCollectionGeoJsonType": ".feature_collection_geo_json_type",
    "FeatureGeoJson": ".feature_geo_json",
    "FeatureGeoJsonId": ".feature_geo_json_id",
    "FeatureGeoJsonType": ".feature_geo_json_type",
    "Fields": ".fields",
    "FieldsFilter": ".fields_filter",
    "GeometryGeoJson": ".geometry_geo_json",
    "GeometryGeoJson_GeometryCollection": ".geometry_geo_json",
    "GeometryGeoJson_LineString": ".geometry_geo_json",
    "GeometryGeoJson_MultiLineString": ".geometry_geo_json",
    "GeometryGeoJson_MultiPoint": ".geometry_geo_json",
    "GeometryGeoJson_MultiPolygon": ".geometry_geo_json",
    "GeometryGeoJson_Point": ".geometry_geo_json",
    "GeometryGeoJson_Polygon": ".geometry_geo_json",
    "GeometrycollectionGeoJson": ".geometrycollection_geo_json",
    "Ids": ".ids",
    "IdsFilter": ".ids_filter",
    "IntersectsFilter": ".intersects_filter",
    "Item": ".item",
    "ItemAssets": ".item_assets",
    "ItemAssetsValue": ".item_assets_value",
    "ItemCollection": ".item_collection",
    "ItemCollectionContext": ".item_collection_context",
    "ItemCollectionLinks": ".item_collection_links",
    "ItemCollectionType": ".item_collection_type",
    "ItemId": ".item_id",
    "ItemProperties": ".item_properties",
    "ItemType": ".item_type",
    "LandingPage": ".landing_page",
    "Limit": ".limit",
    "LimitFilter": ".limit_filter",
    "LinestringGeoJson": ".linestring_geo_json",
    "Link": ".link",
    "MultilinestringGeoJson": ".multilinestring_geo_json",
    "MultipointGeoJson": ".multipoint_geo_json",
    "MultipolygonGeoJson": ".multipolygon_geo_json",
    "NumberMatched": ".number_matched",
    "NumberReturned": ".number_returned",
    "PointGeoJson": ".point_geo_json",
    "PolygonGeoJson": ".polygon_geo_json",
    "Query": ".query",
    "QueryFilter": ".query_filter",
    "Queryable": ".queryable",
    "QueryableType": ".queryable_type",
    "Queryables": ".queryables",
    "SortFilter": ".sort_filter",
    "Sortable": ".sortable",
    "SortableType": ".sortable_type",
    "Sortables": ".sortables",
    "Sortby": ".sortby",
    "SortbyItem": ".sortby_item",
    "SortbyItemDirection": ".sortby_item_direction",
    "StacExtensions": ".stac_extensions",
    "StacVersion": ".stac_version",
    "TimeStamp": ".time_stamp",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Bbox",
    "BboxFilter",
    "Collection",
    "Collections",
    "CollectionsArray",
    "CollectionsFilter",
    "ConfClasses",
    "Datetime",
    "DatetimeFilter",
    "DatetimeInterval",
    "Exception",
    "Extent",
    "ExtentSpatial",
    "ExtentSpatialCrs",
    "ExtentTemporal",
    "ExtentTemporalTrs",
    "FeatureCollectionGeoJson",
    "FeatureCollectionGeoJsonType",
    "FeatureGeoJson",
    "FeatureGeoJsonId",
    "FeatureGeoJsonType",
    "Fields",
    "FieldsFilter",
    "GeometryGeoJson",
    "GeometryGeoJson_GeometryCollection",
    "GeometryGeoJson_LineString",
    "GeometryGeoJson_MultiLineString",
    "GeometryGeoJson_MultiPoint",
    "GeometryGeoJson_MultiPolygon",
    "GeometryGeoJson_Point",
    "GeometryGeoJson_Polygon",
    "GeometrycollectionGeoJson",
    "Ids",
    "IdsFilter",
    "IntersectsFilter",
    "Item",
    "ItemAssets",
    "ItemAssetsValue",
    "ItemCollection",
    "ItemCollectionContext",
    "ItemCollectionLinks",
    "ItemCollectionType",
    "ItemId",
    "ItemProperties",
    "ItemType",
    "LandingPage",
    "Limit",
    "LimitFilter",
    "LinestringGeoJson",
    "Link",
    "MultilinestringGeoJson",
    "MultipointGeoJson",
    "MultipolygonGeoJson",
    "NumberMatched",
    "NumberReturned",
    "PointGeoJson",
    "PolygonGeoJson",
    "Query",
    "QueryFilter",
    "Queryable",
    "QueryableType",
    "Queryables",
    "SortFilter",
    "Sortable",
    "SortableType",
    "Sortables",
    "Sortby",
    "SortbyItem",
    "SortbyItemDirection",
    "StacExtensions",
    "StacVersion",
    "TimeStamp",
]
