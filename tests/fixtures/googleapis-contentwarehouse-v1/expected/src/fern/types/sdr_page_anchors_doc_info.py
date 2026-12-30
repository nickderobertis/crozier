

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sdr_page_anchors_sitelink import SdrPageAnchorsSitelink
from .sdr_page_anchors_sitelink_wrapper import SdrPageAnchorsSitelinkWrapper


class SdrPageAnchorsDocInfo(UniversalBaseModel):
    articleness: typing.Optional[float] = None
    page_anchors: typing_extensions.Annotated[
        typing.Optional[typing.List[SdrPageAnchorsSitelink]],
        FieldMetadata(alias="pageAnchors"),
        pydantic.Field(alias="pageAnchors"),
    ] = None
    qscore: typing.Optional[float] = None
    sitelink_wrapper: typing_extensions.Annotated[
        typing.Optional[typing.List[SdrPageAnchorsSitelinkWrapper]],
        FieldMetadata(alias="sitelinkWrapper"),
        pydantic.Field(alias="sitelinkWrapper"),
    ] = None
    text_richness: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="textRichness"), pydantic.Field(alias="textRichness")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
