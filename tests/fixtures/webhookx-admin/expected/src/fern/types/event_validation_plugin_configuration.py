

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_validation_plugin_configuration_version import EventValidationPluginConfigurationVersion


class EventValidationPluginConfiguration(UniversalBaseModel):
    """
    The event-validation plugin configuration
    """

    version: EventValidationPluginConfigurationVersion = pydantic.Field()
    """
    The JSON Schema version used to validate request payloads.
    """

    verbose_response: bool = pydantic.Field()
    """
    Whether to include the detailed validation error in the response.
    """

    schemas: typing.Dict[str, str] = pydantic.Field()
    """
    A map to define event's JSON Schema.
    """

    default_schema: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default schema is used when the event type does not exist in the schemas. Setting to null will skip validation when the event's schema is not found.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
