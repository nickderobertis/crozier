

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesWebProviderInfoThirdPartyCustomNluInfo(UniversalBaseModel):
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The locale of this agent version, represented by BCP-47 language strings, such as "en", "en-US", "fr", "fr-CA", "sr-Latn", "zh-Hans-CN", etc.
    """

    nlu_agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nluAgentId"),
        pydantic.Field(alias="nluAgentId", description="Unique internal identifier of 3P Custom NLU agent. UUID."),
    ] = None
    """
    Unique internal identifier of 3P Custom NLU agent. UUID.
    """

    nlu_agent_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nluAgentVersion"),
        pydantic.Field(alias="nluAgentVersion", description="Identifies the 3P Custom NLU agent version."),
    ] = None
    """
    Identifies the 3P Custom NLU agent version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
