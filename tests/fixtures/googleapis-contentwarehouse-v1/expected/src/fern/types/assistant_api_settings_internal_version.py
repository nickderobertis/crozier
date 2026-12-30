

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsInternalVersion(UniversalBaseModel):
    """
    Represents a version of a specifit setting, e.g. DeviceSettings.
    """

    generation_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="generationTime"),
        pydantic.Field(alias="generationTime", description="Contains the timestamp when this version was generated."),
    ] = None
    """
    Contains the timestamp when this version was generated.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Integer value of the version, it is a monotonically increasing number and starts at 0. On every update it is incremented by 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
