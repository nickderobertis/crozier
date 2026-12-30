

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .periodic_timer_source_info import PeriodicTimerSourceInfo
from .role_sink_info import RoleSinkInfo


class PeriodicTimerProperties(UniversalBaseModel):
    """
    Periodic timer trigger properties.
    """

    custom_context_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customContextTag"),
        pydantic.Field(
            alias="customContextTag",
            description="A custom context tag typically used to correlate the trigger against its usage. For example, if a periodic timer trigger is intended for certain specific IoT modules in the device, the tag can be the name or the image URL of the module.",
        ),
    ] = None
    """
    A custom context tag typically used to correlate the trigger against its usage. For example, if a periodic timer trigger is intended for certain specific IoT modules in the device, the tag can be the name or the image URL of the module.
    """

    sink_info: typing_extensions.Annotated[
        RoleSinkInfo, FieldMetadata(alias="sinkInfo"), pydantic.Field(alias="sinkInfo")
    ]
    source_info: typing_extensions.Annotated[
        PeriodicTimerSourceInfo, FieldMetadata(alias="sourceInfo"), pydantic.Field(alias="sourceInfo")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
