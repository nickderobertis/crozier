

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AlbumChapter(UniversalBaseModel):
    id: str
    title: str
    subtitle: str
    step_ids: typing.Optional[typing.List[int]] = None
    front_cover_photo: str
    back_cover_photo: str
    front_cover_darkness: typing.Optional[float] = None
    spine_width_mm: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
