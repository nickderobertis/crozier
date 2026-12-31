

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .portfolio_publication_record import PortfolioPublicationRecord


class PortfolioUnpublishResponse(UniversalBaseModel):
    success: bool
    message: str
    data: typing.Optional[PortfolioPublicationRecord] = pydantic.Field(default=None)
    """
    The updated publication record with `status: SUSPENDED`, or null when the caller had never
    published a portfolio. No `publicUrl` is included.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
