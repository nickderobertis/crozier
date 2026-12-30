

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_type import BackendType
from .creation_policy import CreationPolicy
from .dev_environment_configuration_request_files_item import DevEnvironmentConfigurationRequestFilesItem
from .dev_environment_configuration_request_fleets_item import DevEnvironmentConfigurationRequestFleetsItem
from .dev_environment_configuration_request_ide import DevEnvironmentConfigurationRequestIde
from .dev_environment_configuration_request_idle_duration import DevEnvironmentConfigurationRequestIdleDuration
from .dev_environment_configuration_request_inactivity_duration import (
    DevEnvironmentConfigurationRequestInactivityDuration,
)
from .dev_environment_configuration_request_instances_item import DevEnvironmentConfigurationRequestInstancesItem
from .dev_environment_configuration_request_max_duration import DevEnvironmentConfigurationRequestMaxDuration
from .dev_environment_configuration_request_ports_item import DevEnvironmentConfigurationRequestPortsItem
from .dev_environment_configuration_request_retry import DevEnvironmentConfigurationRequestRetry
from .dev_environment_configuration_request_stop_duration import DevEnvironmentConfigurationRequestStopDuration
from .dev_environment_configuration_request_volumes_item import DevEnvironmentConfigurationRequestVolumesItem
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
from .task_configuration_request_files_item import TaskConfigurationRequestFilesItem
from .task_configuration_request_fleets_item import TaskConfigurationRequestFleetsItem
from .task_configuration_request_idle_duration import TaskConfigurationRequestIdleDuration
from .task_configuration_request_instances_item import TaskConfigurationRequestInstancesItem
from .task_configuration_request_max_duration import TaskConfigurationRequestMaxDuration
from .task_configuration_request_ports_item import TaskConfigurationRequestPortsItem
from .task_configuration_request_retry import TaskConfigurationRequestRetry
from .task_configuration_request_stop_duration import TaskConfigurationRequestStopDuration
from .task_configuration_request_volumes_item import TaskConfigurationRequestVolumesItem
from .utilization_policy_request import UtilizationPolicyRequest
from .vast_ai_profile_options import VastAiProfileOptions


