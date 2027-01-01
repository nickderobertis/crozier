

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subscription import Subscription


class PatchedOrganisationSerializerFull(UniversalBaseModel):
    id: typing.Optional[int] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    name: typing.Optional[str] = None
    created_date: typing.Optional[dt.datetime] = None
    webhook_notification_email: typing.Optional[str] = None
    num_seats: typing.Optional[int] = None
    subscription: typing.Optional[Subscription] = None
    role: typing.Optional[str] = None
    persist_trait_data: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable this if you don't want Flagsmith to store trait data for this org's identities.
    """

    block_access_to_admin: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable this to block all the access to admin interface for the organisation
    """

    restrict_project_create_to_admin: typing.Optional[bool] = None
    force2fa: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="force_2fa"), pydantic.Field(alias="force_2fa")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
