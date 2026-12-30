

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingSaftMeasure(UniversalBaseModel):
    """
    Identifies a measure, like '53 pounds' in a query.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Defines the category of measure, like $Mass.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="The substring of the raw query spanned by this annotation."),
    ] = None
    """
    The substring of the raw query spanned by this annotation.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The numerical value of the measure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
