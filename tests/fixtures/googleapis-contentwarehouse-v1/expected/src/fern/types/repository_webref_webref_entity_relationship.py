

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_link_metadata import RepositoryWebrefEntityLinkMetadata


class RepositoryWebrefWebrefEntityRelationship(UniversalBaseModel):
    """
    Information regarding links between annotated entities. Next available tag: 5
    """

    entity_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityIndex"),
        pydantic.Field(
            alias="entityIndex",
            description="The index of the entry in WebrefEntities.entity that the entity carrying this field is linked to. This field must be set.",
        ),
    ] = None
    """
    The index of the entry in WebrefEntities.entity that the entity carrying this field is linked to. This field must be set.
    """

    link_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefEntityLinkMetadata],
        FieldMetadata(alias="linkMetadata"),
        pydantic.Field(alias="linkMetadata", description="Information about the link."),
    ] = None
    """
    Information about the link.
    """

    link_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="linkWeight"),
        pydantic.Field(alias="linkWeight", description="The weight of the link."),
    ] = None
    """
    The weight of the link.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
