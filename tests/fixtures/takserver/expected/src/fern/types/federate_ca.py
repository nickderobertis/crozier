

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FederateCa(UniversalBaseModel):
    inbound_group: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="inboundGroup"), pydantic.Field(alias="inboundGroup")
    ] = None
    outbound_group: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="outboundGroup"), pydantic.Field(alias="outboundGroup")
    ] = None
    fingerprint: typing.Optional[str] = None
    max_hops: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxHops"), pydantic.Field(alias="maxHops")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
