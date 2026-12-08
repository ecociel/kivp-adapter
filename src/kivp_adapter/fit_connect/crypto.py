"""Pure JOSE encryption, signature verification, and hashing built on jwcrypto."""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import hmac
import json
import re
from typing import Any, Mapping, Sequence

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID
from jwcrypto import jwe, jwk, jws
from jwcrypto.common import base64url_decode

MIN_RSA_KEY_BITS = 4096
FIT_CONNECT_JWE_ALG = "RSA-OAEP-256"
FIT_CONNECT_JWE_ENC = "A256GCM"
FIT_CONNECT_JWS_ALG = "PS512"
ALLOWED_ENCRYPTION_KEY_OPS = frozenset({"wrapKey", "encrypt"})
_BASE64URL_RE = re.compile(r"^[A-Za-z0-9_-]+$")


def sha512_hex(raw: bytes) -> str:
    return hashlib.sha512(raw).hexdigest()


def extract_jwe_auth_tag(compact_jwe: str) -> str:
    if not isinstance(compact_jwe, str):
        raise ValueError("Compact JWE must be a string")
    parts = compact_jwe.strip().split(".")
    if len(parts) != 5 or not parts[0] or not parts[4] or not _BASE64URL_RE.match(parts[4]):
        raise ValueError(
            "Invalid JWE compact serialization: expected 5 dot-separated segments with a non-empty authentication tag"
        )
    return parts[4]


def _rsa_key_bits(key: jwk.JWK) -> int:
    kty = key.get("kty")
    if kty != "RSA":
        raise ValueError(f"Expected RSA JWK, got kty={kty!r}")
    modulus_b64 = key.get("n")
    if not modulus_b64:
        raise ValueError("RSA JWK missing modulus 'n'")
    return int.from_bytes(base64url_decode(modulus_b64), "big").bit_length()


def validate_encryption_jwk(jwk_dict: Mapping[str, Any]) -> jwk.JWK:
    """Validate that a recipient JWK meets FIT-Connect RSA-OAEP-256 >= 4096-bit requirements."""
    key = jwk.JWK.from_json(json.dumps(dict(jwk_dict)))
    bits = _rsa_key_bits(key)
    if bits < MIN_RSA_KEY_BITS:
        raise ValueError(
            f"FIT-Connect requires RSA key length >= {MIN_RSA_KEY_BITS} bits, got {bits}"
        )
    alg = jwk_dict.get("alg")
    if alg is not None and alg != FIT_CONNECT_JWE_ALG:
        raise ValueError(f"Expected JWK alg={FIT_CONNECT_JWE_ALG!r}, got {alg!r}")
    use = jwk_dict.get("use")
    if use is not None and use != "enc":
        raise ValueError(f"Expected JWK use='enc', got {use!r}")
    key_ops = jwk_dict.get("key_ops")
    if key_ops is not None:
        if not isinstance(key_ops, Sequence) or isinstance(key_ops, str):
            raise ValueError(f"Invalid JWK key_ops: {key_ops!r}")
        if not any(op in ALLOWED_ENCRYPTION_KEY_OPS for op in key_ops):
            raise ValueError(
                f"Expected JWK key_ops containing 'wrapKey' or 'encrypt', got {list(key_ops)!r}"
            )
    return key


def encrypt_jwe(
    plaintext: bytes,
    recipient_jwk: Mapping[str, Any],
    *,
    content_type: str | None = None,
) -> str:
    """Encrypt bytes into RFC 7516 JWE Compact Serialization (RSA-OAEP-256 + A256GCM)."""
    key = validate_encryption_jwk(recipient_jwk)
    protected: dict[str, str] = {
        "alg": FIT_CONNECT_JWE_ALG,
        "enc": FIT_CONNECT_JWE_ENC,
    }
    if kid := recipient_jwk.get("kid"):
        protected["kid"] = str(kid)
    if content_type:
        protected["cty"] = content_type

    token = jwe.JWE(plaintext, protected=json.dumps(protected))
    token.add_recipient(key)
    compact = token.serialize(compact=True)
    if len(compact) < 776:
        raise ValueError(f"Encrypted JWE shorter than FIT-Connect minLength 776: {len(compact)}")
    return compact


def decrypt_jwe(compact_jwe: str, private_jwk: Mapping[str, Any]) -> bytes:
    key = jwk.JWK.from_json(json.dumps(dict(private_jwk)))
    bits = _rsa_key_bits(key)
    if bits < MIN_RSA_KEY_BITS:
        raise ValueError(f"Private RSA key must be >= {MIN_RSA_KEY_BITS} bits, got {bits}")
    token = jwe.JWE()
    token.deserialize(compact_jwe, key=key)
    return bytes(token.payload)


