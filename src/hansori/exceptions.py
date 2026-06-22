class HansoriError(Exception):
    """Base exception for predictable Hansori failures."""


class ManifestError(HansoriError):
    """Raised when a manifest is malformed or inconsistent."""


class CaptionError(HansoriError):
    """Raised when caption text cannot be parsed."""
