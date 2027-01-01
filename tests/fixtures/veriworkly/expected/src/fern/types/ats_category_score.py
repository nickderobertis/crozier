

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsCategoryScore(UniversalBaseModel):
    """
    Per-area rollup of the deterministic rules, saying which part of the resume is losing points
    without revealing which rule fired or what it weighs. Authenticated callers only — the rollup
    carries most of the diagnostic value, so it is not part of the anonymous shape.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Rule category key, e.g. `parse`, `contact`, `structure`, `content`, `format`.
    """

    score: typing.Optional[int] = pydantic.Field(default=None)
    """
    Percentage of this category's own weight the resume kept (0-100).
    """

    passed: typing.Optional[int] = pydantic.Field(default=None)
    """
    Rules in this category that passed.
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Rules evaluated in this category.
    """

    lost: typing.Optional[int] = pydantic.Field(default=None)
    """
    Points this category actually cost.
    """

    possible: typing.Optional[int] = pydantic.Field(default=None)
    """
    Worst-case points this category could have cost.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
