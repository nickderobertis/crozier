

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .home_row_kind import HomeRowKind
from .home_row_title import HomeRowTitle
from .title_card import TitleCard


class HomeRow(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Stable row id (continue, trending, because:<tmdbId>, provider:<id>, …).
    """

    title: HomeRowTitle
    kind: HomeRowKind
    items: typing.List[TitleCard]
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
