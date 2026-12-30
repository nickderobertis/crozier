

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocDocumentHeaderFont(UniversalBaseModel):
    font_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="FontId"), pydantic.Field(alias="FontId")
    ] = None
    font_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="FontName"), pydantic.Field(alias="FontName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
