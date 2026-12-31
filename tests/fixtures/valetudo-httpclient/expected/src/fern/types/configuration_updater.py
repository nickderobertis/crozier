

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_updater_update_provider import ConfigurationUpdaterUpdateProvider


class ConfigurationUpdater(UniversalBaseModel):
    enabled: bool
    update_provider: typing_extensions.Annotated[
        typing.Optional[ConfigurationUpdaterUpdateProvider],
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
