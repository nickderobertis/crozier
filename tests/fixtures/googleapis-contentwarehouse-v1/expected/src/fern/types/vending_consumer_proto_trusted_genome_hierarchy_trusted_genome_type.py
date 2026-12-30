

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType(enum.StrEnum):
    """
    The (entity-level) type of trusted genome entities in this hierarchy. Required.
    """

    UNKNOWN_ENTITY_TYPE = "UNKNOWN_ENTITY_TYPE"
    APP_TAXONOMY = "APP_TAXONOMY"
    APP_ATTRIBUTE = "APP_ATTRIBUTE"
    GAME_TAXONOMY = "GAME_TAXONOMY"
    GAMEPLAY_ELEMENT = "GAMEPLAY_ELEMENT"
    GAMEPLAY_MODE = "GAMEPLAY_MODE"
    GAME_GRAPHIC_STYLE = "GAME_GRAPHIC_STYLE"
    GAME_THEME_SETTING = "GAME_THEME_SETTING"
    GAME_CONNECTIVITY = "GAME_CONNECTIVITY"
    GAME_DIMENSIONAL_PLANES = "GAME_DIMENSIONAL_PLANES"
    GAME_MONETIZATION = "GAME_MONETIZATION"
    ACCESSIBLITY = "ACCESSIBLITY"
    ASSISTANT = "ASSISTANT"
    CHROMEBOOK_COMPATIBILITY = "CHROMEBOOK_COMPATIBILITY"
    GLOBAL_ATTRIBUTE = "GLOBAL_ATTRIBUTE"

    def visit(
        self,
        unknown_entity_type: typing.Callable[[], T_Result],
        app_taxonomy: typing.Callable[[], T_Result],
        app_attribute: typing.Callable[[], T_Result],
        game_taxonomy: typing.Callable[[], T_Result],
        gameplay_element: typing.Callable[[], T_Result],
        gameplay_mode: typing.Callable[[], T_Result],
        game_graphic_style: typing.Callable[[], T_Result],
        game_theme_setting: typing.Callable[[], T_Result],
        game_connectivity: typing.Callable[[], T_Result],
        game_dimensional_planes: typing.Callable[[], T_Result],
        game_monetization: typing.Callable[[], T_Result],
        accessiblity: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        chromebook_compatibility: typing.Callable[[], T_Result],
        global_attribute: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.UNKNOWN_ENTITY_TYPE:
            return unknown_entity_type()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.APP_TAXONOMY:
            return app_taxonomy()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.APP_ATTRIBUTE:
            return app_attribute()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_TAXONOMY:
            return game_taxonomy()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAMEPLAY_ELEMENT:
            return gameplay_element()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAMEPLAY_MODE:
            return gameplay_mode()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_GRAPHIC_STYLE:
            return game_graphic_style()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_THEME_SETTING:
            return game_theme_setting()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_CONNECTIVITY:
            return game_connectivity()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_DIMENSIONAL_PLANES:
            return game_dimensional_planes()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GAME_MONETIZATION:
            return game_monetization()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.ACCESSIBLITY:
            return accessiblity()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.ASSISTANT:
            return assistant()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.CHROMEBOOK_COMPATIBILITY:
            return chromebook_compatibility()
        if self is VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType.GLOBAL_ATTRIBUTE:
            return global_attribute()
