

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .filter_operator import FilterOperator


class DimensionFilter(UniversalBaseModel):
    """
    One condition on one dimension.

    ``values`` holds the alternatives for ``in`` / ``not_in``, the substring for
    ``contains``, and the bound for the numeric operators. The emptiness operators
    ignore it.

    A comparing operator with no value is refused rather than applied. Empty is not a
    neutral filter: ``in`` with no values matches nothing and ``not_in`` with none
    matches everything, so a half-built filter would silently blank every chart on a
    dashboard one way and silently do nothing the other. The CLI already refused this
    spec by name; the refusal belongs on the model so every caller gets it.
    """

    key: str
    operator: FilterOperator
    values: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
