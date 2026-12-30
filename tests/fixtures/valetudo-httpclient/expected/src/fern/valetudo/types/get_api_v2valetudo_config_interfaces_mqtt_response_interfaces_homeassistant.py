

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant(UniversalBaseModel):
    enabled: bool
    clean_autoconf_on_shutdown: typing_extensions.Annotated[
        bool, FieldMetadata(alias="cleanAutoconfOnShutdown"), pydantic.Field(alias="cleanAutoconfOnShutdown")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
