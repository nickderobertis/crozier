

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_date_time import AssistantApiDateTime


class AssistantApiDateTimeRange(UniversalBaseModel):
    """
    A representation of a range of time with start and end datetime specified.
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[AssistantApiDateTime],
        FieldMetadata(alias="endDate"),
        pydantic.Field(alias="endDate", description="End date of the range."),
    ] = None
    """
    End date of the range.
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[AssistantApiDateTime],
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description="Start date of the range."),
    ] = None
    """
    Start date of the range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
