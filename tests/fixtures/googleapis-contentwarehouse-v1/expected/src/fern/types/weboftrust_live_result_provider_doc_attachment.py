

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WeboftrustLiveResultProviderDocAttachment(UniversalBaseModel):
    """
    Per-provider attachment of a LiveResult. Used to identify pages for which result-based triggering of Live Results should appear. Theoretically there can be more than one attachment per web document, so we keep them as a repeated field of the LiveResultsDocAttachment. Next ID: 4
    """

    provider_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="providerId"), pydantic.Field(alias="providerId")
    ] = None
    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tag that specifies the use-case within provider's data. It appears as a string in Alexandria signal and in the DocJoins. During the indexing stage this field will be converted to a 64-bit fingerprint to save space. See the "tag_fp" field, below.
    """

    tag_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tagFp"),
        pydantic.Field(
            alias="tagFp",
            description='A fingerprint of the "tag" field, automatically calculated during the indexing stage. Will be used as a key for fetching the data.',
        ),
    ] = None
    """
    A fingerprint of the "tag" field, automatically calculated during the indexing stage. Will be used as a key for fetching the data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
