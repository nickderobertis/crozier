

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AzureServiceBusConfigUpdate(UniversalBaseModel):
    """
    Partial Azure Service Bus config for PATCH updates (RFC 7396 merge-patch).
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Azure Service Bus queue or topic to publish messages to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
