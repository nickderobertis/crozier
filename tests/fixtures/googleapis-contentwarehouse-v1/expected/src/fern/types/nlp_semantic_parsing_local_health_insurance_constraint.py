

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_local_health_insurance_constraint_network import (
    NlpSemanticParsingLocalHealthInsuranceConstraintNetwork,
)


class NlpSemanticParsingLocalHealthInsuranceConstraint(UniversalBaseModel):
    """
    Constraint for the health insurance network of a provider.
    """

    network: typing.Optional[NlpSemanticParsingLocalHealthInsuranceConstraintNetwork] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
