

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .verdict_source import VerdictSource
from .verdict_verdict import VerdictVerdict


class Verdict(UniversalBaseModel):
    """
    A user's categorical judgement about one app. Stored in `app_verdicts`,
    with a `CHECK` constraint pinning `verdict` to the three values below.
    """

    app_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appId"),
        pydantic.Field(alias="appId", description="Apple's numeric track ID, as a string."),
    ]
    """
    Apple's numeric track ID, as a string.
    """

    verdict: VerdictVerdict
    rationale: typing.Optional[str] = None
    source: typing.Optional[VerdictSource] = pydantic.Field(default=None)
    """
    `imported` rows come from an audit bundle, not from this endpoint.
    """

    source_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceName"),
        pydantic.Field(
            alias="sourceName", description="Recommender display name when `source` is `imported`; null otherwise."
        ),
    ] = None
    """
    Recommender display name when `source` is `imported`; null otherwise.
    """

    set_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="setAt"), pydantic.Field(alias="setAt")
    ] = None
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
