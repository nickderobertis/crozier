

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaDeeplinkInfoTimeWindow(UniversalBaseModel):
    """
    Represents a time window expressed as a time range.
    """

    end_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimestamp"),
        pydantic.Field(alias="endTimestamp", description="Time in seconds since epoch."),
    ] = None
    """
    Time in seconds since epoch.
    """

    start_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimestamp"),
        pydantic.Field(alias="startTimestamp", description="Time in seconds since epoch."),
    ] = None
    """
    Time in seconds since epoch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
