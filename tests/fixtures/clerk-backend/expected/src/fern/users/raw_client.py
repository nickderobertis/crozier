

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clerk_errors import ClerkErrors
from ..types.deleted_object import DeletedObject
from ..types.organization_memberships import OrganizationMemberships
from ..types.total_count import TotalCount
from ..types.user import User
from ..types.users_disable_mfa_response import UsersDisableMfaResponse
from ..types.users_get_o_auth_access_token_response import UsersGetOAuthAccessTokenResponse
from ..types.users_list_sorted_by_creation_date_response import UsersListSortedByCreationDateResponse
from ..types.users_verify_password_response import UsersVerifyPasswordResponse
from ..types.users_verify_totp_response import UsersVerifyTotpResponse
from .types.users_create_new_user_request_password_hasher import UsersCreateNewUserRequestPasswordHasher
from .types.users_update_user_attributes_request_password_hasher import UsersUpdateUserAttributesRequestPasswordHasher
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listsortedbycreationdate(
        self,
        *,
        email_address: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        phone_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        external_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        username: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        web3wallet: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        organization_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        query: typing.Optional[str] = None,
        last_active_at_since: typing.Optional[int] = None,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsersListSortedByCreationDateResponse]:
        """
        Returns a list of all users.
        The users are returned sorted by creation date, with the newest users appearing first.

        Parameters
        ----------
        email_address : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified email addresses.
            Accepts up to 100 email addresses.
            Any email addresses not found are ignored.

        phone_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified phone numbers.
            Accepts up to 100 phone numbers.
            Any phone numbers not found are ignored.

        external_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified external ids.
            For each external id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective external id should be included or
            excluded from the result set.
            Accepts up to 100 external ids.
            Any external ids not found are ignored.

        username : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified usernames.
            Accepts up to 100 usernames.
            Any usernames not found are ignored.

        web3wallet : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified web3 wallet addresses.
            Accepts up to 100 web3 wallet addresses.
            Any web3 wallet addressed not found are ignored.

        user_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the user ids specified.
            For each user id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective user id should be included or
            excluded from the result set.
            Accepts up to 100 user ids.
            Any user ids not found are ignored.

        organization_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users that have memberships to the
            given organizations.
            For each organization id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective organization should be included or
            excluded from the result set.
            Accepts up to 100 organization ids.

        query : typing.Optional[str]
            Returns users that match the given query.
            For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
            The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.

        last_active_at_since : typing.Optional[int]
            Returns users that had session activity since the given date, with day precision.
            Providing a value with higher precision than day will result in an error.
            Example: use 1700690400000 to retrieve users that had session activity from 2023-11-23 until the current day.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        order_by : typing.Optional[str]
            Allows to return users in a particular order.
            At the moment, you can order the returned users by their `created_at`,`updated_at`,`email_address`,`web3wallet`,`first_name`,`last_name`,`phone_number`,`username`,`last_active_at`,`last_sign_in_at`.
            In order to specify the direction, you can use the `+/-` symbols prepended in the property to order by.
            For example, if you want users to be returned in descending order according to their `created_at` property, you can use `-created_at`.
            If you don't use `+` or `-`, then `+` is implied. We only support one `order_by` parameter, and if multiple `order_by` parameters are provided, we will only keep the first one. For example,
            if you pass `order_by=username&order_by=created_at`, we will consider only the first `order_by` parameter, which is `username`. The `created_at` parameter will be ignored in this case.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsersListSortedByCreationDateResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            params={
                "email_address": email_address,
                "phone_number": phone_number,
                "external_id": external_id,
                "username": username,
                "web3_wallet": web3wallet,
                "user_id": user_id,
                "organization_id": organization_id,
                "query": query,
                "last_active_at_since": last_active_at_since,
                "limit": limit,
                "offset": offset,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersListSortedByCreationDateResponse,
                    parse_obj_as(
                        type_=UsersListSortedByCreationDateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def createnewuser(
        self,
        *,
        external_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email_address: typing.Optional[typing.Sequence[str]] = OMIT,
        phone_number: typing.Optional[typing.Sequence[str]] = OMIT,
        web3wallet: typing.Optional[typing.Sequence[str]] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        password_digest: typing.Optional[str] = OMIT,
        password_hasher: typing.Optional[UsersCreateNewUserRequestPasswordHasher] = OMIT,
        skip_password_checks: typing.Optional[bool] = OMIT,
        skip_password_requirement: typing.Optional[bool] = OMIT,
        totp_secret: typing.Optional[str] = OMIT,
        backup_codes: typing.Optional[typing.Sequence[str]] = OMIT,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[User]:
        """
        Creates a new user. Your user management settings determine how you should setup your user model.

        Any email address and phone number created using this method will be marked as verified.

        Note: If you are performing a migration, check out our guide on [zero downtime migrations](https://clerk.com/docs/deployments/migrate-overview).

        A rate limit rule of 20 requests per 10 seconds is applied to this endpoint.

        Parameters
        ----------
        external_id : typing.Optional[str]
            The ID of the user as used in your external systems or your previous authentication solution.
            Must be unique across your instance.

        first_name : typing.Optional[str]
            The first name to assign to the user

        last_name : typing.Optional[str]
            The last name to assign to the user

        email_address : typing.Optional[typing.Sequence[str]]
            Email addresses to add to the user.
            Must be unique across your instance.
            The first email address will be set as the user's primary email address.

        phone_number : typing.Optional[typing.Sequence[str]]
            Phone numbers to add to the user.
            Must be unique across your instance.
            The first phone number will be set as the user's primary phone number.

        web3wallet : typing.Optional[typing.Sequence[str]]
            Web3 wallets to add to the user.
            Must be unique across your instance.
            The first wallet will be set as the user's primary wallet.

        username : typing.Optional[str]
            The username to give to the user.
            It must be unique across your instance.

        password : typing.Optional[str]
            The plaintext password to give the user.
            Must be at least 8 characters long, and can not be in any list of hacked passwords.

        password_digest : typing.Optional[str]
            In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
            The digests should be generated with one of the supported algorithms.
            The hashing algorithm can be specified using the `password_hasher` property.

        password_hasher : typing.Optional[UsersCreateNewUserRequestPasswordHasher]
            The hashing algorithm that was used to generate the password digest.
            The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
            [scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash), [sha256](https://en.wikipedia.org/wiki/SHA-2)
            and the [argon2](https://argon2.online/) variants argon2i and argon2id.

            If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

            Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
            Insecure schemes are marked with `(insecure)` in the list below.

            Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

            **bcrypt:** The digest should be of the following form:

            `$<algorithm version>$<cost>$<salt & hash>`

            **bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

            `bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

            **md5** (insecure): The digest should follow the regular form e.g.:

            `5f4dcc3b5aa765d61d8327deb882cf99`

            **pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: Both the salt and the hash are expected to be base64-encoded.

            **pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

            **pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
            1. uses sha1 instead of sha256
            2. accepts the hash as a hex-encoded string

            The format is the following:

            `pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

            **phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

            The format is the following:

            `$P$<rounds><salt><encoded-checksum>`

            - $P$ is the prefix used to identify phpass hashes.
            - rounds is a single character encoding a 6-bit integer representing the number of rounds used.
            - salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
            - checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

            **scrypt_firebase:** The Firebase-specific variant of scrypt.
            The value is expected to have 6 segments separated by the $ character and include the following information:

            _hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
            _salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
            _signer key:_ The base64 encoded signer key.
            _salt separator:_ The base64 encoded salt separator.
            _rounds:_ The number of rounds the algorithm needs to run.
            _memory cost:_ The cost of the algorithm run

            The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
            The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

            Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

            `<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

            **scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

              The value is expected to have 3 segments separated by the $ character and include the following information:

              _algorithm args:_ The algorithm used to generate the hash.
              _salt:_ The salt used to generate the above hash.
              _hash:_ The actual Base64 hash.

              The algorithm args are the parameters used to generate the hash and are included in the digest.

            **argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

            _version (v):_ The argon version, version 19 is assumed
            _memory (m):_ The memory used by the algorithm (in kibibytes)
            _iterations (t):_ The number of iterations to perform
            _parallelism (p):_ The number of threads to use

            Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
            The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
            The final part is the actual digest.

            `$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

            **argon2id:** See the previous algorithm for an explanation of the formatting.

            For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

            `$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

            **sha256** (insecure): The digest should be a 64-length hex string, e.g.:

            `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`

        skip_password_checks : typing.Optional[bool]
            When set to `true` all password checks are skipped.
            It is recommended to use this method only when migrating plaintext passwords to Clerk.
            Upon migration the user base should be prompted to pick stronger password.

        skip_password_requirement : typing.Optional[bool]
            When set to `true`, `password` is not required anymore when creating the user and can be omitted.
            This is useful when you are trying to create a user that doesn't have a password, in an instance that is using passwords.
            Please note that you cannot use this flag if password is the only way for a user to sign into your instance.

        totp_secret : typing.Optional[str]
            In case TOTP is configured on the instance, you can provide the secret to enable it on the newly created user without the need to reset it.
            Please note that currently the supported options are:
            * Period: 30 seconds
            * Code length: 6 digits
            * Algorithm: SHA1

        backup_codes : typing.Optional[typing.Sequence[str]]
            If Backup Codes are configured on the instance, you can provide them to enable it on the newly created user without the need to reset them.
            You must provide the backup codes in plain format or the corresponding bcrypt digest.

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your Frontend and Backend APIs

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is only visible to your Backend API

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        created_at : typing.Optional[str]
            A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "users",
            method="POST",
            json={
                "external_id": external_id,
                "first_name": first_name,
                "last_name": last_name,
                "email_address": email_address,
                "phone_number": phone_number,
                "web3_wallet": web3wallet,
                "username": username,
                "password": password,
                "password_digest": password_digest,
                "password_hasher": password_hasher,
                "skip_password_checks": skip_password_checks,
                "skip_password_requirement": skip_password_requirement,
                "totp_secret": totp_secret,
                "backup_codes": backup_codes,
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
                "created_at": created_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def gettotalcount(
        self,
        *,
        email_address: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        phone_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        external_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        username: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        web3wallet: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TotalCount]:
        """
        Returns a total count of all users that match the given filtering criteria.

        Parameters
        ----------
        email_address : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified email addresses.
            Accepts up to 100 email addresses.
            Any email addresses not found are ignored.

        phone_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified phone numbers.
            Accepts up to 100 phone numbers.
            Any phone numbers not found are ignored.

        external_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified external ids.
            Accepts up to 100 external ids.
            Any external ids not found are ignored.

        username : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified usernames.
            Accepts up to 100 usernames.
            Any usernames not found are ignored.

        web3wallet : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified web3 wallet addresses.
            Accepts up to 100 web3 wallet addresses.
            Any web3 wallet addressed not found are ignored.

        user_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the user ids specified.
            Accepts up to 100 user ids.
            Any user ids not found are ignored.

        query : typing.Optional[str]
            Counts users that match the given query.
            For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
            The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TotalCount]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "users/count",
            method="GET",
            params={
                "email_address": email_address,
                "phone_number": phone_number,
                "external_id": external_id,
                "username": username,
                "web3_wallet": web3wallet,
                "user_id": user_id,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TotalCount,
                    parse_obj_as(
                        type_=TotalCount,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getuserdetails(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[User]:
        """
        Retrieve the details of a user

        Parameters
        ----------
        user_id : str
            The ID of the user to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deleteuserbyid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeletedObject]:
        """
        Delete the specified user

        Parameters
        ----------
        user_id : str
            The ID of the user to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeletedObject]
            Deleted Object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeletedObject,
                    parse_obj_as(
                        type_=DeletedObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def updateuserattributes(
        self,
        user_id: str,
        *,
        external_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        primary_email_address_id: typing.Optional[str] = OMIT,
        notify_primary_email_address_changed: typing.Optional[bool] = OMIT,
        primary_phone_number_id: typing.Optional[str] = OMIT,
        primary_web3wallet_id: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        profile_image_id: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        password_digest: typing.Optional[str] = OMIT,
        password_hasher: typing.Optional[UsersUpdateUserAttributesRequestPasswordHasher] = OMIT,
        skip_password_checks: typing.Optional[bool] = OMIT,
        sign_out_of_other_sessions: typing.Optional[bool] = OMIT,
        totp_secret: typing.Optional[str] = OMIT,
        backup_codes: typing.Optional[typing.Sequence[str]] = OMIT,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        delete_self_enabled: typing.Optional[bool] = OMIT,
        create_organization_enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[User]:
        """
        Update a user's attributes.

        You can set the user's primary contact identifiers (email address and phone numbers) by updating the `primary_email_address_id` and `primary_phone_number_id` attributes respectively.
        Both IDs should correspond to verified identifications that belong to the user.

        You can remove a user's username by setting the username attribute to null or the blank string "".
        This is a destructive action; the identification will be deleted forever.
        Usernames can be removed only if they are optional in your instance settings and there's at least one other identifier which can be used for authentication.

        This endpoint allows changing a user's password. When passing the `password` parameter directly you have two further options.
        You can ignore the password policy checks for your instance by setting the `skip_password_checks` parameter to `true`.
        You can also choose to sign the user out of all their active sessions on any device once the password is updated. Just set `sign_out_of_other_sessions` to `true`.

        Parameters
        ----------
        user_id : str
            The ID of the user to update

        external_id : typing.Optional[str]
            The ID of the user as used in your external systems or your previous authentication solution.
            Must be unique across your instance.

        first_name : typing.Optional[str]
            The first name to assign to the user

        last_name : typing.Optional[str]
            The last name to assign to the user

        primary_email_address_id : typing.Optional[str]
            The ID of the email address to set as primary.
            It must be verified, and present on the current user.

        notify_primary_email_address_changed : typing.Optional[bool]
            If set to `true`, the user will be notified that their primary email address has changed.
            By default, no notification is sent.

        primary_phone_number_id : typing.Optional[str]
            The ID of the phone number to set as primary.
            It must be verified, and present on the current user.

        primary_web3wallet_id : typing.Optional[str]
            The ID of the web3 wallets to set as primary.
            It must be verified, and present on the current user.

        username : typing.Optional[str]
            The username to give to the user.
            It must be unique across your instance.

        profile_image_id : typing.Optional[str]
            The ID of the image to set as the user's profile image

        password : typing.Optional[str]
            The plaintext password to give the user.
            Must be at least 8 characters long, and can not be in any list of hacked passwords.

        password_digest : typing.Optional[str]
            In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
            The digests should be generated with one of the supported algorithms.
            The hashing algorithm can be specified using the `password_hasher` property.

        password_hasher : typing.Optional[UsersUpdateUserAttributesRequestPasswordHasher]
            The hashing algorithm that was used to generate the password digest.
            The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
            [sha256](https://en.wikipedia.org/wiki/SHA-2), [scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash)
            and the [argon2](https://argon2.online/) variants argon2i and argon2id.

            If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

            Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
            Insecure schemes are marked with `(insecure)` in the list below.

            Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

            **bcrypt:** The digest should be of the following form:

            `$<algorithm version>$<cost>$<salt & hash>`

            **bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

            `bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

            **md5** (insecure): The digest should follow the regular form e.g.:

            `5f4dcc3b5aa765d61d8327deb882cf99`

            **pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: Both the salt and the hash are expected to be base64-encoded.

            **pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

            **pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
            1. uses sha1 instead of sha256
            2. accepts the hash as a hex-encoded string

            The format is the following:

            `pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

            **phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

            The format is the following:

            `$P$<rounds><salt><encoded-checksum>`

            - $P$ is the prefix used to identify phpass hashes.
            - rounds is a single character encoding a 6-bit integer representing the number of rounds used.
            - salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
            - checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

            **scrypt_firebase:** The Firebase-specific variant of scrypt.
            The value is expected to have 6 segments separated by the $ character and include the following information:

            _hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
            _salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
            _signer key:_ The base64 encoded signer key.
            _salt separator:_ The base64 encoded salt separator.
            _rounds:_ The number of rounds the algorithm needs to run.
            _memory cost:_ The cost of the algorithm run

            The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
            The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

            Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

            `<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

            **scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

            The value is expected to have 3 segments separated by the $ character and include the following information:

            _algorithm args:_ The algorithm used to generate the hash.
            _salt:_ The salt used to generate the above hash.
            _hash:_ The actual Base64 hash.

            The algorithm args are the parameters used to generate the hash and are included in the digest.

            **argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

            _version (v):_ The argon version, version 19 is assumed
            _memory (m):_ The memory used by the algorithm (in kibibytes)
            _iterations (t):_ The number of iterations to perform
            _parallelism (p):_ The number of threads to use

            Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
            The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
            The final part is the actual digest.

            `$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

            **argon2id:** See the previous algorithm for an explanation of the formatting.

            For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

            `$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

            **sha256** (insecure): The digest should be a 64-length hex string, e.g.:

            `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`

        skip_password_checks : typing.Optional[bool]
            Set it to `true` if you're updating the user's password and want to skip any password policy settings check. This parameter can only be used when providing a `password`.

        sign_out_of_other_sessions : typing.Optional[bool]
            Set to `true` to sign out the user from all their active sessions once their password is updated. This parameter can only be used when providing a `password`.

        totp_secret : typing.Optional[str]
            In case TOTP is configured on the instance, you can provide the secret to enable it on the specific user without the need to reset it.
            Please note that currently the supported options are:
            * Period: 30 seconds
            * Code length: 6 digits
            * Algorithm: SHA1

        backup_codes : typing.Optional[typing.Sequence[str]]
            If Backup Codes are configured on the instance, you can provide them to enable it on the specific user without the need to reset them.
            You must provide the backup codes in plain format or the corresponding bcrypt digest.

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your Frontend and Backend APIs

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is only visible to your Backend API

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        delete_self_enabled : typing.Optional[bool]
            If true, the user can delete themselves with the Frontend API.

        create_organization_enabled : typing.Optional[bool]
            If true, the user can create organizations with the Frontend API.

        created_at : typing.Optional[str]
            A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="PATCH",
            json={
                "external_id": external_id,
                "first_name": first_name,
                "last_name": last_name,
                "primary_email_address_id": primary_email_address_id,
                "notify_primary_email_address_changed": notify_primary_email_address_changed,
                "primary_phone_number_id": primary_phone_number_id,
                "primary_web3_wallet_id": primary_web3wallet_id,
                "username": username,
                "profile_image_id": profile_image_id,
                "password": password,
                "password_digest": password_digest,
                "password_hasher": password_hasher,
                "skip_password_checks": skip_password_checks,
                "sign_out_of_other_sessions": sign_out_of_other_sessions,
                "totp_secret": totp_secret,
                "backup_codes": backup_codes,
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
                "delete_self_enabled": delete_self_enabled,
                "create_organization_enabled": create_organization_enabled,
                "created_at": created_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def markbanned(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[User]:
        """
        Marks the given user as banned, which means that all their sessions are revoked and they are not allowed to sign in again.

        Parameters
        ----------
        user_id : str
            The ID of the user to ban

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/ban",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def removebanfromuser(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[User]:
        """
        Removes the ban mark from the given user.

        Parameters
        ----------
        user_id : str
            The ID of the user to unban

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/unban",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def lockuser(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[User]:
        """
        Marks the given user as locked, which means they are not allowed to sign in again until the lock expires.
        Lock duration can be configured in the instance's restrictions settings.

        Parameters
        ----------
        user_id : str
            The ID of the user to lock

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/lock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def removelock(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[User]:
        """
        Removes the lock from the given user.

        Parameters
        ----------
        user_id : str
            The ID of the user to unlock

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/unlock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def setprofileimage(
        self,
        user_id: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[User]:
        """
        Update a user's profile image

        Parameters
        ----------
        user_id : str
            The ID of the user to update the profile image for

        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/profile_image",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deleteprofileimage(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[User]:
        """
        Delete a user's profile image

        Parameters
        ----------
        user_id : str
            The ID of the user to delete the profile image for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/profile_image",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def mergeusermetadataattributes(
        self,
        user_id: str,
        *,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[User]:
        """
        Update a user's metadata attributes by merging existing values with the provided parameters.

        This endpoint behaves differently than the *Update a user* endpoint.
        Metadata values will not be replaced entirely.
        Instead, a deep merge will be performed.
        Deep means that any nested JSON objects will be merged as well.

        You can remove metadata keys at any level by setting their value to `null`.

        Parameters
        ----------
        user_id : str
            The ID of the user whose metadata will be updated and merged

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your frontend and backend.
            The new object will be merged with the existing value.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user that is only visible to your backend.
            The new object will be merged with the existing value.

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            The new object will be merged with the existing value.

            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/metadata",
            method="PATCH",
            json={
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getoauthaccesstoken(
        self, user_id: str, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UsersGetOAuthAccessTokenResponse]:
        """
        Fetch the corresponding OAuth access token for a user that has previously authenticated with a particular OAuth provider.
        For OAuth 2.0, if the access token has expired and we have a corresponding refresh token, the access token will be refreshed transparently the new one will be returned.

        Parameters
        ----------
        user_id : str
            The ID of the user for which to retrieve the OAuth access token

        provider : str
            The ID of the OAuth provider (e.g. `oauth_google`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsersGetOAuthAccessTokenResponse]
            The OAuth access token of the user, if any.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/oauth_access_tokens/{encode_path_param(provider)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersGetOAuthAccessTokenResponse,
                    parse_obj_as(
                        type_=UsersGetOAuthAccessTokenResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getorganizationmemberships(
        self,
        user_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationMemberships]:
        """
        Retrieve a paginated list of the user's organization memberships

        Parameters
        ----------
        user_id : str
            The ID of the user whose organization memberships we want to retrieve

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationMemberships]
            A list of organization memberships
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/organization_memberships",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationMemberships,
                    parse_obj_as(
                        type_=OrganizationMemberships,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verifypassword(
        self, user_id: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UsersVerifyPasswordResponse]:
        """
        Check that the user's password matches the supplied input.
        Useful for custom auth flows and re-verification.

        Parameters
        ----------
        user_id : str
            The ID of the user for whom to verify the password

        password : str
            The user password to verify

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsersVerifyPasswordResponse]
            The provided password was correct.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/verify_password",
            method="POST",
            json={
                "password": password,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersVerifyPasswordResponse,
                    parse_obj_as(
                        type_=UsersVerifyPasswordResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verifytotp(
        self, user_id: str, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UsersVerifyTotpResponse]:
        """
        Verify that the provided TOTP or backup code is valid for the user.
        Verifying a backup code will result it in being consumed (i.e. it will
        become invalid).
        Useful for custom auth flows and re-verification.

        Parameters
        ----------
        user_id : str
            The ID of the user for whom to verify the TOTP

        code : str
            The TOTP or backup code to verify

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsersVerifyTotpResponse]
            The provided TOTP or backup code was correct.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/verify_totp",
            method="POST",
            json={
                "code": code,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersVerifyTotpResponse,
                    parse_obj_as(
                        type_=UsersVerifyTotpResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def disablemfa(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UsersDisableMfaResponse]:
        """
        Disable all of a user's MFA methods (e.g. OTP sent via SMS, TOTP on their authenticator app) at once.

        Parameters
        ----------
        user_id : str
            The ID of the user whose MFA methods are to be disabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsersDisableMfaResponse]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/mfa",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersDisableMfaResponse,
                    parse_obj_as(
                        type_=UsersDisableMfaResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listsortedbycreationdate(
        self,
        *,
        email_address: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        phone_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        external_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        username: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        web3wallet: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        organization_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        query: typing.Optional[str] = None,
        last_active_at_since: typing.Optional[int] = None,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsersListSortedByCreationDateResponse]:
        """
        Returns a list of all users.
        The users are returned sorted by creation date, with the newest users appearing first.

        Parameters
        ----------
        email_address : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified email addresses.
            Accepts up to 100 email addresses.
            Any email addresses not found are ignored.

        phone_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified phone numbers.
            Accepts up to 100 phone numbers.
            Any phone numbers not found are ignored.

        external_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified external ids.
            For each external id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective external id should be included or
            excluded from the result set.
            Accepts up to 100 external ids.
            Any external ids not found are ignored.

        username : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified usernames.
            Accepts up to 100 usernames.
            Any usernames not found are ignored.

        web3wallet : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the specified web3 wallet addresses.
            Accepts up to 100 web3 wallet addresses.
            Any web3 wallet addressed not found are ignored.

        user_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users with the user ids specified.
            For each user id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective user id should be included or
            excluded from the result set.
            Accepts up to 100 user ids.
            Any user ids not found are ignored.

        organization_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Returns users that have memberships to the
            given organizations.
            For each organization id, the `+` and `-` can be
            prepended to the id, which denote whether the
            respective organization should be included or
            excluded from the result set.
            Accepts up to 100 organization ids.

        query : typing.Optional[str]
            Returns users that match the given query.
            For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
            The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.

        last_active_at_since : typing.Optional[int]
            Returns users that had session activity since the given date, with day precision.
            Providing a value with higher precision than day will result in an error.
            Example: use 1700690400000 to retrieve users that had session activity from 2023-11-23 until the current day.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        order_by : typing.Optional[str]
            Allows to return users in a particular order.
            At the moment, you can order the returned users by their `created_at`,`updated_at`,`email_address`,`web3wallet`,`first_name`,`last_name`,`phone_number`,`username`,`last_active_at`,`last_sign_in_at`.
            In order to specify the direction, you can use the `+/-` symbols prepended in the property to order by.
            For example, if you want users to be returned in descending order according to their `created_at` property, you can use `-created_at`.
            If you don't use `+` or `-`, then `+` is implied. We only support one `order_by` parameter, and if multiple `order_by` parameters are provided, we will only keep the first one. For example,
            if you pass `order_by=username&order_by=created_at`, we will consider only the first `order_by` parameter, which is `username`. The `created_at` parameter will be ignored in this case.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsersListSortedByCreationDateResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            params={
                "email_address": email_address,
                "phone_number": phone_number,
                "external_id": external_id,
                "username": username,
                "web3_wallet": web3wallet,
                "user_id": user_id,
                "organization_id": organization_id,
                "query": query,
                "last_active_at_since": last_active_at_since,
                "limit": limit,
                "offset": offset,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersListSortedByCreationDateResponse,
                    parse_obj_as(
                        type_=UsersListSortedByCreationDateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def createnewuser(
        self,
        *,
        external_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email_address: typing.Optional[typing.Sequence[str]] = OMIT,
        phone_number: typing.Optional[typing.Sequence[str]] = OMIT,
        web3wallet: typing.Optional[typing.Sequence[str]] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        password_digest: typing.Optional[str] = OMIT,
        password_hasher: typing.Optional[UsersCreateNewUserRequestPasswordHasher] = OMIT,
        skip_password_checks: typing.Optional[bool] = OMIT,
        skip_password_requirement: typing.Optional[bool] = OMIT,
        totp_secret: typing.Optional[str] = OMIT,
        backup_codes: typing.Optional[typing.Sequence[str]] = OMIT,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[User]:
        """
        Creates a new user. Your user management settings determine how you should setup your user model.

        Any email address and phone number created using this method will be marked as verified.

        Note: If you are performing a migration, check out our guide on [zero downtime migrations](https://clerk.com/docs/deployments/migrate-overview).

        A rate limit rule of 20 requests per 10 seconds is applied to this endpoint.

        Parameters
        ----------
        external_id : typing.Optional[str]
            The ID of the user as used in your external systems or your previous authentication solution.
            Must be unique across your instance.

        first_name : typing.Optional[str]
            The first name to assign to the user

        last_name : typing.Optional[str]
            The last name to assign to the user

        email_address : typing.Optional[typing.Sequence[str]]
            Email addresses to add to the user.
            Must be unique across your instance.
            The first email address will be set as the user's primary email address.

        phone_number : typing.Optional[typing.Sequence[str]]
            Phone numbers to add to the user.
            Must be unique across your instance.
            The first phone number will be set as the user's primary phone number.

        web3wallet : typing.Optional[typing.Sequence[str]]
            Web3 wallets to add to the user.
            Must be unique across your instance.
            The first wallet will be set as the user's primary wallet.

        username : typing.Optional[str]
            The username to give to the user.
            It must be unique across your instance.

        password : typing.Optional[str]
            The plaintext password to give the user.
            Must be at least 8 characters long, and can not be in any list of hacked passwords.

        password_digest : typing.Optional[str]
            In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
            The digests should be generated with one of the supported algorithms.
            The hashing algorithm can be specified using the `password_hasher` property.

        password_hasher : typing.Optional[UsersCreateNewUserRequestPasswordHasher]
            The hashing algorithm that was used to generate the password digest.
            The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
            [scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash), [sha256](https://en.wikipedia.org/wiki/SHA-2)
            and the [argon2](https://argon2.online/) variants argon2i and argon2id.

            If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

            Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
            Insecure schemes are marked with `(insecure)` in the list below.

            Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

            **bcrypt:** The digest should be of the following form:

            `$<algorithm version>$<cost>$<salt & hash>`

            **bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

            `bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

            **md5** (insecure): The digest should follow the regular form e.g.:

            `5f4dcc3b5aa765d61d8327deb882cf99`

            **pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: Both the salt and the hash are expected to be base64-encoded.

            **pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

            **pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
            1. uses sha1 instead of sha256
            2. accepts the hash as a hex-encoded string

            The format is the following:

            `pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

            **phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

            The format is the following:

            `$P$<rounds><salt><encoded-checksum>`

            - $P$ is the prefix used to identify phpass hashes.
            - rounds is a single character encoding a 6-bit integer representing the number of rounds used.
            - salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
            - checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

            **scrypt_firebase:** The Firebase-specific variant of scrypt.
            The value is expected to have 6 segments separated by the $ character and include the following information:

            _hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
            _salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
            _signer key:_ The base64 encoded signer key.
            _salt separator:_ The base64 encoded salt separator.
            _rounds:_ The number of rounds the algorithm needs to run.
            _memory cost:_ The cost of the algorithm run

            The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
            The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

            Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

            `<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

            **scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

              The value is expected to have 3 segments separated by the $ character and include the following information:

              _algorithm args:_ The algorithm used to generate the hash.
              _salt:_ The salt used to generate the above hash.
              _hash:_ The actual Base64 hash.

              The algorithm args are the parameters used to generate the hash and are included in the digest.

            **argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

            _version (v):_ The argon version, version 19 is assumed
            _memory (m):_ The memory used by the algorithm (in kibibytes)
            _iterations (t):_ The number of iterations to perform
            _parallelism (p):_ The number of threads to use

            Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
            The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
            The final part is the actual digest.

            `$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

            **argon2id:** See the previous algorithm for an explanation of the formatting.

            For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

            `$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

            **sha256** (insecure): The digest should be a 64-length hex string, e.g.:

            `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`

        skip_password_checks : typing.Optional[bool]
            When set to `true` all password checks are skipped.
            It is recommended to use this method only when migrating plaintext passwords to Clerk.
            Upon migration the user base should be prompted to pick stronger password.

        skip_password_requirement : typing.Optional[bool]
            When set to `true`, `password` is not required anymore when creating the user and can be omitted.
            This is useful when you are trying to create a user that doesn't have a password, in an instance that is using passwords.
            Please note that you cannot use this flag if password is the only way for a user to sign into your instance.

        totp_secret : typing.Optional[str]
            In case TOTP is configured on the instance, you can provide the secret to enable it on the newly created user without the need to reset it.
            Please note that currently the supported options are:
            * Period: 30 seconds
            * Code length: 6 digits
            * Algorithm: SHA1

        backup_codes : typing.Optional[typing.Sequence[str]]
            If Backup Codes are configured on the instance, you can provide them to enable it on the newly created user without the need to reset them.
            You must provide the backup codes in plain format or the corresponding bcrypt digest.

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your Frontend and Backend APIs

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is only visible to your Backend API

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        created_at : typing.Optional[str]
            A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users",
            method="POST",
            json={
                "external_id": external_id,
                "first_name": first_name,
                "last_name": last_name,
                "email_address": email_address,
                "phone_number": phone_number,
                "web3_wallet": web3wallet,
                "username": username,
                "password": password,
                "password_digest": password_digest,
                "password_hasher": password_hasher,
                "skip_password_checks": skip_password_checks,
                "skip_password_requirement": skip_password_requirement,
                "totp_secret": totp_secret,
                "backup_codes": backup_codes,
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
                "created_at": created_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def gettotalcount(
        self,
        *,
        email_address: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        phone_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        external_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        username: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        web3wallet: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TotalCount]:
        """
        Returns a total count of all users that match the given filtering criteria.

        Parameters
        ----------
        email_address : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified email addresses.
            Accepts up to 100 email addresses.
            Any email addresses not found are ignored.

        phone_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified phone numbers.
            Accepts up to 100 phone numbers.
            Any phone numbers not found are ignored.

        external_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified external ids.
            Accepts up to 100 external ids.
            Any external ids not found are ignored.

        username : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified usernames.
            Accepts up to 100 usernames.
            Any usernames not found are ignored.

        web3wallet : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the specified web3 wallet addresses.
            Accepts up to 100 web3 wallet addresses.
            Any web3 wallet addressed not found are ignored.

        user_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Counts users with the user ids specified.
            Accepts up to 100 user ids.
            Any user ids not found are ignored.

        query : typing.Optional[str]
            Counts users that match the given query.
            For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
            The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TotalCount]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/count",
            method="GET",
            params={
                "email_address": email_address,
                "phone_number": phone_number,
                "external_id": external_id,
                "username": username,
                "web3_wallet": web3wallet,
                "user_id": user_id,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TotalCount,
                    parse_obj_as(
                        type_=TotalCount,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getuserdetails(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Retrieve the details of a user

        Parameters
        ----------
        user_id : str
            The ID of the user to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deleteuserbyid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeletedObject]:
        """
        Delete the specified user

        Parameters
        ----------
        user_id : str
            The ID of the user to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeletedObject]
            Deleted Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeletedObject,
                    parse_obj_as(
                        type_=DeletedObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def updateuserattributes(
        self,
        user_id: str,
        *,
        external_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        primary_email_address_id: typing.Optional[str] = OMIT,
        notify_primary_email_address_changed: typing.Optional[bool] = OMIT,
        primary_phone_number_id: typing.Optional[str] = OMIT,
        primary_web3wallet_id: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        profile_image_id: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        password_digest: typing.Optional[str] = OMIT,
        password_hasher: typing.Optional[UsersUpdateUserAttributesRequestPasswordHasher] = OMIT,
        skip_password_checks: typing.Optional[bool] = OMIT,
        sign_out_of_other_sessions: typing.Optional[bool] = OMIT,
        totp_secret: typing.Optional[str] = OMIT,
        backup_codes: typing.Optional[typing.Sequence[str]] = OMIT,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        delete_self_enabled: typing.Optional[bool] = OMIT,
        create_organization_enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[User]:
        """
        Update a user's attributes.

        You can set the user's primary contact identifiers (email address and phone numbers) by updating the `primary_email_address_id` and `primary_phone_number_id` attributes respectively.
        Both IDs should correspond to verified identifications that belong to the user.

        You can remove a user's username by setting the username attribute to null or the blank string "".
        This is a destructive action; the identification will be deleted forever.
        Usernames can be removed only if they are optional in your instance settings and there's at least one other identifier which can be used for authentication.

        This endpoint allows changing a user's password. When passing the `password` parameter directly you have two further options.
        You can ignore the password policy checks for your instance by setting the `skip_password_checks` parameter to `true`.
        You can also choose to sign the user out of all their active sessions on any device once the password is updated. Just set `sign_out_of_other_sessions` to `true`.

        Parameters
        ----------
        user_id : str
            The ID of the user to update

        external_id : typing.Optional[str]
            The ID of the user as used in your external systems or your previous authentication solution.
            Must be unique across your instance.

        first_name : typing.Optional[str]
            The first name to assign to the user

        last_name : typing.Optional[str]
            The last name to assign to the user

        primary_email_address_id : typing.Optional[str]
            The ID of the email address to set as primary.
            It must be verified, and present on the current user.

        notify_primary_email_address_changed : typing.Optional[bool]
            If set to `true`, the user will be notified that their primary email address has changed.
            By default, no notification is sent.

        primary_phone_number_id : typing.Optional[str]
            The ID of the phone number to set as primary.
            It must be verified, and present on the current user.

        primary_web3wallet_id : typing.Optional[str]
            The ID of the web3 wallets to set as primary.
            It must be verified, and present on the current user.

        username : typing.Optional[str]
            The username to give to the user.
            It must be unique across your instance.

        profile_image_id : typing.Optional[str]
            The ID of the image to set as the user's profile image

        password : typing.Optional[str]
            The plaintext password to give the user.
            Must be at least 8 characters long, and can not be in any list of hacked passwords.

        password_digest : typing.Optional[str]
            In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
            The digests should be generated with one of the supported algorithms.
            The hashing algorithm can be specified using the `password_hasher` property.

        password_hasher : typing.Optional[UsersUpdateUserAttributesRequestPasswordHasher]
            The hashing algorithm that was used to generate the password digest.
            The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
            [phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
            [sha256](https://en.wikipedia.org/wiki/SHA-2), [scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash)
            and the [argon2](https://argon2.online/) variants argon2i and argon2id.

            If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

            Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
            Insecure schemes are marked with `(insecure)` in the list below.

            Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

            **bcrypt:** The digest should be of the following form:

            `$<algorithm version>$<cost>$<salt & hash>`

            **bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

            `bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

            **md5** (insecure): The digest should follow the regular form e.g.:

            `5f4dcc3b5aa765d61d8327deb882cf99`

            **pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: Both the salt and the hash are expected to be base64-encoded.

            **pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

            `pbkdf2_sha256$<iterations>$<salt>$<hash>`

            Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

            **pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
            1. uses sha1 instead of sha256
            2. accepts the hash as a hex-encoded string

            The format is the following:

            `pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

            **phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

            The format is the following:

            `$P$<rounds><salt><encoded-checksum>`

            - $P$ is the prefix used to identify phpass hashes.
            - rounds is a single character encoding a 6-bit integer representing the number of rounds used.
            - salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
            - checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

            **scrypt_firebase:** The Firebase-specific variant of scrypt.
            The value is expected to have 6 segments separated by the $ character and include the following information:

            _hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
            _salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
            _signer key:_ The base64 encoded signer key.
            _salt separator:_ The base64 encoded salt separator.
            _rounds:_ The number of rounds the algorithm needs to run.
            _memory cost:_ The cost of the algorithm run

            The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
            The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

            Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

            `<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

            **scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

            The value is expected to have 3 segments separated by the $ character and include the following information:

            _algorithm args:_ The algorithm used to generate the hash.
            _salt:_ The salt used to generate the above hash.
            _hash:_ The actual Base64 hash.

            The algorithm args are the parameters used to generate the hash and are included in the digest.

            **argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

            _version (v):_ The argon version, version 19 is assumed
            _memory (m):_ The memory used by the algorithm (in kibibytes)
            _iterations (t):_ The number of iterations to perform
            _parallelism (p):_ The number of threads to use

            Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
            The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
            The final part is the actual digest.

            `$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

            **argon2id:** See the previous algorithm for an explanation of the formatting.

            For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

            `$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

            **sha256** (insecure): The digest should be a 64-length hex string, e.g.:

            `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`

        skip_password_checks : typing.Optional[bool]
            Set it to `true` if you're updating the user's password and want to skip any password policy settings check. This parameter can only be used when providing a `password`.

        sign_out_of_other_sessions : typing.Optional[bool]
            Set to `true` to sign out the user from all their active sessions once their password is updated. This parameter can only be used when providing a `password`.

        totp_secret : typing.Optional[str]
            In case TOTP is configured on the instance, you can provide the secret to enable it on the specific user without the need to reset it.
            Please note that currently the supported options are:
            * Period: 30 seconds
            * Code length: 6 digits
            * Algorithm: SHA1

        backup_codes : typing.Optional[typing.Sequence[str]]
            If Backup Codes are configured on the instance, you can provide them to enable it on the specific user without the need to reset them.
            You must provide the backup codes in plain format or the corresponding bcrypt digest.

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your Frontend and Backend APIs

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is only visible to your Backend API

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        delete_self_enabled : typing.Optional[bool]
            If true, the user can delete themselves with the Frontend API.

        create_organization_enabled : typing.Optional[bool]
            If true, the user can create organizations with the Frontend API.

        created_at : typing.Optional[str]
            A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}",
            method="PATCH",
            json={
                "external_id": external_id,
                "first_name": first_name,
                "last_name": last_name,
                "primary_email_address_id": primary_email_address_id,
                "notify_primary_email_address_changed": notify_primary_email_address_changed,
                "primary_phone_number_id": primary_phone_number_id,
                "primary_web3_wallet_id": primary_web3wallet_id,
                "username": username,
                "profile_image_id": profile_image_id,
                "password": password,
                "password_digest": password_digest,
                "password_hasher": password_hasher,
                "skip_password_checks": skip_password_checks,
                "sign_out_of_other_sessions": sign_out_of_other_sessions,
                "totp_secret": totp_secret,
                "backup_codes": backup_codes,
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
                "delete_self_enabled": delete_self_enabled,
                "create_organization_enabled": create_organization_enabled,
                "created_at": created_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def markbanned(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Marks the given user as banned, which means that all their sessions are revoked and they are not allowed to sign in again.

        Parameters
        ----------
        user_id : str
            The ID of the user to ban

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/ban",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def removebanfromuser(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Removes the ban mark from the given user.

        Parameters
        ----------
        user_id : str
            The ID of the user to unban

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/unban",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def lockuser(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Marks the given user as locked, which means they are not allowed to sign in again until the lock expires.
        Lock duration can be configured in the instance's restrictions settings.

        Parameters
        ----------
        user_id : str
            The ID of the user to lock

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/lock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def removelock(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Removes the lock from the given user.

        Parameters
        ----------
        user_id : str
            The ID of the user to unlock

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/unlock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def setprofileimage(
        self,
        user_id: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[User]:
        """
        Update a user's profile image

        Parameters
        ----------
        user_id : str
            The ID of the user to update the profile image for

        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/profile_image",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deleteprofileimage(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[User]:
        """
        Delete a user's profile image

        Parameters
        ----------
        user_id : str
            The ID of the user to delete the profile image for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/profile_image",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def mergeusermetadataattributes(
        self,
        user_id: str,
        *,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[User]:
        """
        Update a user's metadata attributes by merging existing values with the provided parameters.

        This endpoint behaves differently than the *Update a user* endpoint.
        Metadata values will not be replaced entirely.
        Instead, a deep merge will be performed.
        Deep means that any nested JSON objects will be merged as well.

        You can remove metadata keys at any level by setting their value to `null`.

        Parameters
        ----------
        user_id : str
            The ID of the user whose metadata will be updated and merged

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that is visible to both your frontend and backend.
            The new object will be merged with the existing value.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user that is only visible to your backend.
            The new object will be merged with the existing value.

        unsafe_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
            The new object will be merged with the existing value.

            Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/metadata",
            method="PATCH",
            json={
                "public_metadata": public_metadata,
                "private_metadata": private_metadata,
                "unsafe_metadata": unsafe_metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    User,
                    parse_obj_as(
                        type_=User,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getoauthaccesstoken(
        self, user_id: str, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UsersGetOAuthAccessTokenResponse]:
        """
        Fetch the corresponding OAuth access token for a user that has previously authenticated with a particular OAuth provider.
        For OAuth 2.0, if the access token has expired and we have a corresponding refresh token, the access token will be refreshed transparently the new one will be returned.

        Parameters
        ----------
        user_id : str
            The ID of the user for which to retrieve the OAuth access token

        provider : str
            The ID of the OAuth provider (e.g. `oauth_google`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsersGetOAuthAccessTokenResponse]
            The OAuth access token of the user, if any.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/oauth_access_tokens/{encode_path_param(provider)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersGetOAuthAccessTokenResponse,
                    parse_obj_as(
                        type_=UsersGetOAuthAccessTokenResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getorganizationmemberships(
        self,
        user_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationMemberships]:
        """
        Retrieve a paginated list of the user's organization memberships

        Parameters
        ----------
        user_id : str
            The ID of the user whose organization memberships we want to retrieve

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationMemberships]
            A list of organization memberships
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/organization_memberships",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationMemberships,
                    parse_obj_as(
                        type_=OrganizationMemberships,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verifypassword(
        self, user_id: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UsersVerifyPasswordResponse]:
        """
        Check that the user's password matches the supplied input.
        Useful for custom auth flows and re-verification.

        Parameters
        ----------
        user_id : str
            The ID of the user for whom to verify the password

        password : str
            The user password to verify

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsersVerifyPasswordResponse]
            The provided password was correct.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/verify_password",
            method="POST",
            json={
                "password": password,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersVerifyPasswordResponse,
                    parse_obj_as(
                        type_=UsersVerifyPasswordResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verifytotp(
        self, user_id: str, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UsersVerifyTotpResponse]:
        """
        Verify that the provided TOTP or backup code is valid for the user.
        Verifying a backup code will result it in being consumed (i.e. it will
        become invalid).
        Useful for custom auth flows and re-verification.

        Parameters
        ----------
        user_id : str
            The ID of the user for whom to verify the TOTP

        code : str
            The TOTP or backup code to verify

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsersVerifyTotpResponse]
            The provided TOTP or backup code was correct.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/verify_totp",
            method="POST",
            json={
                "code": code,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersVerifyTotpResponse,
                    parse_obj_as(
                        type_=UsersVerifyTotpResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def disablemfa(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UsersDisableMfaResponse]:
        """
        Disable all of a user's MFA methods (e.g. OTP sent via SMS, TOTP on their authenticator app) at once.

        Parameters
        ----------
        user_id : str
            The ID of the user whose MFA methods are to be disabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsersDisableMfaResponse]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(user_id)}/mfa",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsersDisableMfaResponse,
                    parse_obj_as(
                        type_=UsersDisableMfaResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
