import json
from functools import cached_property
from pathlib import Path
from typing import Any


class P2DataError(RuntimeError):
    """Raised when required p2-database data is unavailable."""


class P2DataService:
    """Read-only adapter over p2-database release JSON files.

    This service intentionally does not crawl, mutate, or publish data. The
    source of truth remains p2-database.
    """

    def __init__(self, release_dir: Path):
        self.release_dir = Path(release_dir)

    def _path(self, *parts: str) -> Path:
        return self.release_dir.joinpath(*parts)

    def _read_json(self, *parts: str) -> Any:
        path = self._path(*parts)
        if not path.exists():
            raise P2DataError(f"Data file not found: {path}")
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise P2DataError(f"Invalid JSON file: {path}") from exc

    @cached_property
    def ladder_analysis(self) -> dict[str, Any]:
        return self._read_json("ladder_analysis.json")

    @cached_property
    def ladder_build_index(self) -> dict[str, Any]:
        return self._read_json("miniprogram_data", "ladder_build_index.json")

    @cached_property
    def economy_digest(self) -> dict[str, Any]:
        return self._read_json("miniprogram_data", "economy_digest.json")

    @cached_property
    def cn_market_digest(self) -> dict[str, Any]:
        return self._read_json("miniprogram_data", "cn_market_digest.json")

    def get_release_summary(self) -> dict[str, Any]:
        economy = self.economy_digest
        cn_market = self.cn_market_digest
        index = self.ladder_build_index
        ladder = self.ladder_analysis

        return {
            "releaseDir": str(self.release_dir),
            "ladder": {
                "updatedAt": ladder.get("updateTime"),
                "totalPlayers": ladder.get("totalPlayers"),
                "sampledPlayers": ladder.get("sampledPlayers"),
                "classCount": len(ladder.get("classDistribution") or []),
                "topSkillCount": len(ladder.get("topActiveSkills") or []),
                "topEquipmentCount": len(ladder.get("topUniqueEquipment") or []),
            },
            "buildIndex": {
                "updatedAt": index.get("updatedAt"),
                "totalPlayers": index.get("totalPlayers"),
                "skillCount": len(index.get("skills") or []),
                "equipmentCount": len(index.get("equipment") or []),
            },
            "economy": {
                "updatedAt": economy.get("updatedAt"),
                "league": (economy.get("league") or {}).get("displayName"),
                "itemCount": (economy.get("summary") or {}).get("itemCount"),
                "selectedItemCount": (economy.get("summary") or {}).get("selectedItemCount"),
                "coreRates": economy.get("coreRates") or {},
            },
            "cnMarket": {
                "updatedAt": cn_market.get("updatedAt"),
                "source": (cn_market.get("source") or {}).get("name"),
                "itemCount": len(cn_market.get("items") or []),
            },
        }

    def get_ladder_summary(self, limit: int = 8) -> dict[str, Any]:
        ladder = self.ladder_analysis
        return {
            "updatedAt": ladder.get("updateTime"),
            "totalPlayers": ladder.get("totalPlayers"),
            "sampledPlayers": ladder.get("sampledPlayers"),
            "classDistribution": (ladder.get("classDistribution") or [])[:limit],
            "topActiveSkills": (ladder.get("topActiveSkills") or [])[:limit],
            "topSupportSkills": (ladder.get("topSupportSkills") or [])[:limit],
            "topUniqueEquipment": (ladder.get("topUniqueEquipment") or [])[:limit],
            "source": "p2-database/translated-data/release/ladder_analysis.json",
        }

    def search_skill_builds(self, query: str, limit: int = 10) -> list[dict[str, Any]]:
        return self._search_index_items("skills", query, limit)

    def search_equipment_builds(self, query: str, limit: int = 10) -> list[dict[str, Any]]:
        return self._search_index_items("equipment", query, limit)

    def _search_index_items(self, key: str, query: str, limit: int) -> list[dict[str, Any]]:
        q = query.strip().lower()
        if not q:
            return []

        items = self.ladder_build_index.get(key) or []
        matched = []
        for item in items:
            name = str(item.get("name") or "").lower()
            original = str(item.get("originalName") or "").lower()
            if q in name or q in original:
                matched.append(
                    {
                        "id": item.get("id"),
                        "name": item.get("name"),
                        "originalName": item.get("originalName"),
                        "icon": item.get("icon"),
                        "count": item.get("count"),
                        "percent": item.get("percent"),
                        "classes": item.get("classes") or [],
                        "detailPath": item.get("detailPath"),
                        "source": "p2-database/translated-data/release/miniprogram_data/ladder_build_index.json",
                    }
                )

        return sorted(
            matched,
            key=lambda x: (x.get("count") or 0, x.get("percent") or 0),
            reverse=True,
        )[:limit]

    def get_economy_summary(self, limit_sections: int = 6) -> dict[str, Any]:
        economy = self.economy_digest
        return {
            "updatedAt": economy.get("updatedAt"),
            "league": economy.get("league") or {},
            "source": economy.get("source") or {},
            "units": economy.get("units") or {},
            "coreRates": economy.get("coreRates") or {},
            "summary": economy.get("summary") or {},
            "categorySummary": economy.get("categorySummary") or [],
            "sections": (economy.get("sections") or [])[:limit_sections],
            "sourceFile": "p2-database/translated-data/release/miniprogram_data/economy_digest.json",
        }
