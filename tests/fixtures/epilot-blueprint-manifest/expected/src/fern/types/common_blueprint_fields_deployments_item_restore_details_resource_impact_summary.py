

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary(UniversalBaseModel):
    """
    Counts of resource impact values from the V3 apply result.
    """

    create: typing.Optional[int] = None
    update: typing.Optional[int] = None
    internal_update: typing.Optional[int] = None
    delete: typing.Optional[int] = None
    no_op: typing.Optional[int] = None
    ignored: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
