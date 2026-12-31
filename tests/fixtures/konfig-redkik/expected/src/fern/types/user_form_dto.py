

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .role_response import RoleResponse


class UserFormDto(UniversalBaseModel):
    id: str
    name: str
    email: str
    organization: typing.Optional[str] = None
    organization_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ]
    roles: typing.List[RoleResponse]
    date_format: typing_extensions.Annotated[str, FieldMetadata(alias="dateFormat"), pydantic.Field(alias="dateFormat")]
    timezone: str
    locale: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
