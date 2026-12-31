

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApiBusinessInformation(UniversalBaseModel):
    business_owner: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessOwner"), pydantic.Field(alias="businessOwner")
    ] = None
    business_owner_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessOwnerEmail"), pydantic.Field(alias="businessOwnerEmail")
    ] = None
    technical_owner: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="technicalOwner"), pydantic.Field(alias="technicalOwner")
    ] = None
    technical_owner_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="technicalOwnerEmail"), pydantic.Field(alias="technicalOwnerEmail")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
