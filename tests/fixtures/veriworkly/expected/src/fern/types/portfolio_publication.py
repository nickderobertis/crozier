

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_publication_status import PortfolioPublicationStatus
from .portfolio_publication_template_id import PortfolioPublicationTemplateId


class PortfolioPublication(UniversalBaseModel):
    id: typing.Optional[str] = None
    subdomain: typing.Optional[str] = None
    template_id: typing_extensions.Annotated[
        typing.Optional[PortfolioPublicationTemplateId],
        FieldMetadata(alias="templateId"),
        pydantic.Field(alias="templateId"),
    ] = None
    snapshot: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Published portfolio content snapshot (validated against the portfolio content schema at publish time).
    """

    status: typing.Optional[PortfolioPublicationStatus] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    is_premium: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPremium"),
        pydantic.Field(
            alias="isPremium",
            description="Whether the owner currently has an active portfolio_pro/bundle subscription.",
        ),
    ] = None
    """
    Whether the owner currently has an active portfolio_pro/bundle subscription.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
