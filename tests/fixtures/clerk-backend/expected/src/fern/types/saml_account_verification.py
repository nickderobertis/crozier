

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clerk_error import ClerkError
from .saml_status import SamlStatus
from .ticket_status import TicketStatus


class SamlAccountVerification_Saml(UniversalBaseModel):
    strategy: typing.Literal["saml"] = "saml"
    status: SamlStatus
    external_verification_redirect_url: typing.Optional[str] = None
    error: typing.Optional[ClerkError] = None
    expire_at: int
    attempts: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SamlAccountVerification_Ticket(UniversalBaseModel):
    strategy: typing.Literal["ticket"] = "ticket"
    status: TicketStatus
    attempts: typing.Optional[int] = None
    expire_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SamlAccountVerification = typing_extensions.Annotated[
    typing.Union[SamlAccountVerification_Saml, SamlAccountVerification_Ticket], pydantic.Field(discriminator="strategy")
]
