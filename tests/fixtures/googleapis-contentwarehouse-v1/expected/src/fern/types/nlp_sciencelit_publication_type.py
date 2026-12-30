

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpSciencelitPublicationType(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name for the publication type, e.g. "Journal Article"
    """

    ui: typing.Optional[str] = pydantic.Field(default=None)
    """
    MeSH unique identifiers for publication types, e.g. "D016428"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
