

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.hal_link import HalLink


class GetVanRoutingResponse(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, HalLink]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    account_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountNumber"), pydantic.Field(alias="accountNumber")
    ] = None
    routing_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="routingNumber"), pydantic.Field(alias="routingNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
