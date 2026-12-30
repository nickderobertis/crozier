

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_common_structure_based_routine import (
    AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutine,
)


class AssistantVerticalsHomeautomationProtoAttribute(UniversalBaseModel):
    """
    Protos representing device or structure attributes. See go/hgs-attributes-protos. Only protos approved and formalized by assistant/HG team should be added here.
    """

    structure_based_routine: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutine],
        FieldMetadata(alias="structureBasedRoutine"),
        pydantic.Field(alias="structureBasedRoutine"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
