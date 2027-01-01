

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .master_profile_additional_item import MasterProfileAdditionalItem
from .master_profile_custom_section_kind import MasterProfileCustomSectionKind


class MasterProfileCustomSection(UniversalBaseModel):
    id: typing.Optional[str] = None
    kind: typing.Optional[MasterProfileCustomSectionKind] = None
    title: typing.Optional[str] = None
    items: typing.Optional[typing.List[MasterProfileAdditionalItem]] = None
    editable_title: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="editableTitle"), pydantic.Field(alias="editableTitle")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
