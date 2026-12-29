

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionRecoveryResponseItemAssistant(UniversalBaseModel):
    assistant_message_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assistantMessageID"), pydantic.Field(alias="assistantMessageID")
    ]
    parent_message_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="parentMessageID"), pydantic.Field(alias="parentMessageID")
    ]
    created: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
