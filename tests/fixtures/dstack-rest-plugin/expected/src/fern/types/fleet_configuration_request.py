

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_type import BackendType
from .env import Env
from .fleet_configuration_request_blocks import FleetConfigurationRequestBlocks
from .fleet_configuration_request_idle_duration import FleetConfigurationRequestIdleDuration
from .fleet_configuration_request_nodes import FleetConfigurationRequestNodes
from .fleet_configuration_request_retry import FleetConfigurationRequestRetry
from .fleet_configuration_request_type import FleetConfigurationRequestType
from .instance_group_placement import InstanceGroupPlacement
from .resources_spec_request import ResourcesSpecRequest
from .spot_policy import SpotPolicy
from .ssh_params_request import SshParamsRequest
from .vast_ai_profile_options import VastAiProfileOptions


class FleetConfigurationRequest(UniversalBaseModel):
    type: typing.Optional[FleetConfigurationRequestType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The fleet name
    """

    placement: typing.Optional[InstanceGroupPlacement] = pydantic.Field(default=None)
    """
    The placement of instances: `any` or `cluster`
    """

    blocks: typing.Optional[FleetConfigurationRequestBlocks] = pydantic.Field(default=None)
    """
    The amount of blocks to split the instance into, a number or `auto`. `auto` means as many as possible. The number of GPUs and CPUs must be divisible by the number of blocks. Defaults to `1`, i.e. do not split
    """

    nodes: typing.Optional[FleetConfigurationRequestNodes] = pydantic.Field(default=None)
    """
    The number of instances
    """

    reservation: typing.Optional[str] = pydantic.Field(default=None)
    """
    The existing reservation to use for instance provisioning. Supports AWS Capacity Reservations, AWS Capacity Blocks, and GCP reservations
    """

    resources: typing.Optional[ResourcesSpecRequest] = pydantic.Field(default=None)
    """
    The resources requirements
    """

    backends: typing.Optional[typing.List[BackendType]] = pydantic.Field(default=None)
    """
    The backends to consider for provisioning (e.g., `[aws, gcp]`)
    """

    regions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The regions to consider for provisioning (e.g., `[eu-west-1, us-west4, westeurope]`)
    """

    availability_zones: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The availability zones to consider for provisioning (e.g., `[eu-west-1a, us-west4-a]`)
    """

    instance_types: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The cloud-specific instance types to consider for provisioning (e.g., `[g6e.24xlarge, n1-standard-4]`)
    """

    spot_policy: typing.Optional[SpotPolicy] = pydantic.Field(default=None)
    """
    The policy for provisioning spot or on-demand instances: `spot`, `on-demand`, `auto`. Defaults to `on-demand`
    """

    retry: typing.Optional[FleetConfigurationRequestRetry] = pydantic.Field(default=None)
    """
    The policy for provisioning retry. Defaults to `false`
    """

    max_price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The maximum instance price per hour, in dollars
    """

    idle_duration: typing.Optional[FleetConfigurationRequestIdleDuration] = pydantic.Field(default=None)
    """
    Time to wait before terminating idle instances. Instances are not terminated if the fleet is already at `nodes.min`. Defaults to `5m` for runs and `3d` for fleets. Use `off` for unlimited duration
    """

    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The custom tags to associate with the resource. The tags are also propagated to the underlying backend resources. If there is a conflict with backend-level tags, does not override them
    """

    backend_options: typing.Optional[typing.List[VastAiProfileOptions]] = pydantic.Field(default=None)
    """
    Backend-specific options, applied only to offers from that backend
    """

    ssh_config: typing.Optional[SshParamsRequest] = pydantic.Field(default=None)
    """
    The parameters for adding instances via SSH
    """

    env: typing.Optional[Env] = pydantic.Field(default=None)
    """
    The mapping or the list of environment variables
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
