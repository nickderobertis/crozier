

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_modification import FeatureModification


class FeatureModificationList(UniversalBaseModel):
    """
    An object describing modifications of features. Contains feature data being provided as
    GeoJSON FeatureCollections (see [RFC-7946](https://tools.ietf.org/html/rfc7946))
    or (in case of deletions) a list of feature IDs.
    """

    type: str
    modifications: typing.Optional[typing.List[FeatureModification]] = pydantic.Field(default=None)
    """
    A list of FeatureModification objects
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
