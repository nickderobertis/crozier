

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .eappeap_config_all_of_config_type import EappeapConfigAllOfConfigType


class EappeapConfigAllOf(UniversalBaseModel):
    config_type: typing_extensions.Annotated[
        typing.Optional[EappeapConfigAllOfConfigType],
        FieldMetadata(alias="configType"),
        pydantic.Field(alias="configType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
