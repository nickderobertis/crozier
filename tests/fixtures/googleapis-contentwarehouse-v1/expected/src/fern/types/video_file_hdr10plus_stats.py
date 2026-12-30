

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileHdr10PlusStats(UniversalBaseModel):
    """
    Stats on HDR10+ (SMPTE 2094-40:2016 standard) over video frames.
    """

    application_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="applicationVersion"),
        pydantic.Field(
            alias="applicationVersion", description="Application version is set to max version over all frames."
        ),
    ] = None
    """
    Application version is set to max version over all frames.
    """

    average_targeted_system_display_maximum_luminance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageTargetedSystemDisplayMaximumLuminance"),
        pydantic.Field(
            alias="averageTargetedSystemDisplayMaximumLuminance",
            description="The average of the nominal maximum display luminance of the targeted system display over all frames.",
        ),
    ] = None
    """
    The average of the nominal maximum display luminance of the targeted system display over all frames.
    """

    mastering_display_actual_peak_luminance_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="masteringDisplayActualPeakLuminanceFlag"),
        pydantic.Field(
            alias="masteringDisplayActualPeakLuminanceFlag", description="This flag is set if any frame has it."
        ),
    ] = None
    """
    This flag is set if any frame has it.
    """

    max_num_windows: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxNumWindows"), pydantic.Field(alias="maxNumWindows")
    ] = None
    targeted_system_display_actual_peak_luminance_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="targetedSystemDisplayActualPeakLuminanceFlag"),
        pydantic.Field(
            alias="targetedSystemDisplayActualPeakLuminanceFlag", description="This flag is set if any frame has it."
        ),
    ] = None
    """
    This flag is set if any frame has it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
