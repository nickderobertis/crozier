

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mailscript_email_input import MailscriptEmailInput


class GetAllInputsResponse(UniversalBaseModel):
    list_: typing_extensions.Annotated[
        typing.List[MailscriptEmailInput], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
