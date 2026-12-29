

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProductOut(UniversalBaseModel):
    code: str
    name: str
    category: str
    min_amount: typing.Optional[float] = None
    max_amount: typing.Optional[float] = None
    min_term: typing.Optional[int] = None
    max_term: typing.Optional[int] = None
    currencies: typing.Optional[typing.List[str]] = None
    rate: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
