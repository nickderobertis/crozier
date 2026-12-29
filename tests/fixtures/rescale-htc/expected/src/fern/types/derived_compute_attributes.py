

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DerivedComputeAttributes(UniversalBaseModel):
    architecture: typing.Optional[str] = pydantic.Field(default=None)
    """
    The CPU architecture of the environment.
    """

    v_cp_us: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="vCPUs"),
        pydantic.Field(alias="vCPUs", description="The number of virtual CPU cores allocated to the environment."),
    ] = None
    """
    The number of virtual CPU cores allocated to the environment.
    """

    memory: typing.Optional[float] = pydantic.Field(default=None)
    """
    The total memory available in the compute environment.
    """

    swap: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If swap is enabled for the node pool. Only for GCP
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
