

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_with_details_details import AlertWithDetailsDetails
from .alert_with_details_type import AlertWithDetailsType


class AlertWithDetails(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the alert
    """

    type: AlertWithDetailsType
    details: AlertWithDetailsDetails
    saved_search_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="savedSearchId"),
        pydantic.Field(alias="savedSearchId", description="ID of the associated saved search"),
    ]
    """
    ID of the associated saved search
    """

    slack_names: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="slackNames"),
        pydantic.Field(alias="slackNames", description="Slack usernames to notify"),
    ]
    """
    Slack usernames to notify
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="ID of the alert owner")
    ]
    """
    ID of the alert owner
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
