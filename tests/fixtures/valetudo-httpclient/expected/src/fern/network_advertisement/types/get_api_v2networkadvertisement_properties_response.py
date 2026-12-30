

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2NetworkadvertisementPropertiesResponse(UniversalBaseModel):
    port: typing.Optional[float] = None
    zeroconf_hostname: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="zeroconfHostname"), pydantic.Field(alias="zeroconfHostname")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
