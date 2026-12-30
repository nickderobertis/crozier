

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiOnDeviceSmartHomeCapabilities(UniversalBaseModel):
    """
    Definitions of on-device Smart Home capabilities. Next ID: 2
    """

    is_on_device_smart_home_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOnDeviceSmartHomeSupported"),
        pydantic.Field(
            alias="isOnDeviceSmartHomeSupported", description="Master bit for on-device Smart Home features."
        ),
    ] = None
    """
    Master bit for on-device Smart Home features.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
