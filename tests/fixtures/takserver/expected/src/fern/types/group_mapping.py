

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroupMapping(UniversalBaseModel):
    remote_source_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteSourceGroup"), pydantic.Field(alias="remoteSourceGroup")
    ] = None
    local_inbound_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="localInboundGroup"), pydantic.Field(alias="localInboundGroup")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
