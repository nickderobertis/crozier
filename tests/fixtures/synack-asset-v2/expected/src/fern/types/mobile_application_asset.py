

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset
from .mobile_application_properties import MobileApplicationProperties


class MobileApplicationAsset(Asset):
    mobile_application: typing_extensions.Annotated[
        typing.Optional[MobileApplicationProperties],
        FieldMetadata(alias="mobileApplication"),
        pydantic.Field(alias="mobileApplication"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
