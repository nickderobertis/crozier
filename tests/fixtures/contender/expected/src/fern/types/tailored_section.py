

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .section_type import SectionType
from .tailored_item import TailoredItem


class TailoredSection(UniversalBaseModel):
    items: typing.Optional[typing.List[TailoredItem]] = None
    section_id: typing_extensions.Annotated[str, FieldMetadata(alias="sectionId"), pydantic.Field(alias="sectionId")]
    type: SectionType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
