

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileProjectItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    role: typing.Optional[str] = None
    link: typing.Optional[str] = None
    link_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="linkLabel"), pydantic.Field(alias="linkLabel")
    ] = None
    show_link_as_text: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="showLinkAsText"), pydantic.Field(alias="showLinkAsText")
    ] = None
    summary: typing.Optional[str] = None
    highlights: typing.Optional[typing.List[str]] = None
    skills: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
