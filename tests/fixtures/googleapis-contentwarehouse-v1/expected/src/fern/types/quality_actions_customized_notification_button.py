

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_actions_customized_notification_payload import QualityActionsCustomizedNotificationPayload


class QualityActionsCustomizedNotificationButton(UniversalBaseModel):
    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    REQUIRED. text for the button label
    """

    tap_action: typing_extensions.Annotated[
        typing.Optional[QualityActionsCustomizedNotificationPayload],
        FieldMetadata(alias="tapAction"),
        pydantic.Field(alias="tapAction", description="REQUIRED. tap action for the button"),
    ] = None
    """
    REQUIRED. tap action for the button
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
