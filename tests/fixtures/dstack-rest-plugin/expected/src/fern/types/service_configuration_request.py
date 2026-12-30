

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_type import BackendType
from .creation_policy import CreationPolicy
from .env import Env
from .probe_config_request import ProbeConfigRequest
from .python_version import PythonVersion
from .rate_limit_request import RateLimitRequest
from .registry_auth_request import RegistryAuthRequest
from .repo_spec_request import RepoSpecRequest
from .resources_spec_request import ResourcesSpecRequest
from .scaling_spec_request import ScalingSpecRequest
from .schedule_request import ScheduleRequest
from .service_configuration_request_files_item import ServiceConfigurationRequestFilesItem
from .service_configuration_request_fleets_item import ServiceConfigurationRequestFleetsItem
from .service_configuration_request_gateway import ServiceConfigurationRequestGateway
from .service_configuration_request_https import ServiceConfigurationRequestHttps
from .service_configuration_request_idle_duration import ServiceConfigurationRequestIdleDuration
from .service_configuration_request_instances_item import ServiceConfigurationRequestInstancesItem
from .service_configuration_request_max_duration import ServiceConfigurationRequestMaxDuration
from .service_configuration_request_model import ServiceConfigurationRequestModel
from .service_configuration_request_port import ServiceConfigurationRequestPort
from .service_configuration_request_replicas import ServiceConfigurationRequestReplicas
from .service_configuration_request_retry import ServiceConfigurationRequestRetry
from .service_configuration_request_stop_duration import ServiceConfigurationRequestStopDuration
from .service_configuration_request_volumes_item import ServiceConfigurationRequestVolumesItem
from .sg_lang_service_router_config_request import SgLangServiceRouterConfigRequest
from .spot_policy import SpotPolicy
from .startup_order import StartupOrder
from .stop_criteria import StopCriteria
from .utilization_policy_request import UtilizationPolicyRequest
from .vast_ai_profile_options import VastAiProfileOptions


