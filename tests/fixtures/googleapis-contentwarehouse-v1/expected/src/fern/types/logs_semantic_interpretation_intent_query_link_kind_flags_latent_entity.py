

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity(enum.StrEnum):
    NO_LATENT_ENTITY = "NO_LATENT_ENTITY"
    LATENT_ENTITY = "LATENT_ENTITY"
    MANIFEST_ENTITY = "MANIFEST_ENTITY"
    LATENT_ENTITY_V2 = "LATENT_ENTITY_V2"
    MANIFEST_ENTITY_V2 = "MANIFEST_ENTITY_V2"

    def visit(
        self,
        no_latent_entity: typing.Callable[[], T_Result],
        latent_entity: typing.Callable[[], T_Result],
        manifest_entity: typing.Callable[[], T_Result],
        latent_entity_v2: typing.Callable[[], T_Result],
        manifest_entity_v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity.NO_LATENT_ENTITY:
            return no_latent_entity()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity.LATENT_ENTITY:
            return latent_entity()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity.MANIFEST_ENTITY:
            return manifest_entity()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity.LATENT_ENTITY_V2:
            return latent_entity_v2()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity.MANIFEST_ENTITY_V2:
            return manifest_entity_v2()
