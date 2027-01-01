

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_configuration_synchronization import HaConfigurationsGroupConfigurationSynchronization
from .ha_configurations_group_election_option import HaConfigurationsGroupElectionOption
from .ha_configurations_group_ha import HaConfigurationsGroupHa
from .ha_configurations_group_mode import HaConfigurationsGroupMode
from .ha_configurations_group_monitoring import HaConfigurationsGroupMonitoring
from .ha_configurations_group_state_synchronization import HaConfigurationsGroupStateSynchronization


class HaConfigurationsGroup(UniversalBaseModel):
    group_id: str = pydantic.Field()
    """
    HA group ID (auto-assigned if not provided)
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA group description
    """

    configuration_synchronization: typing.Optional[HaConfigurationsGroupConfigurationSynchronization] = pydantic.Field(
        default=None
    )
    """
    Configuration synchronization settings
    """

    ha: typing.Optional[HaConfigurationsGroupHa] = pydantic.Field(default=None)
    """
    HA profile settings
    """

    election_option: HaConfigurationsGroupElectionOption
    peer_ip: str = pydantic.Field()
    """
    Peer HA1 IP address
    """

    peer_ip_backup: typing.Optional[str] = pydantic.Field(default=None)
    """
    Peer HA1 backup IP address
    """

    peer_serial: str = pydantic.Field()
    """
    Serial number of the HA peer
    """

    state_synchronization: typing.Optional[HaConfigurationsGroupStateSynchronization] = None
    mode: HaConfigurationsGroupMode = pydantic.Field()
    """
    HA mode (active_passive or active_active, mutually exclusive)
    """

    monitoring: typing.Optional[HaConfigurationsGroupMonitoring] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
