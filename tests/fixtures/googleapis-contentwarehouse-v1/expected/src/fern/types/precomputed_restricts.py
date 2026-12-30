

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .precomputed_restricts_restricts_item import PrecomputedRestrictsRestrictsItem


class PrecomputedRestricts(UniversalBaseModel):
    """
    The restricts that are computed before building a Mustang index.
    """

    restricts: typing.Optional[typing.List[PrecomputedRestrictsRestrictsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
