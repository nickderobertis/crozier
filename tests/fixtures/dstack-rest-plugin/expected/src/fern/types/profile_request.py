

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_type import BackendType
from .creation_policy import CreationPolicy
from .profile_request_fleets_item import ProfileRequestFleetsItem
from .profile_request_idle_duration import ProfileRequestIdleDuration
from .profile_request_instances_item import ProfileRequestInstancesItem
from .profile_request_max_duration import ProfileRequestMaxDuration
from .profile_request_retry import ProfileRequestRetry
from .profile_request_stop_duration import ProfileRequestStopDuration
from .schedule_request import ScheduleRequest
from .spot_policy import SpotPolicy
from .startup_order import StartupOrder
from .stop_criteria import StopCriteria
from .utilization_policy_request import UtilizationPolicyRequest
from .vast_ai_profile_options import VastAiProfileOptions


class ProfileRequest(UniversalBaseModel):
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

    reservation: typing.Optional[str] = pydantic.Field(default=None)
    """
    The existing reservation to use for instance provisioning. Supports AWS Capacity Reservations, AWS Capacity Blocks, and GCP reservations
    """

    spot_policy: typing.Optional[SpotPolicy] = pydantic.Field(default=None)
    """
    The policy for provisioning spot or on-demand instances: `spot`, `on-demand`, `auto`. Defaults to `on-demand`
    """

    retry: typing.Optional[ProfileRequestRetry] = pydantic.Field(default=None)
    """
    The policy for resubmitting the run. Defaults to `false`
    """

    max_duration: typing.Optional[ProfileRequestMaxDuration] = pydantic.Field(default=None)
    """
    The maximum duration of a run (e.g., `2h`, `1d`, etc) in a running state, excluding provisioning and pulling. After it elapses, the run is automatically stopped. Use `off` for unlimited duration. Defaults to `off`
    """

    stop_duration: typing.Optional[ProfileRequestStopDuration] = pydantic.Field(default=None)
    """
    The maximum duration of a run graceful stopping. After it elapses, the run is automatically forced stopped. This includes force detaching volumes used by the run. Use `off` for unlimited duration. Defaults to `5m`
    """

    max_price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The maximum instance price per hour, in dollars
    """

    creation_policy: typing.Optional[CreationPolicy] = pydantic.Field(default=None)
    """
    The policy for using instances from fleets: `reuse`, `reuse-or-create`. Defaults to `reuse-or-create`
    """

    idle_duration: typing.Optional[ProfileRequestIdleDuration] = pydantic.Field(default=None)
    """
    Time to wait before terminating idle instances. When the run reuses an existing fleet instance, the fleet's `idle_duration` applies. When the run provisions a new instance, the shorter of the fleet's and run's values is used. Defaults to `5m` for runs and `3d` for fleets. Use `off` for unlimited duration. Only applied for VM-based backends
    """

    utilization_policy: typing.Optional[UtilizationPolicyRequest] = pydantic.Field(default=None)
    """
    Run termination policy based on utilization
    """

    startup_order: typing.Optional[StartupOrder] = pydantic.Field(default=None)
    """
    The order in which master and workers jobs are started: `any`, `master-first`, `workers-first`. Defaults to `any`
    """

    stop_criteria: typing.Optional[StopCriteria] = pydantic.Field(default=None)
    """
    The criteria determining when a multi-node run should be considered finished: `all-done`, `master-done`. Defaults to `all-done`
    """

    schedule: typing.Optional[ScheduleRequest] = pydantic.Field(default=None)
    """
    The schedule for starting the run at specified time
    """

    fleets: typing.Optional[typing.List[ProfileRequestFleetsItem]] = pydantic.Field(default=None)
    """
    The fleets considered for reuse. For fleets owned by the current project, specify fleet names. For imported fleets, specify `<project name>/<fleet name>`
    """

    instances: typing.Optional[typing.List[ProfileRequestInstancesItem]] = pydantic.Field(default=None)
    """
    The specific fleet instances to consider for reuse. Each value can be an instance name string, or an object with `name`, `hostname`, or `fleet` and `instance`. When set, the run is only placed on matching existing instances.
    """

    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The custom tags to associate with the resource. The tags are also propagated to the underlying backend resources. If there is a conflict with backend-level tags, does not override them
    """

    backend_options: typing.Optional[typing.List[VastAiProfileOptions]] = pydantic.Field(default=None)
    """
    Backend-specific options, applied only to offers from that backend
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the profile that can be passed as `--profile` to `dstack apply`
    """

    default: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to true, `dstack apply` will use this profile by default.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
