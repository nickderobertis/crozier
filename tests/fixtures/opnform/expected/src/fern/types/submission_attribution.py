

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SubmissionAttribution(UniversalBaseModel):
    """
    Allowlisted campaign attribution. Values are strings with a maximum length of 2,048 characters.
    """

    utm_source: typing.Optional[str] = None
    utm_medium: typing.Optional[str] = None
    utm_campaign: typing.Optional[str] = None
    utm_id: typing.Optional[str] = None
    utm_term: typing.Optional[str] = None
    utm_content: typing.Optional[str] = None
    utm_source_platform: typing.Optional[str] = None
    utm_creative_format: typing.Optional[str] = None
    utm_marketing_tactic: typing.Optional[str] = None
    gclid: typing.Optional[str] = None
    gbraid: typing.Optional[str] = None
    wbraid: typing.Optional[str] = None
    dclid: typing.Optional[str] = None
    fbclid: typing.Optional[str] = None
    ttclid: typing.Optional[str] = None
    msclkid: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
