

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_iam_v1audit_log_config_log_type import GoogleIamV1AuditLogConfigLogType


class GoogleIamV1AuditLogConfig(UniversalBaseModel):
    """
    Provides the configuration for logging a type of permissions. Example: { "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] } This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
    """

    exempted_members: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="exemptedMembers"),
        pydantic.Field(
            alias="exemptedMembers",
            description="Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members.",
        ),
    ] = None
    """
    Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members.
    """

    log_type: typing_extensions.Annotated[
        typing.Optional[GoogleIamV1AuditLogConfigLogType],
        FieldMetadata(alias="logType"),
        pydantic.Field(alias="logType", description="The log type that this config enables."),
    ] = None
    """
    The log type that this config enables.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
