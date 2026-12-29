

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PrimitiveField(UniversalBaseModel):
    """
    A primitive JSON Schema field definition
    """

    json_schema: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    JSON Schema definition of the field
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this field is required in the event payload
    """

    graph_source: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSONata expression to extract the field value from the hydrated entity graph.
    
    The expression has access to all hydrated graph nodes by their node ID.
    Optional for built-in events, where an unset value must be provided as input when
    triggering the event. Required for custom events in guided mapping mode.
    
    Examples:
      - "ticket.meter_reading_value" (simple path)
      - "contact.email[0].email" (nested/array access)
      - "ticket.reading_timestamp ?? $now()" (with fallback)
      - "$number(meter_counter.reading_value)" (type coercion)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
