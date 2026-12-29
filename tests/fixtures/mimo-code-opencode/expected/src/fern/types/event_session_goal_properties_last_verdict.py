

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventSessionGoalPropertiesLastVerdict(UniversalBaseModel):
    ok: bool
    impossible: typing.Optional[bool] = None
    reason: str
    attempt: float
    message_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="messageID"), pydantic.Field(alias="messageID")
    ] = None
    error: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
