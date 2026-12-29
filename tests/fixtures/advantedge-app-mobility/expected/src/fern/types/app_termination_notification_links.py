

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link_type import LinkType


class AppTerminationNotificationLinks(UniversalBaseModel):
    subscription: LinkType
    confirm_termination: typing_extensions.Annotated[
        typing.Optional[LinkType], FieldMetadata(alias="confirmTermination"), pydantic.Field(alias="confirmTermination")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
