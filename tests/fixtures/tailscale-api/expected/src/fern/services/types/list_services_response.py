

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.vip_service_info import VipServiceInfo


class ListServicesResponse(UniversalBaseModel):
    vip_services: typing_extensions.Annotated[
        typing.Optional[typing.List[VipServiceInfo]],
        FieldMetadata(alias="vipServices"),
        pydantic.Field(alias="vipServices"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
