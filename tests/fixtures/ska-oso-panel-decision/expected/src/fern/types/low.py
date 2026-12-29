

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aa2low import Aa2Low
from .basic_capabilities_low import BasicCapabilitiesLow


class Low(UniversalBaseModel):
    basic_capabilities: BasicCapabilitiesLow
    aa2: typing_extensions.Annotated[Aa2Low, FieldMetadata(alias="AA2"), pydantic.Field(alias="AA2")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
