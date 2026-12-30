

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConversionOut(UniversalBaseModel):
    bank: str
    source: str
    target: str
    amount: str
    result: str
    rate: str
    derived: bool = pydantic.Field()
    """
    True when we multiplied a quoted rate rather than the bank converting server-side. The UI must label these.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
