

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocBoundingBox(UniversalBaseModel):
    """
    Bounding box for page structural elements: pictures, paragraphs, characters, etc.
    """

    height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Height"), pydantic.Field(alias="Height")
    ] = None
    label: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Label"),
        pydantic.Field(
            alias="Label",
            description="Optional magic label, so objects can be sorted on bounding box dimensions easily",
        ),
    ] = None
    """
    Optional magic label, so objects can be sorted on bounding box dimensions easily
    """

    left: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Left"),
        pydantic.Field(alias="Left", description="BoundingBox coordinates and sizes are expressed in pixels"),
    ] = None
    """
    BoundingBox coordinates and sizes are expressed in pixels
    """

    top: typing_extensions.Annotated[typing.Optional[int], FieldMetadata(alias="Top"), pydantic.Field(alias="Top")] = (
        None
    )
    width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Width"), pydantic.Field(alias="Width")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
