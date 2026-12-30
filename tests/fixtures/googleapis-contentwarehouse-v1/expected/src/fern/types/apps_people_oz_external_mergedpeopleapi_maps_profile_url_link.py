

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiMapsProfileUrlLink(UniversalBaseModel):
    anchor_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anchorText"),
        pydantic.Field(
            alias="anchorText",
            description="Anchor text to be displayed as clickable link. If not present, the URL should be displayed directly.",
        ),
    ] = None
    """
    Anchor text to be displayed as clickable link. If not present, the URL should be displayed directly.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to be linked to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
