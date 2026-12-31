

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_binding import ContentBinding
from .correction_field import CorrectionField
from .external_id_overrides import ExternalIdOverrides
from .metadata_overrides import MetadataOverrides
from .release_name_overrides import ReleaseNameOverrides


class StoredReleaseCorrectionsV1(UniversalBaseModel):
    content_bindings: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, ContentBinding]],
        FieldMetadata(alias="contentBindings"),
        pydantic.Field(alias="contentBindings"),
    ] = None
    identity: ExternalIdOverrides
    identity_reset_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[CorrectionField]],
        FieldMetadata(alias="identityResetFields"),
        pydantic.Field(alias="identityResetFields"),
    ] = None
    metadata: MetadataOverrides
    release_name: typing_extensions.Annotated[
        ReleaseNameOverrides, FieldMetadata(alias="releaseName"), pydantic.Field(alias="releaseName")
    ]
    source_fingerprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceFingerprint"), pydantic.Field(alias="sourceFingerprint")
    ] = None
    stale_content_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[CorrectionField]],
        FieldMetadata(alias="staleContentFields"),
        pydantic.Field(alias="staleContentFields"),
    ] = None
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
