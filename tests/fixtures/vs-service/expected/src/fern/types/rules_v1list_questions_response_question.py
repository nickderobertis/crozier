

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class RulesV1ListQuestionsResponseQuestion(UniversalBaseModel):
    """
    Represents a question about rules with admin details
    """

    id: typing.Optional[str] = None
    question: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
