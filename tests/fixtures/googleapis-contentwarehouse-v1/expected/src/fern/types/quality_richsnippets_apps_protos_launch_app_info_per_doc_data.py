

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_richsnippets_apps_protos_launchable_app_per_doc_data import (
    QualityRichsnippetsAppsProtosLaunchableAppPerDocData,
)


class QualityRichsnippetsAppsProtosLaunchAppInfoPerDocData(UniversalBaseModel):
    app: typing.Optional[typing.List[QualityRichsnippetsAppsProtosLaunchableAppPerDocData]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
