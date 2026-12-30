

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuditLoggingSettings(UniversalBaseModel):
    """
    Represents the settings for Cloud audit logging
    """

    log_admin_read_actions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="logAdminReadActions"),
        pydantic.Field(
            alias="logAdminReadActions",
            description="Indicates whether audit logging is on/off for admin activity read APIs i.e. Get/List DataSources, Get/List SearchApplications etc.",
        ),
    ] = None
    """
    Indicates whether audit logging is on/off for admin activity read APIs i.e. Get/List DataSources, Get/List SearchApplications etc.
    """

    log_data_read_actions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="logDataReadActions"),
        pydantic.Field(
            alias="logDataReadActions",
            description="Indicates whether audit logging is on/off for data access read APIs i.e. ListItems, GetItem etc.",
        ),
    ] = None
    """
    Indicates whether audit logging is on/off for data access read APIs i.e. ListItems, GetItem etc.
    """

    log_data_write_actions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="logDataWriteActions"),
        pydantic.Field(
            alias="logDataWriteActions",
            description="Indicates whether audit logging is on/off for data access write APIs i.e. IndexItem etc.",
        ),
    ] = None
    """
    Indicates whether audit logging is on/off for data access write APIs i.e. IndexItem etc.
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the GCP Project to store audit logs. Cloud audit logging will be enabled after project_name has been updated through CustomerService. Format: projects/{project_id}
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
