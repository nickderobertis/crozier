

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScreeningOperatorState(UniversalBaseModel):
    sample_countdown: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sampleCountdown"),
        pydantic.Field(alias="sampleCountdown", description="Number of seconds before next sample need to be captured"),
    ] = None
    """
    Number of seconds before next sample need to be captured
    """

    samples: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Temperatures (in K) of each sample
    """

    sample_counter: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sampleCounter"),
        pydantic.Field(alias="sampleCounter", description="Number of samples needed to capture"),
    ] = None
    """
    Number of samples needed to capture
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
