

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_link_source_type import RepositoryWebrefEntityLinkSourceType


class RepositoryWebrefEntityLinkSource(UniversalBaseModel):
    """
    All link data for a given source.
    """

    kg_property: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kgProperty"),
        pydantic.Field(
            alias="kgProperty",
            description="KG-property if the SourceType is associated with a KG-property (TOPIC_PROPERTY, NEW_TOPIC_PROPERTY).",
        ),
    ] = None
    """
    KG-property if the SourceType is associated with a KG-property (TOPIC_PROPERTY, NEW_TOPIC_PROPERTY).
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score in [0, \\infty) that represents how relatively likely it is to see that entity cooccurring with the main entity (in the entity join). A value of 1.0 means that the two entities are basically independent. The higher the more likely (relatively to the individual entity probabilities) they are to cooccur.
    """

    type: typing.Optional[RepositoryWebrefEntityLinkSourceType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
