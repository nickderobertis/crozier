

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ha_configurations_group_state_synchronization_ha2keep_alive import (
    HaConfigurationsGroupStateSynchronizationHa2KeepAlive,
)
from .ha_configurations_group_state_synchronization_transport import HaConfigurationsGroupStateSynchronizationTransport


class HaConfigurationsGroupStateSynchronization(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable session synchronization
    """

    transport: typing.Optional[HaConfigurationsGroupStateSynchronizationTransport] = pydantic.Field(default=None)
    """
    Session synchronization transport
    """

    ha2keep_alive: typing_extensions.Annotated[
        typing.Optional[HaConfigurationsGroupStateSynchronizationHa2KeepAlive],
        FieldMetadata(alias="ha2_keep_alive"),
        pydantic.Field(alias="ha2_keep_alive"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
