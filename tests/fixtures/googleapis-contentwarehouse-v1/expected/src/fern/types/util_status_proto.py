

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class UtilStatusProto(UniversalBaseModel):
    """
    Wire-format for a Status object
    """

    canonical_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="canonicalCode"),
        pydantic.Field(
            alias="canonicalCode",
            description="The canonical error code (see codes.proto) that most closely corresponds to this status. This may be missing, and in the common case of the generic space, it definitely will be.",
        ),
    ] = None
    """
    The canonical error code (see codes.proto) that most closely corresponds to this status. This may be missing, and in the common case of the generic space, it definitely will be.
    """

    code: typing.Optional[int] = pydantic.Field(default=None)
    """
    Numeric code drawn from the space specified below. Often, this is the canonical error space, and code is drawn from google3/util/task/codes.proto
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detail message
    """

    message_set: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="messageSet"),
        pydantic.Field(
            alias="messageSet", description="message_set associates an arbitrary proto message with the status."
        ),
    ] = None
    """
    message_set associates an arbitrary proto message with the status.
    """

    space: typing.Optional[str] = pydantic.Field(default=None)
    """
    The following are usually only present when code != 0 Space to which this status belongs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
