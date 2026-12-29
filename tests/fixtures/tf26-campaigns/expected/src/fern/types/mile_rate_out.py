

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MileRateOut(UniversalBaseModel):
    """
    One reward rate: miles earned per lira, for one card/tier/category.

    Kuveyt Türk's table is 567 rows -- card x tier x category -- so the
    frontend filters this client-side rather than the route taking three query
    parameters that would each need their own "list the valid ones" endpoint.
    """

    card: str
    tier: str
    category: str
    per_lira: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
