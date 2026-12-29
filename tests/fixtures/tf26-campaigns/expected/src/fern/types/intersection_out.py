

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IntersectionOut(UniversalBaseModel):
    """
    The range every bank in the run will accept.

    `limited_by` names the bank behind each bound, and only when one bank is
    actually the reason -- a bound every bank shares is the product's shape, not
    somebody's restriction.
    """

    min_amount: typing.Optional[float] = None
    max_amount: typing.Optional[float] = None
    min_term: typing.Optional[int] = None
    max_term: typing.Optional[int] = None
    currencies: typing.Optional[typing.List[str]] = None
    limited_by: typing.Optional[typing.Dict[str, typing.List[str]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
