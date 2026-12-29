

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HeadingItem(UniversalBaseModel):
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="bBox"),
        pydantic.Field(alias="bBox", description="Bounding box coordinates [x1, y1, x2, y2]"),
    ] = None
    """
    Bounding box coordinates [x1, y1, x2, y2]
    """

    level: int = pydantic.Field()
    """
    Heading level (1-6)
    """

    value: str = pydantic.Field()
    """
    Heading text content
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
