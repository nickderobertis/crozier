

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_dnd_configuration_end import ValetudoDndConfigurationEnd
from .valetudo_dnd_configuration_start import ValetudoDndConfigurationStart


class ValetudoDndConfiguration(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    start: typing.Optional[ValetudoDndConfigurationStart] = None
    end: typing.Optional[ValetudoDndConfigurationEnd] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
