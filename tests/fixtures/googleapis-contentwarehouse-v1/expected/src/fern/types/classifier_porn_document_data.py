

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .classifier_porn_classifier_data import ClassifierPornClassifierData
from .classifier_porn_site_data import ClassifierPornSiteData


class ClassifierPornDocumentData(UniversalBaseModel):
    """
    Next ID: 3
    """

    classifierdata: typing.Optional[ClassifierPornClassifierData] = None
    sitedata: typing.Optional[ClassifierPornSiteData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
