

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .role_ref import RoleRef


class ServiceAccountResponse(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    application_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationName"),
        pydantic.Field(alias="applicationName", description="Application name this service account belongs to"),
    ] = None
    """
    Application name this service account belongs to
    """

    role_ref: typing_extensions.Annotated[RoleRef, FieldMetadata(alias="roleRef"), pydantic.Field(alias="roleRef")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
