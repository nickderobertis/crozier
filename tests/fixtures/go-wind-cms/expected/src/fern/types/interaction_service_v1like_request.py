

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interaction_service_v1like_request_target_type import InteractionServiceV1LikeRequestTargetType


class InteractionServiceV1LikeRequest(UniversalBaseModel):
    target_type: typing_extensions.Annotated[
        typing.Optional[InteractionServiceV1LikeRequestTargetType],
        FieldMetadata(alias="targetType"),
        pydantic.Field(alias="targetType"),
    ] = None
    target_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="targetId"), pydantic.Field(alias="targetId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
