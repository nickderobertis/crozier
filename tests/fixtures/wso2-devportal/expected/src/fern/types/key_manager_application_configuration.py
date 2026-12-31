

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .key_manager_application_configuration_default import KeyManagerApplicationConfigurationDefault
from .key_manager_application_configuration_values_item import KeyManagerApplicationConfigurationValuesItem


class KeyManagerApplicationConfiguration(UniversalBaseModel):
    name: typing.Optional[str] = None
    label: typing.Optional[str] = None
    type: typing.Optional[str] = None
    required: typing.Optional[bool] = None
    mask: typing.Optional[bool] = None
    multiple: typing.Optional[bool] = None
    tooltip: typing.Optional[str] = None
    default: typing.Optional[KeyManagerApplicationConfigurationDefault] = None
    values: typing.Optional[typing.List[KeyManagerApplicationConfigurationValuesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
