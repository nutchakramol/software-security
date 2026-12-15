"""Student task: authenticate tokens and authorize each object. Sandbox only."""
import jwt


def decode_identity(token: str, secret: str, audience: str) -> str:
    """Return the authenticated subject or raise jwt.InvalidTokenError."""
    claims = jwt.decode(
        token,
        secret,
        algorithms=["HS256"],
        audience=audience,
        options={"require": ["sub", "exp", "aud"]},
    )
    if not claims["sub"]:
        raise jwt.InvalidTokenError("empty sub")
    return claims["sub"]


def owns_order(user: str, order: dict) -> bool:
    """Return True only when the authenticated user owns this order."""
    return order.get("owner") == user
