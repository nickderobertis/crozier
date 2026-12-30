

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FamilyOut(UniversalBaseModel):
    """
    A product family -- the thing that makes two banks comparable.
    """

    key: str
    label: str
    group: str = pydantic.Field()
    """
    Semantic picker group for this family.
    """

    category: str = pydantic.Field()
    """
    finance | profit_share
    """

    banks: typing.List[str] = pydantic.Field()
    """
    Banks that sell it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
