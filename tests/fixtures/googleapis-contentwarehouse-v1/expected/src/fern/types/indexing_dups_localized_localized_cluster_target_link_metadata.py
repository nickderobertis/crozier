

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingDupsLocalizedLocalizedClusterTargetLinkMetadata(UniversalBaseModel):
    """
    Information derived from alexandria when processing the cross-link validation (e.g. when this was done the last time, or when we started to see the outlink for the first time).
    """

    first_seen_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstSeenMs"),
        pydantic.Field(
            alias="firstSeenMs", description="When was the first time a link seen. Defaults to last crawled timestamp."
        ),
    ] = None
    """
    When was the first time a link seen. Defaults to last crawled timestamp.
    """

    last_verified_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastVerifiedMs"),
        pydantic.Field(
            alias="lastVerifiedMs",
            description="When was the last time a link validated. Validation is the process of (re)reading the relevant information for a linked document from its respective row in the document table. Data needed for understanding the correctness of the cluster is copied over to have it available locally.",
        ),
    ] = None
    """
    When was the last time a link validated. Validation is the process of (re)reading the relevant information for a linked document from its respective row in the document table. Data needed for understanding the correctness of the cluster is copied over to have it available locally.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
