

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiBluetoothCapabilities(UniversalBaseModel):
    """
    Bluetooth capabilities related to usage of a feature.
    """

    is_bluetooth_connected_profile_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBluetoothConnectedProfileRequired"),
        pydantic.Field(
            alias="isBluetoothConnectedProfileRequired",
            description="If this surface needs to bluetooth pair a phone before using a feature.",
        ),
    ] = None
    """
    If this surface needs to bluetooth pair a phone before using a feature.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
