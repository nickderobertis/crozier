

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId


class AssistantApiCoreTypesDeviceUserIdentity(UniversalBaseModel):
    """
    LINT.IfChange
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="The identifier of the device."),
    ] = None
    """
    The identifier of the device.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(alias="gaiaId", description="The identifier of the user."),
    ] = None
    """
    The identifier of the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
