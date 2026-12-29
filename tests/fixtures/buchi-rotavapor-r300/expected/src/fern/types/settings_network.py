

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsNetwork(UniversalBaseModel):
    """
    Network settings.
    """

    dhcp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use DHCP instead of fixed IP configuration.
    """

    ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    Device IP address.
    """

    subnet: typing.Optional[str] = pydantic.Field(default=None)
    """
    Network mask.
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default gateway address.
    """

    dns: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary DNS server address.
    """

    cloud_ip: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudIp"),
        pydantic.Field(alias="cloudIp", description="Cloud Server IP address."),
    ] = None
    """
    Cloud Server IP address.
    """

    cloud_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="cloudEnabled"),
        pydantic.Field(alias="cloudEnabled", description="Use BUCHI cloud instead of custom cloud."),
    ] = None
    """
    Use BUCHI cloud instead of custom cloud.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
