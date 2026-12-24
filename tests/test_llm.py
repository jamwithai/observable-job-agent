from unittest.mock import Mock

import pytest
from pydantic import SecretStr

from job_scout import llm


@pytest.mark.parametrize("shell_key", [None, "shell-key"])
def test_groq_key_from_dotenv_respects_environment(tmp_path, monkeypatch, shell_key):
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".env").write_text("GROQ_API_KEY=file-key\n")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    if shell_key:
        monkeypatch.setenv("GROQ_API_KEY", shell_key)
    init = Mock()
    monkeypatch.setattr(llm, "init_chat_model", init)

    try:
        llm.get_chat_model("groq:test")
        init.assert_called_once_with("groq:test", temperature=0.0, api_key=SecretStr(shell_key or "file-key"))
    finally:
        llm.get_chat_model.cache_clear()
