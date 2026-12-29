

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CheckpointPart(UniversalBaseModel):
    id: str
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    message_id: typing_extensions.Annotated[str, FieldMetadata(alias="messageID"), pydantic.Field(alias="messageID")]
    checkpoint_dir: typing_extensions.Annotated[
        str, FieldMetadata(alias="checkpointDir"), pydantic.Field(alias="checkpointDir")
    ]
    checkpoint_number: typing_extensions.Annotated[
        float, FieldMetadata(alias="checkpointNumber"), pydantic.Field(alias="checkpointNumber")
    ]
    covered_up_to: typing_extensions.Annotated[
        str, FieldMetadata(alias="coveredUpTo"), pydantic.Field(alias="coveredUpTo")
    ]
    digest_up_to: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="digestUpTo"), pydantic.Field(alias="digestUpTo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
