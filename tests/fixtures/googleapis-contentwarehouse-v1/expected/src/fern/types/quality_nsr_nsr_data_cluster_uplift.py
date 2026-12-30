

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QualityNsrNsrDataClusterUplift(UniversalBaseModel):
    """
    The uplift-per-cluster values used in Tundra's uplift arm.
    """

    local: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score for the local sites arm.
    """

    small: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score for the small sites arm.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
