

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_labeled_span import NlpSaftLabeledSpan


class NlpSaftLabeledSpans(UniversalBaseModel):
    """
    A list of labeled spans of the same type.
    """

    labeled_span: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSaftLabeledSpan]],
        FieldMetadata(alias="labeledSpan"),
        pydantic.Field(alias="labeledSpan"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
