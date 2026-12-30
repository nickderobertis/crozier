

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox


class GoodocParagraphDroppedCap(UniversalBaseModel):
    """
    Information about the paragraph's dropped capital letter
    """

    box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox], FieldMetadata(alias="Box"), pydantic.Field(alias="Box")
    ] = None
    letters_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="LettersCount"), pydantic.Field(alias="LettersCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
