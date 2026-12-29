

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .psk_config_all_of_config_type import PskConfigAllOfConfigType


class PskConfigAllOf(UniversalBaseModel):
    config_type: typing_extensions.Annotated[
        typing.Optional[PskConfigAllOfConfigType], FieldMetadata(alias="configType"), pydantic.Field(alias="configType")
    ] = None
    password: str = pydantic.Field()
    """
    password of used ssid
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
