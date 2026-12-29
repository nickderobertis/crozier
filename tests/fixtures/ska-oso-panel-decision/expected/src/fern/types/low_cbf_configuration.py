

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .correlation import Correlation


class LowCbfConfiguration(UniversalBaseModel):
    """
    Class to hold the LOW CBF configuration specification.

    :param do_pst: Boolean indicating that pulsar-timing observations are to be performed.
    :param correlation_spws: List of Correlation objects
    """

    do_pst: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean indicating that pulsar-timing observations are to be performed
    """

    correlation_spws: typing.List[Correlation] = pydantic.Field()
    """
    List of Correlation objects
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
