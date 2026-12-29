

import typing

from .organization_dto import OrganizationDto
from .person_dto import PersonDto

CaseDtoStakeholdersItem = typing.Union[OrganizationDto, PersonDto]
