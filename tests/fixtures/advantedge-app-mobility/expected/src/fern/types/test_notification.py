

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .test_notification_links import TestNotificationLinks


class TestNotification(UniversalBaseModel):
    notification_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="notificationType"),
        pydantic.Field(alias="notificationType", description='Shall be set to "TestNotification".'),
    ]
    """
    Shall be set to "TestNotification".
    """

    links: typing_extensions.Annotated[
        TestNotificationLinks,
        FieldMetadata(alias="_links"),
        pydantic.Field(alias="_links", description="Hyperlink related to the resource."),
    ]
    """
    Hyperlink related to the resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
