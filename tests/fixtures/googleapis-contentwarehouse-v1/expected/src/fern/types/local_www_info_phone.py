

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .telephone_number import TelephoneNumber


class LocalWwwInfoPhone(UniversalBaseModel):
    phone_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="phoneFprint"), pydantic.Field(alias="phoneFprint")
    ] = None
    phone_number: typing_extensions.Annotated[
        typing.Optional[TelephoneNumber], FieldMetadata(alias="phoneNumber"), pydantic.Field(alias="phoneNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
