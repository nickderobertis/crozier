

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_name_score import RepositoryWebrefEntityNameScore


class RepositoryWebrefAggregatedEntityNameScores(UniversalBaseModel):
    """
    Represents the aggregated score of the entities for a given name, aggregated over all sources. Next available tag: 3.
    """

    entity_score: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefEntityNameScore]],
        FieldMetadata(alias="entityScore"),
        pydantic.Field(alias="entityScore"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
