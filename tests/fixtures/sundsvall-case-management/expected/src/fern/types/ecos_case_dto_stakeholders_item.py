

import typing

from .organization_dto import OrganizationDto
from .person_dto import PersonDto

EcosCaseDtoStakeholdersItem = typing.Union[OrganizationDto, PersonDto]
