

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_estimate_label import ResourceEstimateLabel


class ResourceEstimate(UniversalBaseModel):
    """
    Numbers derived from the specification and the shapes; nothing here was measured.
    """

    bias_bytes: int
    label: typing.Optional[ResourceEstimateLabel] = None
    mac_per_sample: int
    sparsity: typing.Optional[str] = None
    state_bytes: int
    table_bytes: int
    table_lookups_per_sample: int
    weight_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
