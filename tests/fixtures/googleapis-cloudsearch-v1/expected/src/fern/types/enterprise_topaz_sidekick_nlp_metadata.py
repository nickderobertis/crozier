

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnterpriseTopazSidekickNlpMetadata(UniversalBaseModel):
    """
    Metadata about the NLP interpretation of the query.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence of the interpretation that generated this card.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
