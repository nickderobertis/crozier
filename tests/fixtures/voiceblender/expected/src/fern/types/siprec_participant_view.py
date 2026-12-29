

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SiprecParticipantView(UniversalBaseModel):
    participant_id: str = pydantic.Field()
    """
    The participant_id attribute from the recording metadata document.
    """

    aor: typing.Optional[str] = pydantic.Field(default=None)
    """
    The participant's address of record, e.g. "sip:alice@example.com".
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The participant's display name, when the metadata carries one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
