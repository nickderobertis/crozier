

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class YoutubeDiscoveryLegosLegosTaxonomicRelationship(UniversalBaseModel):
    """
    Description of a taxonomic Legos annotation. http://go/legos/project.md#taxonomy-annotations
    """

    is_redundant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRedundant"),
        pydantic.Field(
            alias="isRedundant",
            description="Set to true if the taxonomy annotation is redundant amongst the set of other taxonomy annotations for the same document, i.e. if there is at least one other taxonomy annotation that is a child node of this one.",
        ),
    ] = None
    """
    Set to true if the taxonomy annotation is redundant amongst the set of other taxonomy annotations for the same document, i.e. if there is at least one other taxonomy annotation that is a child node of this one.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score, in the 0-1 range, used to rank taxonomy annotations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
