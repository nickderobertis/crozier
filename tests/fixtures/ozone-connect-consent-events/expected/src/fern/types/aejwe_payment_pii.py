

AejwePaymentPii = str
"""
A JSON Web Encryption (JWE) object, which encapsulates a JWS. The value is a
compact serialization of a JWE, which is a string consisting of five
base64url-encoded parts joined by dots. It encapsulates encrypted content
using JSON data structures.

The decrypted JWS content has the structure of the AEPaymentPII schema.
"""
