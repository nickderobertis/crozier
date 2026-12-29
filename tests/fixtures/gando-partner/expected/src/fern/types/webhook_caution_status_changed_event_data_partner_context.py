

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookCautionStatusChangedEventDataPartnerContext(UniversalBaseModel):
    """
    Partner context for cautions created through Partner API Key flow. Present only for partner-linked cautions.
    """

    partner_id: str = pydantic.Field()
    """
    Partner unique identifier
    """

    partner_name: str = pydantic.Field()
    """
    Partner display name
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Partner-side rental-operator / account identifier when available
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
