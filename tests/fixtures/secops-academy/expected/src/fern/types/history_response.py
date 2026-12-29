

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .history_response_history_item import HistoryResponseHistoryItem


class HistoryResponse(UniversalBaseModel):
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    total: typing.Optional[int] = None
    page: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    history: typing.Optional[typing.List[HistoryResponseHistoryItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
