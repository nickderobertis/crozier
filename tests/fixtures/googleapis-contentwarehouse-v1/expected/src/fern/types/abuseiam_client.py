

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_client_id import AbuseiamClientId


class AbuseiamClient(UniversalBaseModel):
    """
    A client is be a Google product, or subproduct that provides content for AbuseIAm to classify.
    """

    id: typing.Optional[AbuseiamClientId] = None
    subservice: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the subservice within a client. This subservice can be used to affect the flow of decision script, or selection of backend classifiers. For example, StreetView may want to specify a panel is insufficiently blurred (maybe there is a lisense plate or public sex, etc), which requires manual review then the subservice might be "blurring".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
