from pathlib import Path

import pytest

from app.providers.base import ProviderUnavailable
from app.providers.cache import RequestCache


async def no_network():
    pytest.fail("Replay must not call a provider")


@pytest.mark.asyncio
async def test_interrupted_record_keeps_previous_complete_fixture(tmp_path, monkeypatch):
    record = RequestCache(tmp_path, "record")
    replay = RequestCache(tmp_path, "replay")
    payload = {"query": "fictional example"}

    async def previous():
        return {"text": "last complete fixture"}

    async def updated():
        return {"text": "replacement fixture"}

    await record.get_or_fetch("sec", payload, previous)

    def fail_replace(_source, _target):
        raise OSError("synthetic replacement failure")

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", fail_replace)
        with pytest.raises(OSError, match="synthetic replacement failure"):
            await record.get_or_fetch("sec", payload, updated)
    assert await replay.get_or_fetch("sec", payload, no_network) == {"text": "last complete fixture"}
    assert not list(tmp_path.rglob(".record-*"))


@pytest.mark.asyncio
@pytest.mark.parametrize("bad_fixture", ["not-json", "[]"])
async def test_replay_reports_invalid_fixture_without_a_provider_call(tmp_path, bad_fixture):
    replay = RequestCache(tmp_path, "replay")
    payload = {"query": "fictional example"}
    folder = tmp_path / "sec"
    folder.mkdir()
    path = folder / f"{replay.key('sec', payload)}.json"
    path.write_text(bad_fixture, encoding="utf-8")
    with pytest.raises(ProviderUnavailable, match="Invalid replay fixture"):
        await replay.get_or_fetch("sec", payload, no_network)
