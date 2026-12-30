

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_slot_put_headers_item import UploadSlotPutHeadersItem


class UploadSlotPut(UniversalBaseModel):
    url: typing.Optional[str] = None
    headers: typing.Optional[typing.List[UploadSlotPutHeadersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
