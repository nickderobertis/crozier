

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Buyer(UniversalBaseModel):
    """
    The details for the customer who funds the payment. For example, the customer's first name, last name, and email address.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer's name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
