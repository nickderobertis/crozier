

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ToolExaAiSearch(UniversalBaseModel):
    """
    ExaAiSearch tool type.

    A tool that uses the Exa.ai search engine for grounding. This data type is not
    supported in Gemini API.
    """

    api_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKey"),
        pydantic.Field(alias="apiKey", description="Required. The API key for ExaAiSearch."),
    ] = None
    """
    Required. The API key for ExaAiSearch.
    """

    custom_configs: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="customConfigs"),
        pydantic.Field(
            alias="customConfigs",
            description="Optional. This field can be used to pass any parameter from the Exa.ai Search API.",
        ),
    ] = None
    """
    Optional. This field can be used to pass any parameter from the Exa.ai Search API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
