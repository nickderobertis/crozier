

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AzureServiceBusCredentialsUpdate(UniversalBaseModel):
    """
    Partial Azure Service Bus credentials for PATCH updates (RFC 7396 merge-patch).
    """

    connection_string: typing.Optional[str] = pydantic.Field(default=None)
    """
    The connection string for the Azure Service Bus namespace.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
