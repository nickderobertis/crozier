

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gacha_attributes import GachaAttributes
from .gacha_rarity import GachaRarity


class Gacha(UniversalBaseModel):
    gacha_uuid: typing.Optional[str] = pydantic.Field(default=None)
    """
    UUID of the gacha
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the gacha
    """

    rarity: typing.Optional[GachaRarity] = None
    attributes: typing.Optional[GachaAttributes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
