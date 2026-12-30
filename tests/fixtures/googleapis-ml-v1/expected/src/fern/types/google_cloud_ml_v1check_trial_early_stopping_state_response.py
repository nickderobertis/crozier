

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1CheckTrialEarlyStoppingStateResponse(UniversalBaseModel):
    """
    The message will be placed in the response field of a completed google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="The time at which operation processing completed."),
    ] = None
    """
    The time at which operation processing completed.
    """

    should_stop: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldStop"),
        pydantic.Field(alias="shouldStop", description="True if the Trial should stop."),
    ] = None
    """
    True if the Trial should stop.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="The time at which the operation was started."),
    ] = None
    """
    The time at which the operation was started.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
