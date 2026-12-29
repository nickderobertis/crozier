

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Criteria(UniversalBaseModel):
    sent_to: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sentTo"), pydantic.Field(alias="sentTo")
    ] = None
    subject_contains: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subjectContains"), pydantic.Field(alias="subjectContains")
    ] = None
    from_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    domain: typing.Optional[str] = None
    has_the_words: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hasTheWords"), pydantic.Field(alias="hasTheWords")
    ] = None
    has_attachments: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasAttachments"), pydantic.Field(alias="hasAttachments")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
