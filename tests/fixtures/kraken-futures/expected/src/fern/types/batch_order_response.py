

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_status_object import BatchStatusObject


class BatchOrderResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverTime"), pydantic.Field(alias="serverTime")
    ] = None
    result: typing.Optional[str] = None
    batch_status: typing_extensions.Annotated[
        typing.Optional[typing.List[BatchStatusObject]],
        FieldMetadata(alias="batchStatus"),
        pydantic.Field(alias="batchStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
