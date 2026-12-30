

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PictureFullMetadataResponse(UniversalBaseModel):
    """
    Single picture's full metadata, tags, optional smart score, and any
    embedded file metadata. The picture model is large/dynamic so common
    fields are enumerated and ``extra="allow"`` preserves the rest.
    """

    id: typing.Optional[int] = None
    format: typing.Optional[str] = None
    score: typing.Optional[int] = None
    tags: typing.Optional[typing.List[typing.Any]] = None
    smart_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="smartScore"), pydantic.Field(alias="smartScore")
    ] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
