



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .alert import Alert
    from .alert_category import AlertCategory
    from .alert_certainty import AlertCertainty
    from .alert_collection import AlertCollection
    from .alert_collection_geo_json import AlertCollectionGeoJson
    from .alert_collection_geo_json_features_item import AlertCollectionGeoJsonFeaturesItem
    from .alert_collection_json_ld import AlertCollectionJsonLd
    from .alert_geo_json import AlertGeoJson
    from .alert_geocode import AlertGeocode
    from .alert_id import AlertId
    from .alert_json_ld import AlertJsonLd
    from .alert_message_type import AlertMessageType
    from .alert_references_item import AlertReferencesItem
    from .alert_response import AlertResponse
    from .alert_severity import AlertSeverity
    from .alert_status import AlertStatus
    from .alert_urgency import AlertUrgency
    from .alerts_active_count import AlertsActiveCount
    from .alerts_types import AlertsTypes
    from .area_code import AreaCode
    from .atsu_identifier import AtsuIdentifier
    from .center_weather_advisory import CenterWeatherAdvisory
    from .center_weather_advisory_collection_geo_json import CenterWeatherAdvisoryCollectionGeoJson
    from .center_weather_advisory_collection_geo_json_features_item import (
        CenterWeatherAdvisoryCollectionGeoJsonFeaturesItem,
    )
    from .center_weather_advisory_geo_json import CenterWeatherAdvisoryGeoJson
    from .center_weather_service_unit_json_ld import CenterWeatherServiceUnitJsonLd
    from .date import Date
    from .geo_json_bounding_box import GeoJsonBoundingBox
    from .geo_json_coordinate import GeoJsonCoordinate
    from .geo_json_feature import GeoJsonFeature
    from .geo_json_feature_collection import GeoJsonFeatureCollection
    from .geo_json_feature_collection_type import GeoJsonFeatureCollectionType
    from .geo_json_feature_type import GeoJsonFeatureType
    from .geo_json_geometry import (
        GeoJsonGeometry,
        GeoJsonGeometry_LineString,
        GeoJsonGeometry_MultiLineString,
        GeoJsonGeometry_MultiPoint,
        GeoJsonGeometry_MultiPolygon,
        GeoJsonGeometry_Point,
        GeoJsonGeometry_Polygon,
    )
    from .geo_json_geometry_line_string import GeoJsonGeometryLineString
    from .geo_json_geometry_multi_line_string import GeoJsonGeometryMultiLineString
    from .geo_json_geometry_multi_point import GeoJsonGeometryMultiPoint
    from .geo_json_geometry_multi_polygon import GeoJsonGeometryMultiPolygon
    from .geo_json_geometry_point import GeoJsonGeometryPoint
    from .geo_json_geometry_polygon import GeoJsonGeometryPolygon
    from .geo_json_line_string import GeoJsonLineString
    from .geo_json_polygon import GeoJsonPolygon
    from .geometry_string import GeometryString
    from .glossary import Glossary
    from .glossary_term import GlossaryTerm
    from .gridpoint import Gridpoint
    from .gridpoint_forecast import GridpointForecast
    from .gridpoint_forecast_geo_json import GridpointForecastGeoJson
    from .gridpoint_forecast_json_ld import GridpointForecastJsonLd
    from .gridpoint_forecast_period import GridpointForecastPeriod
    from .gridpoint_forecast_period_temperature import GridpointForecastPeriodTemperature
    from .gridpoint_forecast_period_temperature_trend import GridpointForecastPeriodTemperatureTrend
    from .gridpoint_forecast_period_temperature_unit import GridpointForecastPeriodTemperatureUnit
    from .gridpoint_forecast_period_wind_direction import GridpointForecastPeriodWindDirection
    from .gridpoint_forecast_period_wind_gust import GridpointForecastPeriodWindGust
    from .gridpoint_forecast_period_wind_speed import GridpointForecastPeriodWindSpeed
    from .gridpoint_forecast_units import GridpointForecastUnits
    from .gridpoint_geo_json import GridpointGeoJson
    from .gridpoint_hazards import GridpointHazards
    from .gridpoint_hazards_values_item import GridpointHazardsValuesItem
    from .gridpoint_hazards_values_item_value_item import GridpointHazardsValuesItemValueItem
    from .gridpoint_json_ld import GridpointJsonLd
    from .gridpoint_quantitative_value_layer import GridpointQuantitativeValueLayer
    from .gridpoint_quantitative_value_layer_values_item import GridpointQuantitativeValueLayerValuesItem
    from .gridpoint_type import GridpointType
    from .gridpoint_weather import GridpointWeather
    from .gridpoint_weather_values_item import GridpointWeatherValuesItem
    from .gridpoint_weather_values_item_value_item import GridpointWeatherValuesItemValueItem
    from .gridpoint_weather_values_item_value_item_attributes_item import (
        GridpointWeatherValuesItemValueItemAttributesItem,
    )
    from .gridpoint_weather_values_item_value_item_coverage import GridpointWeatherValuesItemValueItemCoverage
    from .gridpoint_weather_values_item_value_item_intensity import GridpointWeatherValuesItemValueItemIntensity
    from .gridpoint_weather_values_item_value_item_weather import GridpointWeatherValuesItemValueItemWeather
    from .iso8601duration import Iso8601Duration
    from .iso8601interval_two import Iso8601IntervalTwo
    from .json_ld_context import JsonLdContext
    from .land_region_code import LandRegionCode
    from .marine_area_code import MarineAreaCode
    from .marine_region_code import MarineRegionCode
    from .metar_phenomenon import MetarPhenomenon
    from .metar_phenomenon_intensity import MetarPhenomenonIntensity
    from .metar_phenomenon_modifier import MetarPhenomenonModifier
    from .metar_phenomenon_weather import MetarPhenomenonWeather
    from .metar_sky_coverage import MetarSkyCoverage
    from .nws_center_weather_service_unit_id import NwsCenterWeatherServiceUnitId
    from .nws_forecast_office_id import NwsForecastOfficeId
    from .nws_national_hq_id import NwsNationalHqId
    from .nws_office_id import NwsOfficeId
    from .nws_regional_hq_id import NwsRegionalHqId
    from .nws_zone_id import NwsZoneId
    from .nws_zone_type import NwsZoneType
    from .observation import Observation
    from .observation_cloud_layers_item import ObservationCloudLayersItem
    from .observation_collection_geo_json import ObservationCollectionGeoJson
    from .observation_collection_geo_json_features_item import ObservationCollectionGeoJsonFeaturesItem
    from .observation_collection_json_ld import ObservationCollectionJsonLd
    from .observation_geo_json import ObservationGeoJson
    from .observation_json_ld import ObservationJsonLd
    from .observation_station import ObservationStation
    from .observation_station_collection_geo_json import ObservationStationCollectionGeoJson
    from .observation_station_collection_geo_json_features_item import ObservationStationCollectionGeoJsonFeaturesItem
    from .observation_station_collection_json_ld import ObservationStationCollectionJsonLd
    from .observation_station_geo_json import ObservationStationGeoJson
    from .observation_station_json_ld import ObservationStationJsonLd
    from .observation_station_type import ObservationStationType
    from .observation_type import ObservationType
    from .office import Office
    from .office_address import OfficeAddress
    from .office_address_type import OfficeAddressType
    from .office_headline import OfficeHeadline
    from .office_headline_collection import OfficeHeadlineCollection
    from .office_type import OfficeType
    from .pagination_info import PaginationInfo
    from .point import Point
    from .point_geo_json import PointGeoJson
    from .point_json_ld import PointJsonLd
    from .point_relative_location import PointRelativeLocation
    from .point_string import PointString
    from .point_type import PointType
    from .problem_detail import ProblemDetail
    from .quantitative_value import QuantitativeValue
    from .quantitative_value_quality_control import QuantitativeValueQualityControl
    from .region_code import RegionCode
    from .relative_location import RelativeLocation
    from .relative_location_geo_json import RelativeLocationGeoJson
    from .relative_location_json_ld import RelativeLocationJsonLd
    from .sigmet import Sigmet
    from .sigmet_collection_geo_json import SigmetCollectionGeoJson
    from .sigmet_geo_json import SigmetGeoJson
    from .sigmet_sequence_number import SigmetSequenceNumber
    from .state_territory_code import StateTerritoryCode
    from .text_product import TextProduct
    from .text_product_collection import TextProductCollection
    from .text_product_location_collection import TextProductLocationCollection
    from .text_product_type_collection import TextProductTypeCollection
    from .text_product_type_collection_graph_item import TextProductTypeCollectionGraphItem
    from .time import Time
    from .unit_of_measure import UnitOfMeasure
    from .zone import Zone
    from .zone_collection_geo_json import ZoneCollectionGeoJson
    from .zone_collection_geo_json_features_item import ZoneCollectionGeoJsonFeaturesItem
    from .zone_collection_json_ld import ZoneCollectionJsonLd
    from .zone_forecast import ZoneForecast
    from .zone_forecast_geo_json import ZoneForecastGeoJson
    from .zone_forecast_json_ld import ZoneForecastJsonLd
    from .zone_forecast_periods_item import ZoneForecastPeriodsItem
    from .zone_geo_json import ZoneGeoJson
    from .zone_json_ld import ZoneJsonLd
    from .zone_state import ZoneState
    from .zone_state_one import ZoneStateOne
    from .zone_type import ZoneType
