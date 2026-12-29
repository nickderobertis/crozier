

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox
from .goodoc_label import GoodocLabel
from .goodoc_rotated_bounding_box import GoodocRotatedBoundingBox
from .goodoc_symbol_symbol_variant import GoodocSymbolSymbolVariant


class GoodocSymbol(UniversalBaseModel):
    """
    A single symbol representation
    """

    box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox], FieldMetadata(alias="Box"), pydantic.Field(alias="Box")
    ] = None
    code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Code"),
        pydantic.Field(alias="Code", description="The unicode character code in UTF-32"),
    ] = None
    """
    The unicode character code in UTF-32
    """

    label: typing_extensions.Annotated[
        typing.Optional[GoodocLabel], FieldMetadata(alias="Label"), pydantic.Field(alias="Label")
    ] = None
    rotated_box: typing_extensions.Annotated[
        typing.Optional[GoodocRotatedBoundingBox],
        FieldMetadata(alias="RotatedBox"),
        pydantic.Field(
            alias="RotatedBox", description="If RotatedBox is set, Box must be set as well. See RotatedBoundingBox."
        ),
    ] = None
    """
    If RotatedBox is set, Box must be set as well. See RotatedBoundingBox.
    """

    symbolvariant: typing.Optional[typing.List[GoodocSymbolSymbolVariant]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