def sign_jws_ps512(
    payload: bytes,
    private_jwk: Mapping[str, Any],
    *,
    extra_headers: Mapping[str, Any] | None = None,
) -> str:
    key = jwk.JWK.from_json(json.dumps(dict(private_jwk)))
    header: dict[str, Any] = {"alg": FIT_CONNECT_JWS_ALG}
    if kid := private_jwk.get("kid"):
        header["kid"] = str(kid)
    if extra_headers:
        header.update(extra_headers)
    token = jws.JWS(payload)
    token.add_signature(key, alg=FIT_CONNECT_JWS_ALG, protected=json.dumps(header))
    return token.serialize(compact=True)


def verify_jws_ps512(compact_jws: str, public_jwk: Mapping[str, Any]) -> bytes:
    key = jwk.JWK.from_json(json.dumps(dict(public_jwk)))
    token = jws.JWS()
    token.deserialize(compact_jws)
    header = token.jose_header
    if header.get("alg") != FIT_CONNECT_JWS_ALG:
        raise ValueError(f"Expected JWS alg={FIT_CONNECT_JWS_ALG!r}, got {header.get('alg')!r}")
    token.verify(key)
    return bytes(token.payload)


def verify_callback_hmac(
    raw_body: bytes,
    timestamp: str,
    signature_hex: str,
    secret: str,
) -> bool:
    """Verify FIT-Connect callback HMAC-SHA512 over '<timestamp>.<body>'."""
    mac = hmac.new(
        secret.encode("utf-8"),
        timestamp.encode("utf-8") + b"." + raw_body,
        hashlib.sha512,
    ).hexdigest()
    return hmac.compare_digest(mac, signature_hex.strip().lower())


def generate_test_rsa_jwk(
    kid: str,
    *,
    use: str | None = None,
    key_ops: Sequence[str] | None = ("wrapKey",),
    alg: str = FIT_CONNECT_JWE_ALG,
    size: int = MIN_RSA_KEY_BITS,
    include_x5c: bool = False,
    common_name: str = "KIVP-adapter FIT-Connect TEST",
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Generate a 4096-bit RSA (public_jwk, private_jwk) pair matching FIT-Connect JWK conventions."""
    params: dict[str, Any] = {"kty": "RSA", "size": size, "kid": kid, "alg": alg}
    if use is not None:
        params["use"] = use
    elif key_ops is not None:
        params["key_ops"] = list(key_ops)

    if include_x5c:
        priv_rsa = rsa.generate_private_key(public_exponent=65537, key_size=size)
        now = dt.datetime.now(dt.timezone.utc)
        subject = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "DE"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "KIVP TEST"),
            x509.NameAttribute(NameOID.COMMON_NAME, common_name),
        ])
        is_enc = alg == FIT_CONNECT_JWE_ALG
        cert = (
            x509.CertificateBuilder()
            .subject_name(subject)
            .issuer_name(subject)
            .public_key(priv_rsa.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - dt.timedelta(minutes=5))
            .not_valid_after(now + dt.timedelta(days=365))
            .add_extension(
                x509.KeyUsage(
                    digital_signature=not is_enc,
                    content_commitment=False,
                    key_encipherment=is_enc,
                    data_encipherment=False,
                    key_agreement=False,
                    key_cert_sign=False,
                    crl_sign=False,
                    encipher_only=False,
                    decipher_only=False,
                ),
                critical=True,
            )
            .sign(priv_rsa, hashes.SHA512())
        )
        pem = priv_rsa.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
        key = jwk.JWK.from_pem(pem)
        key.update(kid=kid, alg=alg)
        if use is not None:
            key.update(use=use)
        elif key_ops is not None:
            key.update(key_ops=list(key_ops))
        x5c_b64 = base64.b64encode(cert.public_bytes(serialization.Encoding.DER)).decode("ascii")
        pub = json.loads(key.export_public())
        pub["x5c"] = [x5c_b64]
        priv = json.loads(key.export_private())
        priv["x5c"] = [x5c_b64]
        if "key_ops" in params and "wrapKey" in params["key_ops"]:
            priv["key_ops"] = ["unwrapKey"]
        elif "key_ops" in params and "verify" in params["key_ops"]:
            priv["key_ops"] = ["sign"]
        return pub, priv

    key = jwk.JWK.generate(**params)
    pub = json.loads(key.export_public())
    priv = json.loads(key.export_private())
    if "key_ops" in params and "wrapKey" in params["key_ops"]:
        priv["key_ops"] = ["unwrapKey"]
    elif "key_ops" in params and "verify" in params["key_ops"]:
        priv["key_ops"] = ["sign"]
    return pub, priv
