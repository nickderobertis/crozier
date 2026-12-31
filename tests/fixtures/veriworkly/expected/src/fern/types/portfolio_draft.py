

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_draft_template_id import PortfolioDraftTemplateId


class PortfolioDraft(UniversalBaseModel):
    """
    A trimmed projection of the caller's PORTFOLIO-type Document — not a full `Document`. Only the
    fields below are selected.
    """

    id: str
    slug: str = pydantic.Field()
    """
    Kept in sync with the portfolio subdomain.
    """

    template_id: typing_extensions.Annotated[
        PortfolioDraftTemplateId, FieldMetadata(alias="templateId"), pydantic.Field(alias="templateId")
    ]
    content: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    The saved portfolio content snapshot.
    """

    revision: int = pydantic.Field()
    """
    Send this back as `revision` when saving or publishing.
    """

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
