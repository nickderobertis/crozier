

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TableItem(UniversalBaseModel):
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="bBox"),
        pydantic.Field(alias="bBox", description="Bounding box coordinates [x1, y1, x2, y2]"),
    ] = None
    """
    Bounding box coordinates [x1, y1, x2, y2]
    """

    rows: typing.List[typing.List[str]] = pydantic.Field()
    """
    Table data as array of string arrays
    """

    html: str = pydantic.Field()
    """
    HTML representation of the table
    """

    md: str = pydantic.Field()
    """
    Markdown representation of the table
    """

    csv: str = pydantic.Field()
    """
    CSV representation of the table
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
