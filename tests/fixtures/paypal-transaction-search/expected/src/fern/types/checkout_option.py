

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CheckoutOption(UniversalBaseModel):
    """
    A checkout option as a name-and-value pair.
    """

    checkout_option_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The checkout option name, such as `color` or `texture`.
    """

    checkout_option_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The checkout option value. For example, the checkout option `color` might be `blue` or `red` while the checkout option `texture` might be `smooth` or `rippled`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