class ServiceConfigurationRequest(UniversalBaseModel):
    port: ServiceConfigurationRequestPort = pydantic.Field()
    """
    The port the application listens on
    """

    gateway: typing.Optional[ServiceConfigurationRequestGateway] = pydantic.Field(default=None)
    """
    The name of the gateway. Specify boolean `false` to run without a gateway. Specify boolean `true` to run with the default gateway. Omit to run with the default gateway if there is one, or without a gateway otherwise
    """

    strip_prefix: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Strip the `/proxy/services/<project name>/<run name>/` path prefix when forwarding requests to the service. Only takes effect when running the service without a gateway
    """

    model: typing.Optional[ServiceConfigurationRequestModel] = pydantic.Field(default=None)
    """
    Mapping of the model for the OpenAI-compatible endpoint provided by `dstack`. Can be a full model format definition or just a model name. If it's a name, the service is expected to expose an OpenAI-compatible API at the `/v1` path
    """

    https: typing.Optional[ServiceConfigurationRequestHttps] = pydantic.Field(default=None)
    """
    Enable HTTPS if running with a gateway. Set to `auto` to determine automatically based on gateway configuration. Defaults to `true`
    """

    auth: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable the authorization
    """

    scaling: typing.Optional[ScalingSpecRequest] = pydantic.Field(default=None)
    """
    The auto-scaling rules. Required if `replicas` is set to a range
    """

    rate_limits: typing.Optional[typing.List[RateLimitRequest]] = pydantic.Field(default=None)
    """
    Rate limiting rules
    """

    probes: typing.Optional[typing.List[ProbeConfigRequest]] = pydantic.Field(default=None)
    """
    The list of probes to determine service health. If `model` is set, defaults to a `/v1/chat/completions` probe. Set explicitly to override
    """

    replicas: typing.Optional[ServiceConfigurationRequestReplicas] = pydantic.Field(default=None)
    """
    The number of replicas or a list of replica groups. Can be an integer (e.g., `2`), a range (e.g., `0..4`), or a list of replica groups. Each replica group defines replicas with shared configuration (commands, resources, scaling). When `replicas` is a list of replica groups, top-level `scaling`, `commands`, and `resources` are not allowed and must be specified in each replica group instead. 
    """

    router: typing.Optional[SgLangServiceRouterConfigRequest] = pydantic.Field(default=None)
    """
    Router configuration for the service. Requires a gateway with matching router enabled. 
    """

    commands: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The shell commands to run
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The run name. If not specified, a random name is generated
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Docker image to run
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user inside the container, `user_name_or_id[:group_name_or_id]` (e.g., `ubuntu`, `1000:1000`). Defaults to the default user from the `image`
    """

    privileged: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Run the container in privileged mode
    """

    entrypoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Docker entrypoint
    """

    working_dir: typing.Optional[str] = pydantic.Field(default=None)
    """
    The absolute path to the working directory inside the container. Defaults to the `image`'s default working directory
    """

    home_dir: typing.Optional[str] = None
    registry_auth: typing.Optional[RegistryAuthRequest] = pydantic.Field(default=None)
    """
    Credentials for pulling a private Docker image
    """

    python: typing.Optional[PythonVersion] = pydantic.Field(default=None)
    """
    The major version of Python. Mutually exclusive with `image` and `docker`
    """

    nvcc: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use image with NVIDIA CUDA Compiler (NVCC) included. Mutually exclusive with `image` and `docker`
    """

    single_branch: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to clone and track only the current branch or all remote branches. Relevant only when using remote Git repos. Defaults to `false` for dev environments and to `true` for tasks and services
    """

    env: typing.Optional[Env] = pydantic.Field(default=None)
    """
    The mapping or the list of environment variables
    """

    shell: typing.Optional[str] = pydantic.Field(default=None)
    """
    The shell used to run commands. Allowed values are `sh`, `bash`, or an absolute path, e.g., `/usr/bin/zsh`. Defaults to `/bin/sh` if the `image` is specified, `/bin/bash` otherwise
    """

    resources: typing.Optional[ResourcesSpecRequest] = pydantic.Field(default=None)
    """
    The resources requirements to run the configuration
    """

    priority: typing.Optional[int] = pydantic.Field(default=None)
    """
    The priority of the run, an integer between `0` and `100`. `dstack` tries to provision runs with higher priority first. Defaults to `0`
    """

    volumes: typing.Optional[typing.List[ServiceConfigurationRequestVolumesItem]] = pydantic.Field(default=None)
    """
    The volumes mount points
    """

    docker: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use Docker inside the container. Mutually exclusive with `image`, `python`, and `nvcc`. Overrides `privileged`
    """

    repos: typing.Optional[typing.List[RepoSpecRequest]] = pydantic.Field(default=None)
    """
    The list of Git repos
    """

    files: typing.Optional[typing.List[ServiceConfigurationRequestFilesItem]] = pydantic.Field(default=None)
    """
    The local to container file path mappings
    """

    setup: typing.Optional[typing.List[str]] = None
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

    retry: typing.Optional[ServiceConfigurationRequestRetry] = pydantic.Field(default=None)
    """
    The policy for resubmitting the run. Defaults to `false`
    """

    max_duration: typing.Optional[ServiceConfigurationRequestMaxDuration] = pydantic.Field(default=None)
    """
    The maximum duration of a run (e.g., `2h`, `1d`, etc) in a running state, excluding provisioning and pulling. After it elapses, the run is automatically stopped. Use `off` for unlimited duration. Defaults to `off`
    """

    stop_duration: typing.Optional[ServiceConfigurationRequestStopDuration] = pydantic.Field(default=None)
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

    idle_duration: typing.Optional[ServiceConfigurationRequestIdleDuration] = pydantic.Field(default=None)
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

    fleets: typing.Optional[typing.List[ServiceConfigurationRequestFleetsItem]] = pydantic.Field(default=None)
    """
    The fleets considered for reuse. For fleets owned by the current project, specify fleet names. For imported fleets, specify `<project name>/<fleet name>`
    """

    instances: typing.Optional[typing.List[ServiceConfigurationRequestInstancesItem]] = pydantic.Field(default=None)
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
