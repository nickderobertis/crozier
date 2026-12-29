

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QueueStatusLegacyDto(UniversalBaseModel):
    is_active: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isActive"),
        pydantic.Field(alias="isActive", description="Whether the queue is currently active (has running jobs)"),
    ]
    """
    Whether the queue is currently active (has running jobs)
    """

    is_paused: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isPaused"),
        pydantic.Field(alias="isPaused", description="Whether the queue is paused"),
    ]
    """
    Whether the queue is paused
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
