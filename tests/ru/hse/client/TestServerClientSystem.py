import os
from pathlib import Path
import shutil
import socket
from subprocess import PIPE, Popen, TimeoutExpired
import time
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server_ready(process: Popen, port: int, log: Path) -> None:
    # Сервер пишет эту строку после регистрации всех HTTP-маршрутов.
    ready_message = f"Server is running on http://localhost:{port}"
    deadline = time.monotonic() + 30
    while process.poll() is None and time.monotonic() < deadline:
        if ready_message in log.read_text(encoding="utf-8", errors="replace"):
            return
        time.sleep(0.1)
    details = log.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Сервер не готов на порту {port}\n{details}")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_url(self, tmp_path_factory):
        external_url = os.getenv("SERVER_URL")
        if external_url:
            yield external_url
            return

        java = shutil.which("java")
        if java is None:
            raise RuntimeError("Для системных тестов нужна Java")
        jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
        work_dir = tmp_path_factory.mktemp("server")
        log = work_dir / "server.log"
        # Порт выбирает ОС, чтобы не занять фиксированный порт AirPlay или CI.
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]

        with log.open("w") as output, Popen(
            [java, "-jar", str(jar), str(port)],
            cwd=work_dir,
            stdin=PIPE,
            stdout=output,
            stderr=output,
            text=True,
        ) as process:
            try:
                _wait_server_ready(process, port, log)
                yield f"http://127.0.0.1:{port}"
            finally:
                if process.poll() is None:
                    try:
                        process.communicate("stop\n", timeout=5)
                    except TimeoutExpired:
                        process.kill()
                        process.communicate()

    @pytest.fixture
    def client(self, server_url):
        return Client(server_url, None)

    def test_client_register_success(self, client):
        # arrange
        login = f"register_{uuid4().hex}"

        # act
        account = client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        assert client.logout(account)

    def test_client_login_success(self, client):
        # arrange
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert client.logout(account)

        # act
        account = client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        assert client.logout(account)
