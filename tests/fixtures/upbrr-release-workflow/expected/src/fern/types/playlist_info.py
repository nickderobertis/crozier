

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .playlist_item import PlaylistItem


class PlaylistInfo(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[str, FieldMetadata(alias="discId"), pydantic.Field(alias="discId")]
    disc_name: typing_extensions.Annotated[str, FieldMetadata(alias="discName"), pydantic.Field(alias="discName")]
    duration: float
    edition: str
    file: str
    id: str
    items: typing.List[PlaylistItem]
    score: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
