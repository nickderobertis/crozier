

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserTokenDto(UniversalBaseModel):
    id: str
    name: str
    email: str
    organization_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ] = None
    timezone: typing.Optional[str] = None
    locale: typing.Optional[str] = None
    date_format: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dateFormat"), pydantic.Field(alias="dateFormat")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
