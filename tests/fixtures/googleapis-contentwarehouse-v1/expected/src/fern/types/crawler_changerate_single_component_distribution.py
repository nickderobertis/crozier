

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .crawler_changerate_single_component_distribution_type import CrawlerChangerateSingleComponentDistributionType


class CrawlerChangerateSingleComponentDistribution(UniversalBaseModel):
    """
    Proto contains parameters of a single component distribution.
    """

    log_scaling: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="logScaling"),
        pydantic.Field(
            alias="logScaling",
            description="Scaling factor to ensure the approximated posterior to have the same scale as the product of prior and likelihood. This value is used to compute posterior weights. Uses log scale to provide a wider range. This field is for internal use only.",
        ),
    ] = None
    """
    Scaling factor to ensure the approximated posterior to have the same scale as the product of prior and likelihood. This value is used to compute posterior weights. Uses log scale to provide a wider range. This field is for internal use only.
    """

    type: typing.Optional[CrawlerChangerateSingleComponentDistributionType] = pydantic.Field(default=None)
    """
    The type indicates the type of the distribution.
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    The weight is only used in multiple component scenarios.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
