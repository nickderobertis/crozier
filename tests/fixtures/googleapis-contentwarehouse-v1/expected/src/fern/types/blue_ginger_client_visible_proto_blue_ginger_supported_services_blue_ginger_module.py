

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blue_ginger_client_visible_proto_blue_ginger_supported_services_blue_ginger_module_use_case import (
    BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase,
)


class BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModule(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Module name, e.g. hairdresser_reservation. from quality/views/extraction/kcube/bg/modules/modules.bzl.
    """

    services: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Services of this module that are supported by the business, e.g. haircuts.
    """

    use_case: typing_extensions.Annotated[
        typing.Optional[BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase],
        FieldMetadata(alias="useCase"),
        pydantic.Field(alias="useCase"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
