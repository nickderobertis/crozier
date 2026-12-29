

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vast_ai_offer_order import VastAiOfferOrder
from .vast_ai_profile_options_type import VastAiProfileOptionsType


class VastAiProfileOptions(UniversalBaseModel):
    type: typing.Optional[VastAiProfileOptionsType] = None
    offer_order: typing.Optional[VastAiOfferOrder] = pydantic.Field(default=None)
    """
    Controls the order in which offers are considered for provisioning. Use `score` to prioritize the highest overall score first (the default order in the Vast.ai console), or `price` to prioritize the lowest-cost offers first. Lower-cost offers are often less reliable, so consider applying stricter filters when using `price`. Defaults to `score`
    """

    min_reliability: typing.Optional[float] = pydantic.Field(default=None)
    """
    The minimum reliability threshold for offers, on a scale from `0` to `1`. Defaults to `0.9`
    """

    min_score: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minimum overall score required for offers to be considered. The scoring scale varies and may require experimentation. Starting with a value in the low hundreds is generally recommended
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
