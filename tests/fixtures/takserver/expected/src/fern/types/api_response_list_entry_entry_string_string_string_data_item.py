

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_list_entry_entry_string_string_string_data_item_key import (
    ApiResponseListEntryEntryStringStringStringDataItemKey,
)


class ApiResponseListEntryEntryStringStringStringDataItem(UniversalBaseModel):
    value: typing.Optional[str] = None
    key: typing.Optional[ApiResponseListEntryEntryStringStringStringDataItemKey] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
