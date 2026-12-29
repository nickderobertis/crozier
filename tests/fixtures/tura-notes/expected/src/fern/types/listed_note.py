

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ListedNote(UniversalBaseModel):
    path: str
    size: int = pydantic.Field()
    """
    Bytes on disk.
    """

    etag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exactly the ETag a read of this note returns, usable as If-Match. Null for a note over the 8 MiB read limit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
