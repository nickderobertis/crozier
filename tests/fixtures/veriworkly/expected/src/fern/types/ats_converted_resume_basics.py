

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AtsConvertedResumeBasics(UniversalBaseModel):
    full_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName")
    ] = None
    role: typing.Optional[str] = None
    headline: typing.Optional[str] = None
    email: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    location: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
