

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associate_id import AssociateId
from .link import Link
from .time_stamp import TimeStamp


class AdjacentAppInfoNotification(UniversalBaseModel):
    notification_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="notificationType"),
        pydantic.Field(alias="notificationType", description='Shall be set to "AdjacentAppInfoNotification".'),
    ]
    """
    Shall be set to "AdjacentAppInfoNotification".
    """

    time_stamp: typing_extensions.Annotated[
        typing.Optional[TimeStamp],
        FieldMetadata(alias="timeStamp"),
        pydantic.Field(alias="timeStamp", description="Date and time of the generation of the notification"),
    ] = None
    """
    Date and time of the generation of the notification
    """

    associate_id: typing_extensions.Annotated[
        typing.Optional[typing.List[AssociateId]],
        FieldMetadata(alias="associateId"),
        pydantic.Field(alias="associateId", description="1 to N identifiers to associate the information for specific"),
    ] = None
    """
    1 to N identifiers to associate the information for specific
    """

    adjacent_app_info: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="adjacentAppInfo"),
        pydantic.Field(alias="adjacentAppInfo"),
    ] = None
    links: typing_extensions.Annotated[Link, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
