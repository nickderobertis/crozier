

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class OpenByPasswordResponse(UniversalBaseModel):
    allow: bool
    expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the pass stops being redeemable.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The app's name, on an allow and with `password_required` and `password_wrong`.
    """

    pass_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pass"),
        pydantic.Field(
            alias="pass", description="The pass, on an allow. Sent once, in the query of one redirect to the host."
        ),
    ] = None
    """
    The pass, on an allow. Sent once, in the query of one redirect to the host.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    On a refusal, `no_password`, `password_required`, `password_wrong`, `app_not_found`, `host_mismatch`, or another reason of the authorizer's.
    """

    session: typing.Optional[str] = pydantic.Field(default=None)
    """
    On an allow, the session of the visit, 32 bytes in hex, which the gate names in its own cookie so that a sign-out there ends it.
    """

    session_expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the session ends.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
