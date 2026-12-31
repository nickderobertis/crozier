

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_me_publication_status import PortfolioMePublicationStatus


class PortfolioMePublication(UniversalBaseModel):
    subdomain: typing.Optional[str] = None
    status: typing.Optional[PortfolioMePublicationStatus] = None
    published_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="publishedRevision"), pydantic.Field(alias="publishedRevision")
    ] = None
    published_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="publishedAt"), pydantic.Field(alias="publishedAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
