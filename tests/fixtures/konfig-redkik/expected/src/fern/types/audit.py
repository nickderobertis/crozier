

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .audit_entity_type import AuditEntityType


class Audit(UniversalBaseModel):
    id: typing.Optional[float] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    entity_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="entityId"),
        pydantic.Field(alias="entityId", description="The ID of the entity this audit is attached to"),
    ]
    """
    The ID of the entity this audit is attached to
    """

    entity_type: typing_extensions.Annotated[
        AuditEntityType,
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType", description="The type of entity this audit is attached to"),
    ]
    """
    The type of entity this audit is attached to
    """

    secondary_entity_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secondaryEntityId"),
        pydantic.Field(
            alias="secondaryEntityId",
            description="A secondary ID of the entity this audit is attached to, for example policy revision",
        ),
    ] = None
    """
    A secondary ID of the entity this audit is attached to, for example policy revision
    """

    message: str
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
