

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AffiliateWithdrawalResponse(UniversalBaseModel):
    success: bool
    message: str
    data: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    The created AffiliateWithdrawal record (status starts as REQUESTED).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
