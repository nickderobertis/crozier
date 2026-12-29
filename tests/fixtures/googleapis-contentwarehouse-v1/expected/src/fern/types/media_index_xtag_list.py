

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .media_index_xtag import MediaIndexXtag


class MediaIndexXtagList(UniversalBaseModel):
    """
    XtagList -- a collection of Xtag instances with unique names. This would be associated with one specific piece of content.
    """

    xtags: typing.Optional[typing.List[MediaIndexXtag]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
