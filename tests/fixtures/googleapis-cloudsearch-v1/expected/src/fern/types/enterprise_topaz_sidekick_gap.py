

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnterpriseTopazSidekickGap(UniversalBaseModel):
    display_remaining_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayRemainingTime"),
        pydantic.Field(
            alias="displayRemainingTime", description="Localized time string in the format: 1 hour 15 minutes"
        ),
    ] = None
    """
    Localized time string in the format: 1 hour 15 minutes
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="Localized time string in the format:(Locale CZ) 8:30 odp."),
    ] = None
    """
    Localized time string in the format:(Locale CZ) 8:30 odp.
    """

    end_time_ms: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endTimeMs"), pydantic.Field(alias="endTimeMs")
    ] = None
    remaining_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remainingTime"), pydantic.Field(alias="remainingTime")
    ] = None
    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Localized time string in the format:(Locale CZ) 8:30 odp."),
    ] = None
    """
    Localized time string in the format:(Locale CZ) 8:30 odp.
    """

    start_time_ms: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startTimeMs"), pydantic.Field(alias="startTimeMs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
