

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse(UniversalBaseModel):
    is_third_party_routing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isThirdPartyRouting"), pydantic.Field(alias="isThirdPartyRouting")
    ] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
