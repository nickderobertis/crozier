

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .webutil_html_types_safe_html_proto import WebutilHtmlTypesSafeHtmlProto


class ResearchScienceSearchCitation(UniversalBaseModel):
    """
    Reference to the citation in Google scholar.
    """

    citation: typing.Optional[str] = None
    safe_html_citation: typing_extensions.Annotated[
        typing.Optional[WebutilHtmlTypesSafeHtmlProto],
        FieldMetadata(alias="safeHtmlCitation"),
        pydantic.Field(
            alias="safeHtmlCitation", description="The citation after HTML sanitation. Used only by the front-end."
        ),
    ] = None
    """
    The citation after HTML sanitation. Used only by the front-end.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
