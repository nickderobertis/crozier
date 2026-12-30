

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .picture_set_response import PictureSetResponse


class PictureSetPicturesResponse(UniversalBaseModel):
    """
    Set contents response.

    Covers both shapes returned by ``get_picture_set``: the ``info=true`` path
    returns picture set metadata (id/name/.../picture_count), while the default
    path returns ``{"pictures": [...], "set": {...}}``. All fields are optional
    so neither shape drops data, and ``extra="allow"`` keeps anything else.
    """

    pictures: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    set_: typing_extensions.Annotated[
        typing.Optional[PictureSetResponse], FieldMetadata(alias="set"), pydantic.Field(alias="set")
    ] = None
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    project_id: typing.Optional[int] = None
    set_icon: typing.Optional[str] = None
    set_color: typing.Optional[str] = None
    picture_count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
