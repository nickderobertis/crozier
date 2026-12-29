

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network_adapter import NetworkAdapter


class NetworkSettingsProperties(UniversalBaseModel):
    """
    The properties of network settings.
    """

    network_adapters: typing_extensions.Annotated[
        typing.Optional[typing.List[NetworkAdapter]],
        FieldMetadata(alias="networkAdapters"),
        pydantic.Field(alias="networkAdapters", description="The network adapter list on the device."),
    ] = None
    """
    The network adapter list on the device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
