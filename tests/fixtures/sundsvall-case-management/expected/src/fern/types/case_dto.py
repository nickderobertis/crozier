

import typing

from .bygg_r_case_dto import ByggRCaseDto
from .ecos_case_dto import EcosCaseDto
from .future_case_dto import FutureCaseDto
from .other_case_dto import OtherCaseDto

CaseDto = typing.Union[ByggRCaseDto, EcosCaseDto, OtherCaseDto, FutureCaseDto]
