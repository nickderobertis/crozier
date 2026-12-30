

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiOnDeviceStorageCapabilities(UniversalBaseModel):
    """
    The on-device storage capabilities found on the device.
    """

    is_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSupported"),
        pydantic.Field(alias="isSupported", description="Determines if an on-device storage is supported."),
    ] = None
    """
    Determines if an on-device storage is supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
