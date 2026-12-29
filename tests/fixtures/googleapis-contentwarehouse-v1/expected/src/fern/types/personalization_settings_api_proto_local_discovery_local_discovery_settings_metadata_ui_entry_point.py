

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint(enum.StrEnum):
    """
    The UI entry point from which the entity preference was set.
    """

    UNKNOWN_ENTRY_POINT = "UNKNOWN_ENTRY_POINT"
    GEO_DISCOVERY = "GEO_DISCOVERY"
    OPA_SETTINGS = "OPA_SETTINGS"
    OPA_RECIPES = "OPA_RECIPES"
    OPA_RESTAURANTS = "OPA_RESTAURANTS"

    def visit(
        self,
        unknown_entry_point: typing.Callable[[], T_Result],
        geo_discovery: typing.Callable[[], T_Result],
        opa_settings: typing.Callable[[], T_Result],
        opa_recipes: typing.Callable[[], T_Result],
        opa_restaurants: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint.UNKNOWN_ENTRY_POINT
        ):
            return unknown_entry_point()
        if (
            self
            is PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint.GEO_DISCOVERY
        ):
            return geo_discovery()
        if self is PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint.OPA_SETTINGS:
            return opa_settings()
        if self is PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint.OPA_RECIPES:
            return opa_recipes()
        if (
            self
            is PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint.OPA_RESTAURANTS
        ):
            return opa_restaurants()
