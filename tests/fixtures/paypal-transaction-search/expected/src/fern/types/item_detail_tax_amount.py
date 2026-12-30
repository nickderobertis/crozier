

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class ItemDetailTaxAmount(UniversalBaseModel):
    """
    The tax levied by a government on the purchase of goods or services.
    """

    tax_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The tax levied by a government on the purchase of goods or services.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
