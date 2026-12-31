

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GachaAttributes(UniversalBaseModel):
    power: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    speed: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    durability: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    precision: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    range: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    potential: str = pydantic.Field()
    """
    Stat of a gacha.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
