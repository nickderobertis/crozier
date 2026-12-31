

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.role_ref import RoleRef


class NewMicroserviceRequestServiceAccount(UniversalBaseModel):
    role_ref: typing_extensions.Annotated[
        typing.Optional[RoleRef], FieldMetadata(alias="roleRef"), pydantic.Field(alias="roleRef")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
