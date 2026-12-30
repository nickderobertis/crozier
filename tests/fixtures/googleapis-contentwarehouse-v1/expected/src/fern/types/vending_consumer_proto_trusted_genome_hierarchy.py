

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vending_consumer_proto_trusted_genome_entity import VendingConsumerProtoTrustedGenomeEntity
from .vending_consumer_proto_trusted_genome_hierarchy_hierarchy_type import (
    VendingConsumerProtoTrustedGenomeHierarchyHierarchyType,
)
from .vending_consumer_proto_trusted_genome_hierarchy_source import VendingConsumerProtoTrustedGenomeHierarchySource
from .vending_consumer_proto_trusted_genome_hierarchy_trusted_genome_type import (
    VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType,
)


class VendingConsumerProtoTrustedGenomeHierarchy(UniversalBaseModel):
    """
    Proto message containing one or multiple trusted genome entity. This is used to capture entities that belong to the same type and have parent-children relationship in the taxonomy. e.g. One hierarchy may include 3 entities with Game_Taxonomy Type: (1) Action (Level 1) (2) Platformer (Level 2 under Action) (3) Endless Runner (Level 3 under Platformer) e.g. One hierarchy may also include only 1 entity with Game_Graphic_Style: (1) Anime (No level information) Next ID: 5
    """

    entity: typing.Optional[typing.List[VendingConsumerProtoTrustedGenomeEntity]] = pydantic.Field(default=None)
    """
    List of entities (one or multiple) that belong in the same hierarchy. The entries will be ordered such that the first entry will be of level 1, and the second entry will be of level 2, and so on. Required
    """

    hierarchy_type: typing_extensions.Annotated[
        typing.Optional[VendingConsumerProtoTrustedGenomeHierarchyHierarchyType],
        FieldMetadata(alias="hierarchyType"),
        pydantic.Field(
            alias="hierarchyType",
            description="The (hierarchy-level) type of this Trusted Genome hierarchy. Will only be populated when meeting certain criteria, e.g. 'GD2_Game_Main' means this hierarchy of entities can serve as the main game genre for Game Discovery 2.0.",
        ),
    ] = None
    """
    The (hierarchy-level) type of this Trusted Genome hierarchy. Will only be populated when meeting certain criteria, e.g. 'GD2_Game_Main' means this hierarchy of entities can serve as the main game genre for Game Discovery 2.0.
    """

    source: typing.Optional[VendingConsumerProtoTrustedGenomeHierarchySource] = pydantic.Field(default=None)
    """
    The source of this Trusted Genome hierarchy.
    """

    trusted_genome_type: typing_extensions.Annotated[
        typing.Optional[VendingConsumerProtoTrustedGenomeHierarchyTrustedGenomeType],
        FieldMetadata(alias="trustedGenomeType"),
        pydantic.Field(
            alias="trustedGenomeType",
            description="The (entity-level) type of trusted genome entities in this hierarchy. Required.",
        ),
    ] = None
    """
    The (entity-level) type of trusted genome entities in this hierarchy. Required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