class RunSpecRequestConfiguration_DevEnvironment(UniversalBaseModel):
    type: typing.Literal["dev-environment"] = "dev-environment"
    ide: typing.Optional[DevEnvironmentConfigurationRequestIde] = None
    version: typing.Optional[str] = None
    init: typing.Optional[typing.List[str]] = None
    inactivity_duration: typing.Optional[DevEnvironmentConfigurationRequestInactivityDuration] = None
    ports: typing.Optional[typing.List[DevEnvironmentConfigurationRequestPortsItem]] = None
    name: typing.Optional[str] = None
    image: typing.Optional[str] = None
    user: typing.Optional[str] = None
    privileged: typing.Optional[bool] = None
    entrypoint: typing.Optional[str] = None
    working_dir: typing.Optional[str] = None
    home_dir: typing.Optional[str] = None
    registry_auth: typing.Optional[RegistryAuthRequest] = None
    python: typing.Optional[PythonVersion] = None
    nvcc: typing.Optional[bool] = None
    single_branch: typing.Optional[bool] = None
    env: typing.Optional[Env] = None
    shell: typing.Optional[str] = None
    resources: typing.Optional[ResourcesSpecRequest] = None
    priority: typing.Optional[int] = None
    volumes: typing.Optional[typing.List[DevEnvironmentConfigurationRequestVolumesItem]] = None
    docker: typing.Optional[bool] = None
    repos: typing.Optional[typing.List[RepoSpecRequest]] = None
    files: typing.Optional[typing.List[DevEnvironmentConfigurationRequestFilesItem]] = None
    setup: typing.Optional[typing.List[str]] = None
    backends: typing.Optional[typing.List[BackendType]] = None
    regions: typing.Optional[typing.List[str]] = None
    availability_zones: typing.Optional[typing.List[str]] = None
    instance_types: typing.Optional[typing.List[str]] = None
    reservation: typing.Optional[str] = None
    spot_policy: typing.Optional[SpotPolicy] = None
    retry: typing.Optional[DevEnvironmentConfigurationRequestRetry] = None
    max_duration: typing.Optional[DevEnvironmentConfigurationRequestMaxDuration] = None
    stop_duration: typing.Optional[DevEnvironmentConfigurationRequestStopDuration] = None
    max_price: typing.Optional[float] = None
    creation_policy: typing.Optional[CreationPolicy] = None
    idle_duration: typing.Optional[DevEnvironmentConfigurationRequestIdleDuration] = None
    utilization_policy: typing.Optional[UtilizationPolicyRequest] = None
    startup_order: typing.Optional[StartupOrder] = None
    stop_criteria: typing.Optional[StopCriteria] = None
    schedule: typing.Optional[ScheduleRequest] = None
    fleets: typing.Optional[typing.List[DevEnvironmentConfigurationRequestFleetsItem]] = None
    instances: typing.Optional[typing.List[DevEnvironmentConfigurationRequestInstancesItem]] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    backend_options: typing.Optional[typing.List[VastAiProfileOptions]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunSpecRequestConfiguration_Task(UniversalBaseModel):
    type: typing.Literal["task"] = "task"
    nodes: typing.Optional[int] = None
    ports: typing.Optional[typing.List[TaskConfigurationRequestPortsItem]] = None
    commands: typing.Optional[typing.List[str]] = None
    name: typing.Optional[str] = None
    image: typing.Optional[str] = None
    user: typing.Optional[str] = None
    privileged: typing.Optional[bool] = None
    entrypoint: typing.Optional[str] = None
    working_dir: typing.Optional[str] = None
    home_dir: typing.Optional[str] = None
    registry_auth: typing.Optional[RegistryAuthRequest] = None
    python: typing.Optional[PythonVersion] = None
    nvcc: typing.Optional[bool] = None
    single_branch: typing.Optional[bool] = None
    env: typing.Optional[Env] = None
    shell: typing.Optional[str] = None
    resources: typing.Optional[ResourcesSpecRequest] = None
    priority: typing.Optional[int] = None
    volumes: typing.Optional[typing.List[TaskConfigurationRequestVolumesItem]] = None
    docker: typing.Optional[bool] = None
    repos: typing.Optional[typing.List[RepoSpecRequest]] = None
    files: typing.Optional[typing.List[TaskConfigurationRequestFilesItem]] = None
    setup: typing.Optional[typing.List[str]] = None
    backends: typing.Optional[typing.List[BackendType]] = None
    regions: typing.Optional[typing.List[str]] = None
    availability_zones: typing.Optional[typing.List[str]] = None
    instance_types: typing.Optional[typing.List[str]] = None
    reservation: typing.Optional[str] = None
    spot_policy: typing.Optional[SpotPolicy] = None
    retry: typing.Optional[TaskConfigurationRequestRetry] = None
    max_duration: typing.Optional[TaskConfigurationRequestMaxDuration] = None
    stop_duration: typing.Optional[TaskConfigurationRequestStopDuration] = None
    max_price: typing.Optional[float] = None
    creation_policy: typing.Optional[CreationPolicy] = None
    idle_duration: typing.Optional[TaskConfigurationRequestIdleDuration] = None
    utilization_policy: typing.Optional[UtilizationPolicyRequest] = None
    startup_order: typing.Optional[StartupOrder] = None
    stop_criteria: typing.Optional[StopCriteria] = None
    schedule: typing.Optional[ScheduleRequest] = None
    fleets: typing.Optional[typing.List[TaskConfigurationRequestFleetsItem]] = None
    instances: typing.Optional[typing.List[TaskConfigurationRequestInstancesItem]] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    backend_options: typing.Optional[typing.List[VastAiProfileOptions]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunSpecRequestConfiguration_Service(UniversalBaseModel):
    type: typing.Literal["service"] = "service"
    port: ServiceConfigurationRequestPort
    gateway: typing.Optional[ServiceConfigurationRequestGateway] = None
    strip_prefix: typing.Optional[bool] = None
    model: typing.Optional[ServiceConfigurationRequestModel] = None
    https: typing.Optional[ServiceConfigurationRequestHttps] = None
    auth: typing.Optional[bool] = None
    scaling: typing.Optional[ScalingSpecRequest] = None
    rate_limits: typing.Optional[typing.List[RateLimitRequest]] = None
    probes: typing.Optional[typing.List[ProbeConfigRequest]] = None
    replicas: typing.Optional[ServiceConfigurationRequestReplicas] = None
    router: typing.Optional[SgLangServiceRouterConfigRequest] = None
    commands: typing.Optional[typing.List[str]] = None
    name: typing.Optional[str] = None
    image: typing.Optional[str] = None
    user: typing.Optional[str] = None
    privileged: typing.Optional[bool] = None
    entrypoint: typing.Optional[str] = None
    working_dir: typing.Optional[str] = None
    home_dir: typing.Optional[str] = None
    registry_auth: typing.Optional[RegistryAuthRequest] = None
    python: typing.Optional[PythonVersion] = None
    nvcc: typing.Optional[bool] = None
    single_branch: typing.Optional[bool] = None
    env: typing.Optional[Env] = None
    shell: typing.Optional[str] = None
    resources: typing.Optional[ResourcesSpecRequest] = None
    priority: typing.Optional[int] = None
    volumes: typing.Optional[typing.List[ServiceConfigurationRequestVolumesItem]] = None
    docker: typing.Optional[bool] = None
    repos: typing.Optional[typing.List[RepoSpecRequest]] = None
    files: typing.Optional[typing.List[ServiceConfigurationRequestFilesItem]] = None
    setup: typing.Optional[typing.List[str]] = None
    backends: typing.Optional[typing.List[BackendType]] = None
    regions: typing.Optional[typing.List[str]] = None
    availability_zones: typing.Optional[typing.List[str]] = None
    instance_types: typing.Optional[typing.List[str]] = None
    reservation: typing.Optional[str] = None
    spot_policy: typing.Optional[SpotPolicy] = None
    retry: typing.Optional[ServiceConfigurationRequestRetry] = None
    max_duration: typing.Optional[ServiceConfigurationRequestMaxDuration] = None
    stop_duration: typing.Optional[ServiceConfigurationRequestStopDuration] = None
    max_price: typing.Optional[float] = None
    creation_policy: typing.Optional[CreationPolicy] = None
    idle_duration: typing.Optional[ServiceConfigurationRequestIdleDuration] = None
    utilization_policy: typing.Optional[UtilizationPolicyRequest] = None
    startup_order: typing.Optional[StartupOrder] = None
    stop_criteria: typing.Optional[StopCriteria] = None
    schedule: typing.Optional[ScheduleRequest] = None
    fleets: typing.Optional[typing.List[ServiceConfigurationRequestFleetsItem]] = None
    instances: typing.Optional[typing.List[ServiceConfigurationRequestInstancesItem]] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    backend_options: typing.Optional[typing.List[VastAiProfileOptions]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RunSpecRequestConfiguration = typing_extensions.Annotated[
    typing.Union[
        RunSpecRequestConfiguration_DevEnvironment,
        RunSpecRequestConfiguration_Task,
        RunSpecRequestConfiguration_Service,
    ],
    pydantic.Field(discriminator="type"),
]
