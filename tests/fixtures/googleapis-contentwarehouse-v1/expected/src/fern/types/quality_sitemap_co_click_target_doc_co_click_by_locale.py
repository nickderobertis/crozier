

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualitySitemapCoClickTargetDocCoClickByLocale(UniversalBaseModel):
    co_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="coClicks"), pydantic.Field(alias="coClicks")
    ] = None
    co_clicks_capped: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="coClicksCapped"), pydantic.Field(alias="coClicksCapped")
    ] = None
    co_clicks_parent: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="coClicksParent"), pydantic.Field(alias="coClicksParent")
    ] = None
    locale: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
