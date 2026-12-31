

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.hal_link import HalLink
from .get_micro_deposits_response_failure import GetMicroDepositsResponseFailure


class GetMicroDepositsResponse(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, HalLink]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    created: typing.Optional[dt.datetime] = None
    status: typing.Optional[str] = None
    failure: typing.Optional[GetMicroDepositsResponseFailure] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
