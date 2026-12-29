

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .logs_semantic_interpretation_intent_query_link_kind_flags_cluster import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_geo_containment import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsGeoContainment,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_implication import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_latent_entity import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_mdvc import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_property import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty,
)
from .logs_semantic_interpretation_intent_query_link_kind_flags_resolution import (
    LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution,
)


class LogsSemanticInterpretationIntentQueryLinkKindFlags(UniversalBaseModel):
    """
    Logs version of the repository_webref.LinkKindFlags proto Used to represent QRef implications Next available tag: 8
    """

    cluster: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster] = None
    geo_containment: typing_extensions.Annotated[
        typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsGeoContainment],
        FieldMetadata(alias="geoContainment"),
        pydantic.Field(alias="geoContainment"),
    ] = None
    implication: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication] = None
    latent_entity: typing_extensions.Annotated[
        typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsLatentEntity],
        FieldMetadata(alias="latentEntity"),
        pydantic.Field(alias="latentEntity"),
    ] = None
    mdvc: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc] = None
    property: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty] = None
    resolution: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution] = pydantic.Field(
        default=None
    )
    """
    Has not been useful since at least 2015 (before this was logged).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
