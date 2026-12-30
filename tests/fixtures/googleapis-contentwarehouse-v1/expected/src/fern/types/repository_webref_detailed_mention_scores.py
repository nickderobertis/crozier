

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefDetailedMentionScores(UniversalBaseModel):
    result_entity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="resultEntityScore"),
        pydantic.Field(
            alias="resultEntityScore",
            description="How much support this mention received from the results for PostRef. This is populated only if explicitly requested and different from 0.",
        ),
    ] = None
    """
    How much support this mention received from the results for PostRef. This is populated only if explicitly requested and different from 0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
