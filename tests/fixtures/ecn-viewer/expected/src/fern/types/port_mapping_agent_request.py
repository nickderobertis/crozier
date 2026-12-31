

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PortMappingAgentRequest(UniversalBaseModel):
    port_internal: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="portInternal"), pydantic.Field(alias="portInternal")
    ] = None
    port_external: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="portExternal"), pydantic.Field(alias="portExternal")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
