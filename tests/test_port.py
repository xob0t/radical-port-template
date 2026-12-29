"""Run with a sibling Radical checkout or set RADICAL_ROOT."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENGINE = Path(os.environ.get("RADICAL_ROOT") or ROOT.parent / "radical").resolve()


class TemplateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.game = self.root / "install"
        self.port = self.root / "port"
        self.port.mkdir()
        shutil.copy2(ROOT / "port.py", self.port)
        shutil.copytree(ROOT / "web", self.port / "web")

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-I", "port.py", *args], cwd=self.port,
                                env=dict(os.environ, GAME_ROOT=str(self.game), RADICAL_ROOT=str(ENGINE)),
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def initialize(self, kind):
        init = ["init", "--name", "demo", "--version", "build 1"]
        self.cli(*init)
        self.cli(*init, ok=False)
        self.cli("check")
        pack = json.loads((self.port / "recovered/game-pack.json").read_text(encoding="utf-8"))
        self.assertNotIn("vita", pack)
        self.cli("web")
        site = self.port / "work/web-site/web"
        config = json.loads((site / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(config["game"]["scripting"], kind)
        self.assertNotIn(str(self.game), json.dumps(config))
        self.assertNotIn("packageName", config)
        self.assertFalse(list(site.rglob("*.dll")))
        self.cli("web", "--out", "web", ok=False)
        self.cli("run", "--frames", "0", ok=False)
        return config["game"]

    def test_mono(self):
        dll = self.game / "Demo_Data/Managed/Assembly-CSharp.dll"
        dll.parent.mkdir(parents=True)
        dll.write_bytes(b"sample")
        game = self.initialize("mono")
        self.assertIn("Demo_Data/Managed/Assembly-CSharp.dll", game["builds"][0]["files"])

    def test_il2cpp(self):
        metadata = self.game / "Demo_Data/il2cpp_data/Metadata/global-metadata.dat"
        metadata.parent.mkdir(parents=True)
        metadata.write_bytes(b"metadata")
        (self.game / "GameAssembly.dll").write_bytes(b"binary")
        self.initialize("il2cpp")

    def test_optional_vita_target(self):
        dll = self.game / "Demo_Data/Managed/Assembly-CSharp.dll"
        dll.parent.mkdir(parents=True)
        dll.write_bytes(b"sample")
        init = ["init", "--name", "Demo", "--version", "1"]
        path = self.port / "recovered/game-pack.json"
        for args in (["--target", "vita"], ["--title-id", "DEMO00001"],
                     ["--target", "vita", "--title-id", "invalid"]):
            self.cli(*init, *args, ok=False)
            self.assertFalse(path.exists())
        self.cli(*init, "--target", "vita", "--title-id", "DEMO00001")
        self.cli("check")
        self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["vita"], {
            "title_id": "DEMO00001", "title": "Demo", "platform": "WindowsPlayer",
            "data": "ux0:radical-data/DEMO00001/Data",
        })

    def test_incomplete(self):
        (self.game / "Demo_Data").mkdir(parents=True)
        self.cli("init", "--name", "demo", "--version", "1", ok=False)
        self.assertFalse((self.port / "recovered/game-pack.json").exists())
