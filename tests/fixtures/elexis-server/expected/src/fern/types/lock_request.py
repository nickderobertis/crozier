

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lock_info1 import LockInfo1
from .type import Type


class LockRequest(UniversalBaseModel):
    request_type: typing_extensions.Annotated[
        typing.Optional[Type], FieldMetadata(alias="requestType"), pydantic.Field(alias="requestType")
    ] = None
    lock_info: typing_extensions.Annotated[
        typing.Optional[LockInfo1], FieldMetadata(alias="lockInfo"), pydantic.Field(alias="lockInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
