

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BankLimitsOut(UniversalBaseModel):
    """
    What one bank will accept for a family, read from its own catalogue.
    """

    bank: str
    product: str = pydantic.Field()
    """
    The product, or the family stem when the bank bands it.
    """

    products_matched: typing.Optional[int] = pydantic.Field(default=None)
    """
    Above 1 the bank splits this into term/amount bands and picks one at quote time; the range below is the envelope of all of them.
    """

    min_amount: typing.Optional[float] = None
    max_amount: typing.Optional[float] = None
    min_term: typing.Optional[int] = None
    max_term: typing.Optional[int] = None
    currencies: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
