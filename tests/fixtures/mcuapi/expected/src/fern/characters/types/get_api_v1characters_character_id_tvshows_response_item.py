

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.tv_show import TvShow


class GetApiV1CharactersCharacterIdTvshowsResponseItem(TvShow):
    role_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character's role in the tv show (main, supporting, cameo)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
