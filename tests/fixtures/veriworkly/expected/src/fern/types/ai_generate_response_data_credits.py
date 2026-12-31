

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AiGenerateResponseDataCredits(UniversalBaseModel):
    spent: typing.Optional[int] = None
    balance: typing.Optional[int] = pydantic.Field(default=None)
    """
    AI credit wallet balance after this generation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
