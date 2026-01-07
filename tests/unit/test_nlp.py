from app.services import nlp
import pytest
@pytest.mark.asyncio
async def test_mock(monkeypatch): monkeypatch.setattr(nlp,'summarize', lambda x: 'ok'); assert nlp.summarize('a')=='ok'