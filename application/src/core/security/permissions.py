import re
import json
from typing import Optional
from pathlib import Path
from functools import lru_cache

from application.src.core.config.settings import settings

__all__ = ("get_permission_store", )


class PermissionsStore:

    _METHOD_PERMISSION_MAPPING = {  # noqa: RUF012
        "get": "read",
        "post": "write",
        "delete": "delete",
    }

    def __init__(self, path: Path) -> None:
        self._rules = PermissionsStore._load_permission(path)

    def has_permission(self, user_role: str, resource: str, action: Optional[str]) -> bool:
        if user_role in self._rules:
            return self._parse_pattern(user_role, resource, action)

        return False

    def _parse_pattern(self, user_role: str, resource: str, action: Optional[str]) -> bool:
        role_rules = self._rules[user_role]

        for rule, actions in role_rules.items():
            pattern = rf"^{re.escape(rule)}(?:/.*)?$"
            if re.match(pattern, resource):
                return action in actions

        return False

    @staticmethod
    def translate_method_to_action(method: str) -> Optional[str]:
        return PermissionsStore._METHOD_PERMISSION_MAPPING.get(method.lower())

    @staticmethod
    def _load_permission(path: Path) -> dict[str, dict[str, list[str]]]:
        with open(path, "r", encoding="utf-8") as rules:
            return json.load(rules)


@lru_cache(maxsize=1)
def get_permission_store() -> PermissionsStore:
    return PermissionsStore(settings.permission.path)
