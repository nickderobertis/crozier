

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RateOut(UniversalBaseModel):
    code: str
    name: str
    buy: float
    sell: float
    unit: typing.Optional[str] = None
    quote_currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    Currency the bank used to quote one unit. The main FX board compares TRY quotes only.
    """

    as_of: typing.Optional[str] = None
    derived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True when the pair was worked out from the bank's own converter rather than read off a published feed. The UI must label these: the numbers are the bank's, the inversion is ours.
    """

    canonical: typing.Optional[str] = pydantic.Field(default=None)
    """
    The shared symbol for this instrument -- XAU for gold whether the bank calls it XAU or 'ALT (gr)'. Cross-bank grouping keys on (canonical, unit); without it the frontend would have to duplicate the alias table and drift when a bank renames a code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
