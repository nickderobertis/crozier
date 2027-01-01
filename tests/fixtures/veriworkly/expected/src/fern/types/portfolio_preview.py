

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_preview_template_id import PortfolioPreviewTemplateId


class PortfolioPreview(UniversalBaseModel):
    """
    Same projection as `PortfolioDraft` minus `slug`.
    """

    id: str
    template_id: typing_extensions.Annotated[
        PortfolioPreviewTemplateId, FieldMetadata(alias="templateId"), pydantic.Field(alias="templateId")
    ]
    content: typing.Dict[str, typing.Any]
    revision: int
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
