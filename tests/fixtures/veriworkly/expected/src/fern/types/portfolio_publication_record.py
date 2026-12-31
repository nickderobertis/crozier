

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_publication_record_status import PortfolioPublicationRecordStatus
from .portfolio_publication_record_template_id import PortfolioPublicationRecordTemplateId


class PortfolioPublicationRecord(UniversalBaseModel):
    """
    The stored publication row as the owner sees it. This is a different shape from the public read
    endpoint: it exposes the owner-only bookkeeping columns and has no `isPremium`.
    """

    id: str
    user_id: typing_extensions.Annotated[str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId")]
    document_id: typing_extensions.Annotated[str, FieldMetadata(alias="documentId"), pydantic.Field(alias="documentId")]
    subdomain: str
    template_id: typing_extensions.Annotated[
        PortfolioPublicationRecordTemplateId, FieldMetadata(alias="templateId"), pydantic.Field(alias="templateId")
    ]
    snapshot: typing.Dict[str, typing.Any]
    status: PortfolioPublicationRecordStatus
    published_revision: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="publishedRevision"),
        pydantic.Field(alias="publishedRevision", description="The draft `revision` that was published."),
    ]
    """
    The draft `revision` that was published.
    """

    suspension_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="suspensionReason"),
        pydantic.Field(
            alias="suspensionReason",
            description="One of `grace_expired` or `user_unpublished` when the portfolio is suspended.",
        ),
    ] = None
    """
    One of `grace_expired` or `user_unpublished` when the portfolio is suspended.
    """

    suspended_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="suspendedAt"), pydantic.Field(alias="suspendedAt")
    ] = None
    published_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="publishedAt"), pydantic.Field(alias="publishedAt")
    ]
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
