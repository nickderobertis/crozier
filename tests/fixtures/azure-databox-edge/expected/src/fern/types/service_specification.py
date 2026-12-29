

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metric_specification_v1 import MetricSpecificationV1


class ServiceSpecification(UniversalBaseModel):
    """
    Service specification.
    """

    metric_specifications: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricSpecificationV1]],
        FieldMetadata(alias="metricSpecifications"),
        pydantic.Field(alias="metricSpecifications", description="Metric specification as defined by shoebox."),
    ] = None
    """
    Metric specification as defined by shoebox.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
