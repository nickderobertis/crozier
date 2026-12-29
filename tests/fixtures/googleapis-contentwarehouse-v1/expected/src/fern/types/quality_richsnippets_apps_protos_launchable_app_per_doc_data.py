

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_richsnippets_apps_protos_launchable_app_per_doc_data_index_status import (
    QualityRichsnippetsAppsProtosLaunchableAppPerDocDataIndexStatus,
)


class QualityRichsnippetsAppsProtosLaunchableAppPerDocData(UniversalBaseModel):
    """
    A subset of LaunchableApplication, which is stored in the PerDocData proto (indexer/perdocdata/perdocdata.proto) and thus stored in the Search Mustang index. It is used to identify documents containing app links at serving time by SuperRoot. A subset of LaunchableApplication is used to save on storage requirements.
    """

    index_status: typing_extensions.Annotated[
        typing.Optional[QualityRichsnippetsAppsProtosLaunchableAppPerDocDataIndexStatus],
        FieldMetadata(alias="indexStatus"),
        pydantic.Field(alias="indexStatus"),
    ] = None
    package_id_fingerprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packageIdFingerprint"),
        pydantic.Field(
            alias="packageIdFingerprint",
            description="Android package id of the application associated with this document (example: 'com.imdb.mobile'), encoded with the Fingerprint2011() function.",
        ),
    ] = None
    """
    Android package id of the application associated with this document (example: 'com.imdb.mobile'), encoded with the Fingerprint2011() function.
    """

    per_app_info_encoded: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="perAppInfoEncoded"),
        pydantic.Field(
            alias="perAppInfoEncoded",
            description="A subset of the data in the PerAppInfo message, encoded to save on space. See quality/calypso/utils/app_info_utils.h for encoding/decoding.",
        ),
    ] = None
    """
    A subset of the data in the PerAppInfo message, encoded to save on space. See quality/calypso/utils/app_info_utils.h for encoding/decoding.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
