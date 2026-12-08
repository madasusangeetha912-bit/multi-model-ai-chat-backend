import os


class ConfigurationError(Exception):
    """Raised when API configuration is missing."""


def get_api_key(provider):
    provider = provider.lower()

    if provider == "openai":
        key = os.getenv("OPENAI_API_KEY")

    elif provider == "gemini":
        key = os.getenv("GEMINI_API_KEY")

    else:
        raise ValueError(f"Unknown provider: {provider}")

    if not key:
        raise ConfigurationError(
            f"{provider.upper()} API key is missing. "
            "Please configure your environment variable."
        )

    return key


def validate_provider(provider):
    if provider.lower() not in ("openai", "gemini"):
        raise ValueError(f"Unknown provider: {provider}")

    return True
