

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_pricing import LaunchPricing


class RunPricingCorrectionsRevisionsItem(UniversalBaseModel):
    revision: int
    actor: str
    updated_at: dt.datetime
    reason: str
    pricing: LaunchPricing

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
