

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_qrewrite_account_provenance_data_sources_item import QualityQrewriteAccountProvenanceDataSourcesItem
from .quality_qrewrite_account_provenance_google_account import QualityQrewriteAccountProvenanceGoogleAccount
from .quality_qrewrite_account_provenance_third_party_account import QualityQrewriteAccountProvenanceThirdPartyAccount


class QualityQrewriteAccountProvenance(UniversalBaseModel):
    """
    Used to annotate the source of cross-account personal data. See go/cross-account-understanding.
    """

    data_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityQrewriteAccountProvenanceDataSourcesItem]],
        FieldMetadata(alias="dataSources"),
        pydantic.Field(alias="dataSources"),
    ] = None
    google_account: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteAccountProvenanceGoogleAccount],
        FieldMetadata(alias="googleAccount"),
        pydantic.Field(alias="googleAccount"),
    ] = None
    third_party_account: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteAccountProvenanceThirdPartyAccount],
        FieldMetadata(alias="thirdPartyAccount"),
        pydantic.Field(
            alias="thirdPartyAccount",
            description="Note google_account and third_party_account could both exist. For example, a user could share her Spotify account with other users registered on the same device.",
        ),
    ] = None
    """
    Note google_account and third_party_account could both exist. For example, a user could share her Spotify account with other users registered on the same device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
