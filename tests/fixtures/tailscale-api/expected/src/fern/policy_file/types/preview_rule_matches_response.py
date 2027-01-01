

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .preview_rule_matches_response_matches_item import PreviewRuleMatchesResponseMatchesItem


class PreviewRuleMatchesResponse(UniversalBaseModel):
    matches: typing.List[PreviewRuleMatchesResponseMatchesItem]
    type: str = pydantic.Field()
    """
    Echoes the `type` provided in the request.
    """

    preview_for: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="previewFor"),
        pydantic.Field(alias="previewFor", description="Echoes the `previewFor` provided in the request."),
    ]
    """
    Echoes the `previewFor` provided in the request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
