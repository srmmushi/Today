"""Configuration validation logic."""

from typing import Any, Dict, List, Optional, Tuple

from config.schema import validate_schema_key, get_known_keys


def flatten_config(config: Dict[str, Any], prefix: str = "") -> Dict[str, Any]:
    result = {}
    for key, value in config.items():
        full_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            result.update(flatten_config(value, full_key))
        else:
            result[full_key] = value
    return result


class ConfigValidator:
    """Validates configuration against the defined schema."""

    def __init__(self, strict: bool = False):
        self.strict = strict
        self.errors: List[str] = []
        self.warnings: List[str] = []

    def validate(self, config: Dict[str, Any]) -> Tuple[bool, List[str], List[str]]:
        self.errors = []
        self.warnings = []
        flat = flatten_config(config)

        for key, value in flat.items():
            known_key = self._match_key(key)
            if known_key is None:
                msg = f"Unknown configuration key: {key}"
                if self.strict:
                    self.errors.append(msg)
                else:
                    self.warnings.append(msg)
                continue
            if not validate_schema_key(known_key, value):
                self.errors.append(f"Invalid value for {known_key}: {value!r}")

        return len(self.errors) == 0, self.errors, self.warnings

    def _match_key(self, key: str) -> Optional[str]:
        known = get_known_keys()
        for k in known:
            if key == k or key.endswith("." + k.split(".")[-1]):
                return k
        return None

    def merge_with_defaults(self, user_config: Dict[str, Any],
                            defaults: Dict[str, Any]) -> Dict[str, Any]:
        return deep_merge(defaults, user_config)


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result
