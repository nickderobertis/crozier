

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class IndexingDocjoinerCDocBuildInfo(UniversalBaseModel):
    """
    Holds extra info except annotations and raw cdoc for buildint the final cdoc.
    """

    extra_message: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="extraMessage"),
        pydantic.Field(alias="extraMessage"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
