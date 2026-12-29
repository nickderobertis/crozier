

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .derived_compute_attributes import DerivedComputeAttributes


class HtcComputeEnvironment(UniversalBaseModel):
    derived: typing.Optional[DerivedComputeAttributes] = pydantic.Field(default=None)
    """
    This nested object provides detailed information about the compute resources allocated to the environment, aiding users in understanding the capabilities specifically of the `machineType`.
    """

    machine_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="machineType"),
        pydantic.Field(alias="machineType", description="The CSP-specific name for the instance type."),
    ] = None
    """
    The CSP-specific name for the instance type.
    """

    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    The instance priority type. "ON_DEMAND_ECONOMY" for spot instances, "ON_DEMAND_PRIORITY" for on-demand instances. Spot instances ("ON_DEMAND_ECONOMY") offer cost savings but less reliability compared to on-demand instances.
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    The CSP-specific region where the job will run. Selecting a region close to data sources or users can reduce latency.
    """

    compute_scaling_policy: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="computeScalingPolicy"),
        pydantic.Field(
            alias="computeScalingPolicy",
            description='The autoscaling profile used in the environment. Relevant only for GCP environments. "BALANCED" is the default. "OPTIMIZE-UTILIZATION" aggressively scales down clusters, optimizing for batch workloads with less sensitivity to start-up latency.',
        ),
    ] = None
    """
    The autoscaling profile used in the environment. Relevant only for GCP environments. "BALANCED" is the default. "OPTIMIZE-UTILIZATION" aggressively scales down clusters, optimizing for batch workloads with less sensitivity to start-up latency.
    """

    hyperthreading: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if simultaneous multithreading (SMT) is enabled. Affects performance for tasks that may not benefit from parallelism. Useful for understanding the nature of CPU allocation for high-performance tasks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
