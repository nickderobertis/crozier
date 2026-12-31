

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.configuration_audit_log import ConfigurationAuditLog


class ListConfigurationAuditLogsResponse(UniversalBaseModel):
    """
    A structured response for all of a Tailnet's audit logs over a period of time.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version of audit logs response.
    """

    tailnet: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tailnet on which the logged configuration changes were made.
    """

    logs: typing.Optional[typing.List[ConfigurationAuditLog]] = pydantic.Field(default=None)
    """
    Matching log entries, ordered chronologically.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
