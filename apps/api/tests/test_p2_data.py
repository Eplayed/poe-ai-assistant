from pathlib import Path

from app.services.p2_data import P2DataService


RELEASE_DIR = (
    Path(__file__).resolve().parents[4]
    / "p2-database"
    / "translated-data"
    / "release"
)


def test_release_summary_reads_real_p2_database():
    service = P2DataService(RELEASE_DIR)
    summary = service.get_release_summary()

    assert summary["buildIndex"]["skillCount"] > 0
    assert summary["buildIndex"]["equipmentCount"] > 0
    assert summary["economy"]["coreRates"]


def test_search_skill_builds_matches_chinese_or_english_name():
    service = P2DataService(RELEASE_DIR)
    results = service.search_skill_builds("能量", limit=5)

    assert results
    assert "source" in results[0]
