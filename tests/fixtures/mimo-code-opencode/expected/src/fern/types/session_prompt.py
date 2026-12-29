

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_prompt_harness import SessionPromptHarness
from .session_prompt_system_mode import SessionPromptSystemMode


class SessionPrompt(UniversalBaseModel):
    system: typing.Optional[str] = None
    system_mode: typing_extensions.Annotated[
        typing.Optional[SessionPromptSystemMode], FieldMetadata(alias="systemMode"), pydantic.Field(alias="systemMode")
    ] = None
    harness: SessionPromptHarness

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
