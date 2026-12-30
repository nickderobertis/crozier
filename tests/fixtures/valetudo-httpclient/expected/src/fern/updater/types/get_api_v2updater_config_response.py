

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2updater_config_response_update_provider import GetApiV2UpdaterConfigResponseUpdateProvider


class GetApiV2UpdaterConfigResponse(UniversalBaseModel):
    update_provider: typing_extensions.Annotated[
        typing.Optional[GetApiV2UpdaterConfigResponseUpdateProvider],
        FieldMetadata(alias="updateProvider"),
        pydantic.Field(alias="updateProvider"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
