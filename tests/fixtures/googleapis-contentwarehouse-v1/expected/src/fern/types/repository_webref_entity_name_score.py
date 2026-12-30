

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_bootstrapping_score import RepositoryWebrefBootstrappingScore
from .repository_webref_entity_debug_info import RepositoryWebrefEntityDebugInfo
from .repository_webref_extended_entity_name_score import RepositoryWebrefExtendedEntityNameScore
from .repository_webref_preprocessing_name_entity_metadata import RepositoryWebrefPreprocessingNameEntityMetadata
from .repository_webref_preprocessing_name_variant_signals import RepositoryWebrefPreprocessingNameVariantSignals
from .repository_webref_range_metadata import RepositoryWebrefRangeMetadata


class RepositoryWebrefEntityNameScore(UniversalBaseModel):
    """
    Represents a score for an entity. Next available tag: 39.
    """

    bootstrapping_previous_iteration: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefBootstrappingScore],
        FieldMetadata(alias="bootstrappingPreviousIteration"),
        pydantic.Field(
            alias="bootstrappingPreviousIteration",
            description='If the EntityNameScore is part of a bootstrapped model, then this field contains the score_ratio from the previous model ("Model 0"). If Model 0 does not have a corresponding entry, because it did not know about this name for this entity, then bootstrapping_previous_iteration is left empty.',
        ),
    ] = None
    """
    If the EntityNameScore is part of a bootstrapped model, then this field contains the score_ratio from the previous model ("Model 0"). If Model 0 does not have a corresponding entry, because it did not know about this name for this entity, then bootstrapping_previous_iteration is left empty.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence that this name is a trusted name of the entity. A reasonable threshold for name trust is 0.6. A name can be trusted and still have very low score_ratio, esp. if it is ambiguous (e.g. 'mercury') and/or not the dominant interpretation (e.g. "siberian husky" -> /m/06krnsr (a book)).
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefEntityDebugInfo]],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debug information about the entity."),
    ] = None
    """
    Debug information about the entity.
    """

    debug_variant_signals: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefPreprocessingNameVariantSignals]],
        FieldMetadata(alias="debugVariantSignals"),
        pydantic.Field(
            alias="debugVariantSignals",
            description="Source and score data, this is internal to refx (e.g. for demo/debug).",
        ),
    ] = None
    """
    Source and score data, this is internal to refx (e.g. for demo/debug).
    """

    extended_score_ratio: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefExtendedEntityNameScore]],
        FieldMetadata(alias="extendedScoreRatio"),
        pydantic.Field(
            alias="extendedScoreRatio",
            description="Stores region specific score ratios for the entity when it is significantly different from the language version above.",
        ),
    ] = None
    """
    Stores region specific score ratios for the entity when it is significantly different from the language version above.
    """

    include_in_model: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeInModel"),
        pydantic.Field(alias="includeInModel", description="Include this name in the name lookup table."),
    ] = None
    """
    Include this name in the name lookup table.
    """

    internal_bootstrap_is_open_world: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="internalBootstrapIsOpenWorld"),
        pydantic.Field(
            alias="internalBootstrapIsOpenWorld", description="Transient field, only used in bootstrap pipeline."
        ),
    ] = None
    """
    Transient field, only used in bootstrap pipeline.
    """

    internal_is_cluster_parent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="internalIsClusterParent"),
        pydantic.Field(alias="internalIsClusterParent"),
    ] = None
    is_cluster_global: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isClusterGlobal"),
        pydantic.Field(
            alias="isClusterGlobal",
            description="Set to true iff the concept is cluster parent and the name can be a name for any child of the cluster. (e.g. 'starbucks' is cluster_global for the [Starbucks] chain cluster).",
        ),
    ] = None
    """
    Set to true iff the concept is cluster parent and the name can be a name for any child of the cluster. (e.g. 'starbucks' is cluster_global for the [Starbucks] chain cluster).
    """

    is_dropped: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDropped"),
        pydantic.Field(
            alias="isDropped",
            description="Documented at: google3/repository/webref/enricher/core/data/scored_entity_name.h",
        ),
    ] = None
    """
    Documented at: google3/repository/webref/enricher/core/data/scored_entity_name.h
    """

    is_matchless_result_context: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMatchlessResultContext"),
        pydantic.Field(
            alias="isMatchlessResultContext",
            description="Only for context names: Whether this EntityNameScore represents an entity that was dominant in the search results but was not annotated by QRef during learning. Matchless result contexts are useful for bootstrapping, where different model iterations may have different names and thus context scores from Model 0 that are inconsistent with the names from Model 1.",
        ),
    ] = None
    """
    Only for context names: Whether this EntityNameScore represents an entity that was dominant in the search results but was not annotated by QRef during learning. Matchless result contexts are useful for bootstrapping, where different model iterations may have different names and thus context scores from Model 0 that are inconsistent with the names from Model 1.
    """

    is_pruned: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPruned"),
        pydantic.Field(
            alias="isPruned",
            description="Documented at: google3/repository/webref/enricher/core/data/scored_entity_name.h",
        ),
    ] = None
    """
    Documented at: google3/repository/webref/enricher/core/data/scored_entity_name.h
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the entity.
    """

    name_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPreprocessingNameEntityMetadata],
        FieldMetadata(alias="nameMetadata"),
        pydantic.Field(alias="nameMetadata", description="Metadata about this name aggregated from name signals."),
    ] = None
    """
    Metadata about this name aggregated from name signals.
    """

    range_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefRangeMetadata]],
        FieldMetadata(alias="rangeMetadata"),
        pydantic.Field(
            alias="rangeMetadata", description="Metadata of segment range, which is annotated by this entity."
        ),
    ] = None
    """
    Metadata of segment range, which is annotated by this entity.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The absolute score of that entity. score = artificial_score + volume_based_score
    """

    score_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreRatio"),
        pydantic.Field(
            alias="scoreRatio",
            description='Ratio between this entity score and the total score over all entities. This is including the "open world" information if it was estimated.',
        ),
    ] = None
    """
    Ratio between this entity score and the total score over all entities. This is including the "open world" information if it was estimated.
    """

    use_as_name_candidate: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useAsNameCandidate"),
        pydantic.Field(
            alias="useAsNameCandidate",
            description="When this field is true, we consider this context name as candidate in Enricher's names pipeline.",
        ),
    ] = None
    """
    When this field is true, we consider this context name as candidate in Enricher's names pipeline.
    """

    volume_based_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="volumeBasedScore"),
        pydantic.Field(
            alias="volumeBasedScore",
            description="Absolute score that comes from quantitative sources such as navboost clicks, anchors, etc. artificial_score = score - volume_based_score",
        ),
    ] = None
    """
    Absolute score that comes from quantitative sources such as navboost clicks, anchors, etc. artificial_score = score - volume_based_score
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
