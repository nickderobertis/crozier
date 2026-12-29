

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PaymentConfig(UniversalBaseModel):
    """
    Definition of the details related to payment methods.
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicit wallet address to be used, instead of chosen automatically.
    """

    network: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicit payment network to be used, instead of chosen automatically.
    """

    driver: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicit payment driver to be used, instead of chosen automatically.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
