

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class MintAccessPassResponse(UniversalBaseModel):
    allow: bool
    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    On a refusal, the address the visitor is signed in with.
    """

    expires_at: typing.Optional[dt.datetime] = None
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
    On a refusal, `session`, `app_not_found`, `host_mismatch`, or the authorizer's reason.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
