

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.oidc_custom_sub import OidcCustomSub
from ..types.oidc_custom_sub_org import OidcCustomSubOrg
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOidcClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_custom_oidc_sub_claim_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcCustomSub]:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcCustomSub]
            Successfully retrieved OIDC customization
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/oidc/customization/sub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcCustomSub,
                    parse_obj_as(
                        type_=OidcCustomSub,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_custom_oidc_sub_claim_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        use_default: typing.Optional[bool] = OMIT,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Sets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        use_default : typing.Optional[bool]

        include_claim_keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/oidc/customization/sub",
            method="PUT",
            json={
                "use_default": use_default,
                "include_claim_keys": include_claim_keys,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_custom_oidc_sub_claim_for_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcCustomSubOrg]:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcCustomSubOrg]
            Successfully retrieved OIDC customization
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/oidc/customization/sub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcCustomSubOrg,
                    parse_obj_as(
                        type_=OidcCustomSubOrg,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_custom_oidc_sub_claim_for_org(
        self,
        org: str,
        *,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Creates or updates the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        include_claim_keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/oidc/customization/sub",
            method="PUT",
            json={
                "include_claim_keys": include_claim_keys,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawOidcClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_custom_oidc_sub_claim_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcCustomSub]:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcCustomSub]
            Successfully retrieved OIDC customization
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/oidc/customization/sub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcCustomSub,
                    parse_obj_as(
                        type_=OidcCustomSub,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_custom_oidc_sub_claim_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        use_default: typing.Optional[bool] = OMIT,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Sets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        use_default : typing.Optional[bool]

        include_claim_keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/oidc/customization/sub",
            method="PUT",
            json={
                "use_default": use_default,
                "include_claim_keys": include_claim_keys,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_custom_oidc_sub_claim_for_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcCustomSubOrg]:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcCustomSubOrg]
            Successfully retrieved OIDC customization
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/oidc/customization/sub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcCustomSubOrg,
                    parse_obj_as(
                        type_=OidcCustomSubOrg,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_custom_oidc_sub_claim_for_org(
        self,
        org: str,
        *,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Creates or updates the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        include_claim_keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/oidc/customization/sub",
            method="PUT",
            json={
                "include_claim_keys": include_claim_keys,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
