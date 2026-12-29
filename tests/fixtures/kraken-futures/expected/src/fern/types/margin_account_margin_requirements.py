

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MarginAccountMarginRequirements(UniversalBaseModel):
    """
    A structure containing the account's margin requirements.
    """

    im: typing.Optional[float] = pydantic.Field(default=None)
    """
    The initial margin requirement of the account.
    """

    mm: typing.Optional[float] = pydantic.Field(default=None)
    """
    The maintenance margin requirement of the account.
    """

    lt: typing.Optional[float] = pydantic.Field(default=None)
    """
    The liquidation threshold of the account.
    """

    tt: typing.Optional[float] = pydantic.Field(default=None)
    """
    The termination threshold of the account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
