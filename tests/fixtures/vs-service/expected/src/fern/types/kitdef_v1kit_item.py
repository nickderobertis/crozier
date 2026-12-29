

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KitdefV1KitItem(UniversalBaseModel):
    """
    KitItem is one entry of a kit's contents. attr_snapshot is intentionally NOT
     present here — it stays server-side.
    """

    game_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Full namespaced Collectible.Code (identifies the item/block).
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    "item" or "block".
    """

    quantity: typing.Optional[int] = None
    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    <CDN>/<bucket>/<uuidv7>.png
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
