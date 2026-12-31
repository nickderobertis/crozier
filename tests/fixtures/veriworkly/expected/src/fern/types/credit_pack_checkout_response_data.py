

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreditPackCheckoutResponseData(UniversalBaseModel):
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dodo Payments hosted checkout URL for the one-time credit pack purchase.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
