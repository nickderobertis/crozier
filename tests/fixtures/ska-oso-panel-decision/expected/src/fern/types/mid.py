

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aa2mid import Aa2Mid
from .basic_capabilities_mid import BasicCapabilitiesMid


class Mid(UniversalBaseModel):
    basic_capabilities: BasicCapabilitiesMid
    aa2: typing_extensions.Annotated[Aa2Mid, FieldMetadata(alias="AA2"), pydantic.Field(alias="AA2")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
