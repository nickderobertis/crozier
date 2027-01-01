

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GitCommit(UniversalBaseModel):
    hash: str
    hash_short: typing_extensions.Annotated[str, FieldMetadata(alias="hashShort"), pydantic.Field(alias="hashShort")]
    author: str
    email: str
    date: float
    message: str
    message_short: typing_extensions.Annotated[
        str, FieldMetadata(alias="messageShort"), pydantic.Field(alias="messageShort")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
