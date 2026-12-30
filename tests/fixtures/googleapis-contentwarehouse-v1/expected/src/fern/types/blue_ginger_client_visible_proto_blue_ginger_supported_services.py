

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blue_ginger_client_visible_proto_blue_ginger_supported_services_blue_ginger_module import (
    BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModule,
)


class BlueGingerClientVisibleProtoBlueGingerSupportedServices(UniversalBaseModel):
    """
    Information to indicate BG availability for businesses. This message is filled from Topic Server and stored in the GSR in Superroot.
    """

    modules: typing.Optional[typing.List[BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModule]] = (
        pydantic.Field(default=None)
    )
    """
    List of supported modules for a business.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