_dynamic_imports: typing.Dict[str, str] = {
    "Alert": ".alert",
    "AlertCategory": ".alert_category",
    "AlertCertainty": ".alert_certainty",
    "AlertCollection": ".alert_collection",
    "AlertCollectionGeoJson": ".alert_collection_geo_json",
    "AlertCollectionGeoJsonFeaturesItem": ".alert_collection_geo_json_features_item",
    "AlertCollectionJsonLd": ".alert_collection_json_ld",
    "AlertGeoJson": ".alert_geo_json",
    "AlertGeocode": ".alert_geocode",
    "AlertId": ".alert_id",
    "AlertJsonLd": ".alert_json_ld",
    "AlertMessageType": ".alert_message_type",
    "AlertReferencesItem": ".alert_references_item",
    "AlertResponse": ".alert_response",
    "AlertSeverity": ".alert_severity",
    "AlertStatus": ".alert_status",
    "AlertUrgency": ".alert_urgency",
    "AlertsActiveCount": ".alerts_active_count",
    "AlertsTypes": ".alerts_types",
    "AreaCode": ".area_code",
    "AtsuIdentifier": ".atsu_identifier",
    "CenterWeatherAdvisory": ".center_weather_advisory",
    "CenterWeatherAdvisoryCollectionGeoJson": ".center_weather_advisory_collection_geo_json",
    "CenterWeatherAdvisoryCollectionGeoJsonFeaturesItem": ".center_weather_advisory_collection_geo_json_features_item",
    "CenterWeatherAdvisoryGeoJson": ".center_weather_advisory_geo_json",
    "CenterWeatherServiceUnitJsonLd": ".center_weather_service_unit_json_ld",
    "Date": ".date",
    "GeoJsonBoundingBox": ".geo_json_bounding_box",
    "GeoJsonCoordinate": ".geo_json_coordinate",
    "GeoJsonFeature": ".geo_json_feature",
    "GeoJsonFeatureCollection": ".geo_json_feature_collection",
    "GeoJsonFeatureCollectionType": ".geo_json_feature_collection_type",
    "GeoJsonFeatureType": ".geo_json_feature_type",
    "GeoJsonGeometry": ".geo_json_geometry",
    "GeoJsonGeometryLineString": ".geo_json_geometry_line_string",
    "GeoJsonGeometryMultiLineString": ".geo_json_geometry_multi_line_string",
    "GeoJsonGeometryMultiPoint": ".geo_json_geometry_multi_point",
    "GeoJsonGeometryMultiPolygon": ".geo_json_geometry_multi_polygon",
    "GeoJsonGeometryPoint": ".geo_json_geometry_point",
    "GeoJsonGeometryPolygon": ".geo_json_geometry_polygon",
    "GeoJsonGeometry_LineString": ".geo_json_geometry",
    "GeoJsonGeometry_MultiLineString": ".geo_json_geometry",
    "GeoJsonGeometry_MultiPoint": ".geo_json_geometry",
    "GeoJsonGeometry_MultiPolygon": ".geo_json_geometry",
    "GeoJsonGeometry_Point": ".geo_json_geometry",
    "GeoJsonGeometry_Polygon": ".geo_json_geometry",
    "GeoJsonLineString": ".geo_json_line_string",
    "GeoJsonPolygon": ".geo_json_polygon",
    "GeometryString": ".geometry_string",
    "Glossary": ".glossary",
    "GlossaryTerm": ".glossary_term",
    "Gridpoint": ".gridpoint",
    "GridpointForecast": ".gridpoint_forecast",
    "GridpointForecastGeoJson": ".gridpoint_forecast_geo_json",
    "GridpointForecastJsonLd": ".gridpoint_forecast_json_ld",
    "GridpointForecastPeriod": ".gridpoint_forecast_period",
    "GridpointForecastPeriodTemperature": ".gridpoint_forecast_period_temperature",
    "GridpointForecastPeriodTemperatureTrend": ".gridpoint_forecast_period_temperature_trend",
    "GridpointForecastPeriodTemperatureUnit": ".gridpoint_forecast_period_temperature_unit",
    "GridpointForecastPeriodWindDirection": ".gridpoint_forecast_period_wind_direction",
    "GridpointForecastPeriodWindGust": ".gridpoint_forecast_period_wind_gust",
    "GridpointForecastPeriodWindSpeed": ".gridpoint_forecast_period_wind_speed",
    "GridpointForecastUnits": ".gridpoint_forecast_units",
    "GridpointGeoJson": ".gridpoint_geo_json",
    "GridpointHazards": ".gridpoint_hazards",
    "GridpointHazardsValuesItem": ".gridpoint_hazards_values_item",
    "GridpointHazardsValuesItemValueItem": ".gridpoint_hazards_values_item_value_item",
    "GridpointJsonLd": ".gridpoint_json_ld",
    "GridpointQuantitativeValueLayer": ".gridpoint_quantitative_value_layer",
    "GridpointQuantitativeValueLayerValuesItem": ".gridpoint_quantitative_value_layer_values_item",
    "GridpointType": ".gridpoint_type",
    "GridpointWeather": ".gridpoint_weather",
    "GridpointWeatherValuesItem": ".gridpoint_weather_values_item",
    "GridpointWeatherValuesItemValueItem": ".gridpoint_weather_values_item_value_item",
    "GridpointWeatherValuesItemValueItemAttributesItem": ".gridpoint_weather_values_item_value_item_attributes_item",
    "GridpointWeatherValuesItemValueItemCoverage": ".gridpoint_weather_values_item_value_item_coverage",
    "GridpointWeatherValuesItemValueItemIntensity": ".gridpoint_weather_values_item_value_item_intensity",
    "GridpointWeatherValuesItemValueItemWeather": ".gridpoint_weather_values_item_value_item_weather",
    "Iso8601Duration": ".iso8601duration",
    "Iso8601IntervalTwo": ".iso8601interval_two",
    "JsonLdContext": ".json_ld_context",
    "LandRegionCode": ".land_region_code",
    "MarineAreaCode": ".marine_area_code",
    "MarineRegionCode": ".marine_region_code",
    "MetarPhenomenon": ".metar_phenomenon",
    "MetarPhenomenonIntensity": ".metar_phenomenon_intensity",
    "MetarPhenomenonModifier": ".metar_phenomenon_modifier",
    "MetarPhenomenonWeather": ".metar_phenomenon_weather",
    "MetarSkyCoverage": ".metar_sky_coverage",
    "NwsCenterWeatherServiceUnitId": ".nws_center_weather_service_unit_id",
    "NwsForecastOfficeId": ".nws_forecast_office_id",
    "NwsNationalHqId": ".nws_national_hq_id",
    "NwsOfficeId": ".nws_office_id",
    "NwsRegionalHqId": ".nws_regional_hq_id",
    "NwsZoneId": ".nws_zone_id",
    "NwsZoneType": ".nws_zone_type",
    "Observation": ".observation",
    "ObservationCloudLayersItem": ".observation_cloud_layers_item",
    "ObservationCollectionGeoJson": ".observation_collection_geo_json",
    "ObservationCollectionGeoJsonFeaturesItem": ".observation_collection_geo_json_features_item",
    "ObservationCollectionJsonLd": ".observation_collection_json_ld",
    "ObservationGeoJson": ".observation_geo_json",
    "ObservationJsonLd": ".observation_json_ld",
    "ObservationStation": ".observation_station",
    "ObservationStationCollectionGeoJson": ".observation_station_collection_geo_json",
    "ObservationStationCollectionGeoJsonFeaturesItem": ".observation_station_collection_geo_json_features_item",
    "ObservationStationCollectionJsonLd": ".observation_station_collection_json_ld",
    "ObservationStationGeoJson": ".observation_station_geo_json",
    "ObservationStationJsonLd": ".observation_station_json_ld",
    "ObservationStationType": ".observation_station_type",
    "ObservationType": ".observation_type",
    "Office": ".office",
    "OfficeAddress": ".office_address",
    "OfficeAddressType": ".office_address_type",
    "OfficeHeadline": ".office_headline",
    "OfficeHeadlineCollection": ".office_headline_collection",
    "OfficeType": ".office_type",
    "PaginationInfo": ".pagination_info",
    "Point": ".point",
    "PointGeoJson": ".point_geo_json",
    "PointJsonLd": ".point_json_ld",
    "PointRelativeLocation": ".point_relative_location",
    "PointString": ".point_string",
    "PointType": ".point_type",
    "ProblemDetail": ".problem_detail",
    "QuantitativeValue": ".quantitative_value",
    "QuantitativeValueQualityControl": ".quantitative_value_quality_control",
    "RegionCode": ".region_code",
    "RelativeLocation": ".relative_location",
    "RelativeLocationGeoJson": ".relative_location_geo_json",
    "RelativeLocationJsonLd": ".relative_location_json_ld",
    "Sigmet": ".sigmet",
    "SigmetCollectionGeoJson": ".sigmet_collection_geo_json",
    "SigmetGeoJson": ".sigmet_geo_json",
    "SigmetSequenceNumber": ".sigmet_sequence_number",
    "StateTerritoryCode": ".state_territory_code",
    "TextProduct": ".text_product",
    "TextProductCollection": ".text_product_collection",
    "TextProductLocationCollection": ".text_product_location_collection",
    "TextProductTypeCollection": ".text_product_type_collection",
    "TextProductTypeCollectionGraphItem": ".text_product_type_collection_graph_item",
    "Time": ".time",
    "UnitOfMeasure": ".unit_of_measure",
    "Zone": ".zone",
    "ZoneCollectionGeoJson": ".zone_collection_geo_json",
    "ZoneCollectionGeoJsonFeaturesItem": ".zone_collection_geo_json_features_item",
    "ZoneCollectionJsonLd": ".zone_collection_json_ld",
    "ZoneForecast": ".zone_forecast",
    "ZoneForecastGeoJson": ".zone_forecast_geo_json",
    "ZoneForecastJsonLd": ".zone_forecast_json_ld",
    "ZoneForecastPeriodsItem": ".zone_forecast_periods_item",
    "ZoneGeoJson": ".zone_geo_json",
    "ZoneJsonLd": ".zone_json_ld",
    "ZoneState": ".zone_state",
    "ZoneStateOne": ".zone_state_one",
    "ZoneType": ".zone_type",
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
    "Alert",
    "AlertCategory",
    "AlertCertainty",
    "AlertCollection",
    "AlertCollectionGeoJson",
    "AlertCollectionGeoJsonFeaturesItem",
    "AlertCollectionJsonLd",
    "AlertGeoJson",
    "AlertGeocode",
    "AlertId",
    "AlertJsonLd",
    "AlertMessageType",
    "AlertReferencesItem",
    "AlertResponse",
    "AlertSeverity",
    "AlertStatus",
    "AlertUrgency",
    "AlertsActiveCount",
    "AlertsTypes",
    "AreaCode",
    "AtsuIdentifier",
    "CenterWeatherAdvisory",
    "CenterWeatherAdvisoryCollectionGeoJson",
    "CenterWeatherAdvisoryCollectionGeoJsonFeaturesItem",
    "CenterWeatherAdvisoryGeoJson",
    "CenterWeatherServiceUnitJsonLd",
    "Date",
    "GeoJsonBoundingBox",
    "GeoJsonCoordinate",
    "GeoJsonFeature",
    "GeoJsonFeatureCollection",
    "GeoJsonFeatureCollectionType",
    "GeoJsonFeatureType",
    "GeoJsonGeometry",
    "GeoJsonGeometryLineString",
    "GeoJsonGeometryMultiLineString",
    "GeoJsonGeometryMultiPoint",
    "GeoJsonGeometryMultiPolygon",
    "GeoJsonGeometryPoint",
    "GeoJsonGeometryPolygon",
    "GeoJsonGeometry_LineString",
    "GeoJsonGeometry_MultiLineString",
    "GeoJsonGeometry_MultiPoint",
    "GeoJsonGeometry_MultiPolygon",
    "GeoJsonGeometry_Point",
    "GeoJsonGeometry_Polygon",
    "GeoJsonLineString",
    "GeoJsonPolygon",
    "GeometryString",
    "Glossary",
    "GlossaryTerm",
    "Gridpoint",
    "GridpointForecast",
    "GridpointForecastGeoJson",
    "GridpointForecastJsonLd",
    "GridpointForecastPeriod",
    "GridpointForecastPeriodTemperature",
    "GridpointForecastPeriodTemperatureTrend",
    "GridpointForecastPeriodTemperatureUnit",
    "GridpointForecastPeriodWindDirection",
    "GridpointForecastPeriodWindGust",
    "GridpointForecastPeriodWindSpeed",
    "GridpointForecastUnits",
    "GridpointGeoJson",
    "GridpointHazards",
    "GridpointHazardsValuesItem",
    "GridpointHazardsValuesItemValueItem",
    "GridpointJsonLd",
    "GridpointQuantitativeValueLayer",
    "GridpointQuantitativeValueLayerValuesItem",
    "GridpointType",
    "GridpointWeather",
    "GridpointWeatherValuesItem",
    "GridpointWeatherValuesItemValueItem",
    "GridpointWeatherValuesItemValueItemAttributesItem",
    "GridpointWeatherValuesItemValueItemCoverage",
    "GridpointWeatherValuesItemValueItemIntensity",
    "GridpointWeatherValuesItemValueItemWeather",
    "Iso8601Duration",
    "Iso8601IntervalTwo",
    "JsonLdContext",
    "LandRegionCode",
    "MarineAreaCode",
    "MarineRegionCode",
    "MetarPhenomenon",
    "MetarPhenomenonIntensity",
    "MetarPhenomenonModifier",
    "MetarPhenomenonWeather",
    "MetarSkyCoverage",
    "NwsCenterWeatherServiceUnitId",
    "NwsForecastOfficeId",
    "NwsNationalHqId",
    "NwsOfficeId",
    "NwsRegionalHqId",
    "NwsZoneId",
    "NwsZoneType",
    "Observation",
    "ObservationCloudLayersItem",
    "ObservationCollectionGeoJson",
    "ObservationCollectionGeoJsonFeaturesItem",
    "ObservationCollectionJsonLd",
    "ObservationGeoJson",
    "ObservationJsonLd",
    "ObservationStation",
    "ObservationStationCollectionGeoJson",
    "ObservationStationCollectionGeoJsonFeaturesItem",
    "ObservationStationCollectionJsonLd",
    "ObservationStationGeoJson",
    "ObservationStationJsonLd",
    "ObservationStationType",
    "ObservationType",
    "Office",
    "OfficeAddress",
    "OfficeAddressType",
    "OfficeHeadline",
    "OfficeHeadlineCollection",
    "OfficeType",
    "PaginationInfo",
    "Point",
    "PointGeoJson",
    "PointJsonLd",
    "PointRelativeLocation",
    "PointString",
    "PointType",
    "ProblemDetail",
    "QuantitativeValue",
    "QuantitativeValueQualityControl",
    "RegionCode",
    "RelativeLocation",
    "RelativeLocationGeoJson",
    "RelativeLocationJsonLd",
    "Sigmet",
    "SigmetCollectionGeoJson",
    "SigmetGeoJson",
    "SigmetSequenceNumber",
    "StateTerritoryCode",
    "TextProduct",
    "TextProductCollection",
    "TextProductLocationCollection",
    "TextProductTypeCollection",
    "TextProductTypeCollectionGraphItem",
    "Time",
    "UnitOfMeasure",
    "Zone",
    "ZoneCollectionGeoJson",
    "ZoneCollectionGeoJsonFeaturesItem",
    "ZoneCollectionJsonLd",
    "ZoneForecast",
    "ZoneForecastGeoJson",
    "ZoneForecastJsonLd",
    "ZoneForecastPeriodsItem",
    "ZoneGeoJson",
    "ZoneJsonLd",
    "ZoneState",
    "ZoneStateOne",
    "ZoneType",
]
