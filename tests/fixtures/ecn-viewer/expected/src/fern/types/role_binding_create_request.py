

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .role_ref import RoleRef
from .subject import Subject


class RoleBindingCreateRequest(UniversalBaseModel):
    name: str
    api_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiVersion"), pydantic.Field(alias="apiVersion")
    ] = None
    kind: typing.Optional[str] = None
    role_ref: typing_extensions.Annotated[RoleRef, FieldMetadata(alias="roleRef"), pydantic.Field(alias="roleRef")]
    subjects: typing.List[Subject]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
