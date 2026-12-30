

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_name_score import RepositoryWebrefEntityNameScore
from .repository_webref_entity_name_source_type import RepositoryWebrefEntityNameSourceType


class RepositoryWebrefEntityNameSource(UniversalBaseModel):
    """
    Represents the data for a given source of names, including all entity scores. Notice that a source of name can be just a signal like a multiplier. Next available tag: 8.
    """

    entity_score: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefEntityNameScore]],
        FieldMetadata(alias="entityScore"),
        pydantic.Field(
            alias="entityScore",
            description="All the entity-name scores from that source. Keyed by the EntityNameScore.entity_id field.",
        ),
    ] = None
    """
    All the entity-name scores from that source. Keyed by the EntityNameScore.entity_id field.
    """

    type: typing.Optional[RepositoryWebrefEntityNameSourceType] = pydantic.Field(default=None)
    """
    Describes where the data comes from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
