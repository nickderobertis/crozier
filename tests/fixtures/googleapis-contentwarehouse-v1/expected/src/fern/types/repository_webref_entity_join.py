

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .repository_webref_annotator_profile import RepositoryWebrefAnnotatorProfile
from .repository_webref_domain_specific_representation import RepositoryWebrefDomainSpecificRepresentation
from .repository_webref_enricher_debug_data import RepositoryWebrefEnricherDebugData
from .repository_webref_entity_debug_info import RepositoryWebrefEntityDebugInfo
from .repository_webref_extra_metadata import RepositoryWebrefExtraMetadata
from .repository_webref_global_link_info import RepositoryWebrefGlobalLinkInfo
from .repository_webref_global_name_info import RepositoryWebrefGlobalNameInfo
from .repository_webref_human_ratings import RepositoryWebrefHumanRatings
from .repository_webref_refcon_refcon_name_info import RepositoryWebrefRefconRefconNameInfo
from .repository_webref_simplified_composite_doc import RepositoryWebrefSimplifiedCompositeDoc
from .repository_webref_webref_entity_id import RepositoryWebrefWebrefEntityId


class RepositoryWebrefEntityJoin(UniversalBaseModel):
    """
    Next available tag: 35. Represents all the information that we have for a given entity.
    """

    annotated_entity_id: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefEntityId],
        FieldMetadata(alias="annotatedEntityId"),
        pydantic.Field(
            alias="annotatedEntityId",
            description="The id of this entity, prefer accessing through webref-entities-util.h functions.",
        ),
    ] = None
    """
    The id of this entity, prefer accessing through webref-entities-util.h functions.
    """

    cdoc: typing.Optional[typing.List[RepositoryWebrefSimplifiedCompositeDoc]] = pydantic.Field(default=None)
    """
    This field contains reference pages for this entity. A reference page is a page that is highly topical for this entity, which can be used to mine additional information about this entity. Example reference pages for Apple Inc. would be the composite docs for "http://en.wikipedia.org/wiki/Apple_Inc." and http://www.apple.com. For actors or movies, you can also have the imdb page. Also see: http://go/refx-pages.
    """

    context_name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefGlobalNameInfo]],
        FieldMetadata(alias="contextNameInfo"),
        pydantic.Field(
            alias="contextNameInfo",
            description='The context names (with scores) of this entity. The difference to regular names (aka name_info) is that context names are not used for finding mentions in a document as they consist of names somehow related to the entity (e.g. name "fisherman s wharf" for the entity "Gary Danko"). Used for reconciling freebase and oyster.',
        ),
    ] = None
    """
    The context names (with scores) of this entity. The difference to regular names (aka name_info) is that context names are not used for finding mentions in a document as they consist of names somehow related to the entity (e.g. name "fisherman s wharf" for the entity "Gary Danko"). Used for reconciling freebase and oyster.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefEntityDebugInfo]],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debug information about the entity."),
    ] = None
    """
    Debug information about the entity.
    """

    enricher_annotator_profile: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnnotatorProfile],
        FieldMetadata(alias="enricherAnnotatorProfile"),
        pydantic.Field(
            alias="enricherAnnotatorProfile",
            description="Optional profiling data from the enricher that enriched this entity (and produced this EntityJoin as debug output).",
        ),
    ] = None
    """
    Optional profiling data from the enricher that enriched this entity (and produced this EntityJoin as debug output).
    """

    enricher_debug_data: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefEnricherDebugData],
        FieldMetadata(alias="enricherDebugData"),
        pydantic.Field(
            alias="enricherDebugData",
            description="Contains debug data produced by enricher and only used for debug purpose (e.g. demo).",
        ),
    ] = None
    """
    Contains debug data produced by enricher and only used for debug purpose (e.g. demo).
    """

    extra_data: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefExtraMetadata],
        FieldMetadata(alias="extraData"),
        pydantic.Field(
            alias="extraData",
            description='Additional metadata about the entity, that can be derived from the "raw data" (composite doc, domain specific data...), or come from other sources. Despite its name, this field often contains quite important information.',
        ),
    ] = None
    """
    Additional metadata about the entity, that can be derived from the "raw data" (composite doc, domain specific data...), or come from other sources. Despite its name, this field often contains quite important information.
    """

    human_ratings: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefHumanRatings],
        FieldMetadata(alias="humanRatings"),
        pydantic.Field(
            alias="humanRatings",
            description="Human ratings (e.g. ratings from EWOK). This is typically only populated in the evaluation pipelines (e.g. P@5).",
        ),
    ] = None
    """
    Human ratings (e.g. ratings from EWOK). This is typically only populated in the evaluation pipelines (e.g. P@5).
    """

    link_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefGlobalLinkInfo]],
        FieldMetadata(alias="linkInfo"),
        pydantic.Field(
            alias="linkInfo",
            description="Contains all links (with scores) that Webref knows for this entity. Links are relationships between entities. The data in this field is very important for the quality of the model.",
        ),
    ] = None
    """
    Contains all links (with scores) that Webref knows for this entity. Links are relationships between entities. The data in this field is very important for the quality of the model.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefGlobalNameInfo]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo",
            description="Contains all names (with scores) that Webref knows for this entity. The data in this field is very important for the quality of the model.",
        ),
    ] = None
    """
    Contains all names (with scores) that Webref knows for this entity. The data in this field is very important for the quality of the model.
    """

    refcon_name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefRefconRefconNameInfo]],
        FieldMetadata(alias="refconNameInfo"),
        pydantic.Field(alias="refconNameInfo", description="Contains names and names metadata used by Refcon."),
    ] = None
    """
    Contains names and names metadata used by Refcon.
    """

    representation: typing.Optional[typing.List[RepositoryWebrefDomainSpecificRepresentation]] = pydantic.Field(
        default=None
    )
    """
    An entity can have metadata from various data sources. Generally speaking all sources will be / should be reconciled into a single KG Topic entry. However, in some cases we pull in additional chunks of metadata from these sources; these are stored in this field. For example a local business could have a KG entry (topic proto), wikipedia entry (WikiJoin) and a MapFacts entry (Feature proto).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefEntityJoin)
