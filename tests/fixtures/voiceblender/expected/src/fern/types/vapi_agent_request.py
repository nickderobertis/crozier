

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VapiAgentRequest(UniversalBaseModel):
    assistant_id: str = pydantic.Field()
    """
    VAPI assistant ID
    """

    first_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Override the agent's first message
    """

    variable_values: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Key-value pairs passed as VAPI variable values (assistantOverrides.variableValues)
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    API key override (falls back to VAPI_API_KEY env var)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
