

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_calypso_apps_universal_au_live_op_detail import QualityCalypsoAppsUniversalAuLiveOpDetail


class QualityCalypsoAppsUniversalAuLiveOpsDetailInfo(UniversalBaseModel):
    """
    Stores all possible LiveOps/LiveEvents that are eligible to be shown for an app.
    """

    live_op_events: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityCalypsoAppsUniversalAuLiveOpDetail]],
        FieldMetadata(alias="liveOpEvents"),
        pydantic.Field(alias="liveOpEvents"),
    ] = None
    package_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="packageName"), pydantic.Field(alias="packageName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
