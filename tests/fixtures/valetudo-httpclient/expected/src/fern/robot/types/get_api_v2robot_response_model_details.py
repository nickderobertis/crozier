

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_response_model_details_supported_attachments_item import (
    GetApiV2RobotResponseModelDetailsSupportedAttachmentsItem,
)


class GetApiV2RobotResponseModelDetails(UniversalBaseModel):
    supported_attachments: typing_extensions.Annotated[
        typing.Optional[typing.List[GetApiV2RobotResponseModelDetailsSupportedAttachmentsItem]],
        FieldMetadata(alias="supportedAttachments"),
        pydantic.Field(
            alias="supportedAttachments", description="Attachments that are detected and reported by the robot"
        ),
    ] = None
    """
    Attachments that are detected and reported by the robot
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
