

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_user_report_human_label_racy_level import DrishtiVesperUserReportHumanLabelRacyLevel


class DrishtiVesperUserReportHumanLabel(UniversalBaseModel):
    """
    Proto holding values for details about human labels.
    """

    racy_level: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportHumanLabelRacyLevel],
        FieldMetadata(alias="racyLevel"),
        pydantic.Field(alias="racyLevel"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
