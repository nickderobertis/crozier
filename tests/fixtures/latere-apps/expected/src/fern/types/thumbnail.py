

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Thumbnail(UniversalBaseModel):
    """
    A screenshot of a deploy's front page. `url` is the thumbnail route's path under the API root; `?width=640` reads the small image.
    """

    height: int
    url: str
    width: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
