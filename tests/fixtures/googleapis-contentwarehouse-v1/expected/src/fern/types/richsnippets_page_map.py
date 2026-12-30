

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .richsnippets_data_object import RichsnippetsDataObject
from .richsnippets_page_map_src import RichsnippetsPageMapSrc
from .richsnippets_page_map_template_type import RichsnippetsPageMapTemplateType


class RichsnippetsPageMap(UniversalBaseModel):
    data_object: typing_extensions.Annotated[
        typing.Optional[typing.List[RichsnippetsDataObject]],
        FieldMetadata(alias="DataObject"),
        pydantic.Field(alias="DataObject"),
    ] = None
    ignore_data_object: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ignoreDataObject"),
        pydantic.Field(
            alias="ignoreDataObject",
            description="If ignore_data_object is set to true, pagemap attachment is processed regardless of whether data object is present or not.",
        ),
    ] = None
    """
    If ignore_data_object is set to true, pagemap attachment is processed regardless of whether data object is present or not.
    """

    src: typing.Optional[RichsnippetsPageMapSrc] = None
    templatetype: typing.Optional[typing.List[RichsnippetsPageMapTemplateType]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
