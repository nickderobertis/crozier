

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiVolumeProperties(UniversalBaseModel):
    default_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="defaultVolumePercentage"),
        pydantic.Field(alias="defaultVolumePercentage", description="The volume percentages for spelled out values."),
    ] = None
    """
    The volume percentages for spelled out values.
    """

    high_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="highVolumePercentage"), pydantic.Field(alias="highVolumePercentage")
    ] = None
    level_step_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="levelStepSize"),
        pydantic.Field(alias="levelStepSize", description="The number of levels to move for a step."),
    ] = None
    """
    The number of levels to move for a step.
    """

    low_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lowVolumePercentage"), pydantic.Field(alias="lowVolumePercentage")
    ] = None
    maximum_volume_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maximumVolumeLevel"),
        pydantic.Field(alias="maximumVolumeLevel", description="The max number of volume levels the client supports."),
    ] = None
    """
    The max number of volume levels the client supports.
    """

    medium_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mediumVolumePercentage"),
        pydantic.Field(alias="mediumVolumePercentage"),
    ] = None
    very_high_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="veryHighVolumePercentage"),
        pydantic.Field(alias="veryHighVolumePercentage"),
    ] = None
    very_low_volume_percentage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="veryLowVolumePercentage"),
        pydantic.Field(alias="veryLowVolumePercentage"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
