

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_version import PythonVersion
from .range_int import RangeInt
from .replica_group_router_config_request import ReplicaGroupRouterConfigRequest
from .resources_spec_request import ResourcesSpecRequest
from .scaling_spec_request import ScalingSpecRequest
from .spot_policy import SpotPolicy


class ReplicaGroupRequest(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the replica group. If not provided, defaults to '0', '1', etc. based on position.
    """

    count: RangeInt = pydantic.Field()
    """
    The number of replicas. Can be a number (e.g. `2`) or a range (`0..4` or `1..8`). If it's a range, the `scaling` property is required
    """

    scaling: typing.Optional[ScalingSpecRequest] = pydantic.Field(default=None)
    """
    The auto-scaling rules. Required if `count` is set to a range
    """

    resources: typing.Optional[ResourcesSpecRequest] = pydantic.Field(default=None)
    """
    The resources requirements for replicas in this group
    """

    spot_policy: typing.Optional[SpotPolicy] = pydantic.Field(default=None)
    """
    The policy for provisioning spot or on-demand instances for replicas in this group: `spot`, `on-demand`, `auto`
    """

    reservation: typing.Optional[str] = pydantic.Field(default=None)
    """
    The existing reservation to use for replicas in this group. Supports AWS Capacity Reservations, AWS Capacity Blocks, and GCP reservations
    """

    commands: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The shell commands to run for replicas in this group
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Docker image to run for replicas in this group. Mutually exclusive with group-level `docker` and `python`.
    """

    python: typing.Optional[PythonVersion] = pydantic.Field(default=None)
    """
    The major version of Python for replicas in this group. Mutually exclusive with group-level `image` and `docker`.
    """

    nvcc: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use the image with NVIDIA CUDA Compiler (NVCC) included for replicas in this group. Mutually exclusive with group-level `docker`.
    """

    docker: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use the docker-in-docker image for this group (injects `start-dockerd` and runs privileged). Mutually exclusive with group-level `image`, `python`, and `nvcc`.
    """

    privileged: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Run replicas in this group in privileged mode.
    """

    router: typing.Optional[ReplicaGroupRouterConfigRequest] = pydantic.Field(default=None)
    """
    When set, replicas in this group run the in-service HTTP router (e.g. SGLang).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
