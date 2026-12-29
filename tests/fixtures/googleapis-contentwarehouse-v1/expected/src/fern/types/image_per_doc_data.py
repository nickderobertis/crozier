

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImagePerDocData(UniversalBaseModel):
    deprecated_entropy_color: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDEntropyColor"),
        pydantic.Field(
            alias="DEPRECATEDEntropyColor",
            description="entropy and color values for thumbnail (4 bytes consisting of R, G, B and entropy values)",
        ),
    ] = None
    """
    entropy and color values for thumbnail (4 bytes consisting of R, G, B and entropy values)
    """

    filename: typing.Optional[str] = pydantic.Field(default=None)
    """
    about 10 bytes
    """

    flags: typing.Optional[int] = pydantic.Field(default=None)
    """
    image_perdoc.h
    """

    height: typing.Optional[int] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
