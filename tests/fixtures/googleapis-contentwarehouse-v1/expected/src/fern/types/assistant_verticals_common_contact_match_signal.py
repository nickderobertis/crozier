

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsCommonContactMatchSignal(UniversalBaseModel):
    """
    Neural contact match signals.
    """

    match_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchScore"),
        pydantic.Field(alias="matchScore", description="Neural contact match similarity score."),
    ] = None
    """
    Neural contact match similarity score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
