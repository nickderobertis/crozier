

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .updater_config_dto_update_provider import UpdaterConfigDtoUpdateProvider


class UpdaterConfigDto(UniversalBaseModel):
    enabled: bool
    update_provider: typing_extensions.Annotated[
        typing.Optional[UpdaterConfigDtoUpdateProvider],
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
