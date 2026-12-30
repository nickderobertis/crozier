

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingSaftSpan(UniversalBaseModel):
    """
    The lowest common denominator of a SAFT annotation is simply the definition of some |category| for a sub-span of the |raw_text| of the query.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Categories can be either syntactic (NNS for fine-grained-POS) or semantics ($Mass for measures).
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="The substring of the raw query spanned by this annotation."),
    ] = None
    """
    The substring of the raw query spanned by this annotation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
