

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_customer import CbuaeCustomer
from .meta import Meta


class CustomerResponse(UniversalBaseModel):
    """
    The properties of a customer associated with a given account
    """

    data: typing.Optional[CbuaeCustomer] = None
    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
