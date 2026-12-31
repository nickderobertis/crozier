

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .referral_status import ReferralStatus


class Referral(UniversalBaseModel):
    """
    A referral/consultation on an errand, with the receiving authority, due date and status.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id
    """

    authority: typing.Optional[str] = pydantic.Field(default=None)
    """
    The receiving authority (namespace-defined)
    """

    recipient: typing.Optional[str] = pydantic.Field(default=None)
    """
    Recipient (name/unit)
    """

    sent_at: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="sentAt"),
        pydantic.Field(alias="sentAt", description="Date the referral was sent. Defaults to today when omitted."),
    ] = None
    """
    Date the referral was sent. Defaults to today when omitted.
    """

    due_at: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="dueAt"),
        pydantic.Field(alias="dueAt", description="Response due date"),
    ] = None
    """
    Response due date
    """

    response_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="responseText"),
        pydantic.Field(alias="responseText", description="Response to the referral"),
    ] = None
    """
    Response to the referral
    """

    status: typing.Optional[ReferralStatus] = pydantic.Field(default=None)
    """
    Status
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
