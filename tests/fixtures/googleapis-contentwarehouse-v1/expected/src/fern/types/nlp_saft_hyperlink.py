

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_phrase import NlpSaftPhrase


class NlpSaftHyperlink(UniversalBaseModel):
    """
    A link on an HTML page.
    """

    anchor_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anchorText"),
        pydantic.Field(alias="anchorText", description="Clean anchor text (no HTML markup)."),
    ] = None
    """
    Clean anchor text (no HTML markup).
    """

    byte_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteEnd"),
        pydantic.Field(alias="byteEnd", description="note: inclusive"),
    ] = None
    """
    note: inclusive
    """

    byte_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteStart"),
        pydantic.Field(
            alias="byteStart",
            description="begin/end options are for goldmine AnnotationsFinder to locate the offsets of saft tokens. Start is inclusive by default and end is marked. The indices of the first and last byte covered by the hyperlink.",
        ),
    ] = None
    """
    begin/end options are for goldmine AnnotationsFinder to locate the offsets of saft tokens. Start is inclusive by default and end is marked. The indices of the first and last byte covered by the hyperlink.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    The indices of the first and last token covered by the hyperlink.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    (Absolute) URL that the links to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
