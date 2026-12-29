

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.logs import Logs


class GetApiHistoryV3AccountLogResponse(UniversalBaseModel):
    account_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountUid"), pydantic.Field(alias="accountUid")
    ] = None
    logs: typing.Optional[typing.List[Logs]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
