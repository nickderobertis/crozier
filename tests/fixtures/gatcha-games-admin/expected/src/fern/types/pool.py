

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gacha_id import GachaId


class Pool(UniversalBaseModel):
    codename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Internal code-name for the pool.
    """

    public_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Visible name of the pool.
    """

    price: typing.Optional[int] = pydantic.Field(default=None)
    """
    In-game price to pull a gacha from this pool
    """

    probability_common: typing.Optional[float] = None
    probability_rare: typing.Optional[float] = None
    probability_epic: typing.Optional[float] = None
    probability_legendary: typing.Optional[float] = None
    items: typing.Optional[typing.List[GachaId]] = pydantic.Field(default=None)
    """
    List of gacha items in the pool.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
