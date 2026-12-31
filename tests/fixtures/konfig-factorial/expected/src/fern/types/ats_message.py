

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsMessage(UniversalBaseModel):
    id: typing.Optional[int] = None
    conversation_id: typing.Optional[int] = None
    content: typing.Optional[str] = None
    sent_by_type: typing.Optional[str] = None
    sent_at: typing.Optional[str] = None
    sent_by_id: typing.Optional[int] = None
    attachments: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
