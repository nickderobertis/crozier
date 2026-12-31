

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PublicSetupResponse(UniversalBaseModel):
    locale: typing.Optional[str] = None
    date_format: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dateFormat"), pydantic.Field(alias="dateFormat")
    ] = None
    allow_quotation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowQuotation"), pydantic.Field(alias="allowQuotation")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
