

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PictureSetResponse(UniversalBaseModel):
    """
    Picture set metadata as returned by set listing and lookup endpoints.
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    project_id: typing.Optional[int] = None
    set_icon: typing.Optional[str] = None
    set_color: typing.Optional[str] = None
    picture_count: typing.Optional[int] = None
    top_picture_ids: typing.Optional[typing.List[int]] = None
    thumbnail_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
