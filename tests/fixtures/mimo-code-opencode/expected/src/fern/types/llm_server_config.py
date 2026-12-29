

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LlmServerConfig(UniversalBaseModel):
    """
    Token lifetime defaults for the temporary local LLM server (mimo llm-server)
    """

    ttl: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default sliding lifetime for issued tokens, measured from last use (e.g. '30m', '12h', '1d', or 'none'). Default '1d'.
    """

    max_age: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxAge"),
        pydantic.Field(
            alias="maxAge",
            description="Absolute ceiling from issue, regardless of activity (e.g. '7d', or 'none'). Default 'none', so an actively used token is not cut off.",
        ),
    ] = None
    """
    Absolute ceiling from issue, regardless of activity (e.g. '7d', or 'none'). Default 'none', so an actively used token is not cut off.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
