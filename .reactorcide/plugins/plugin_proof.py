from pathlib import Path
import os
import subprocess
from src.plugins import Plugin, PluginPhase
class Proof(Plugin):
    def __init__(self):
        super().__init__(name="proof", priority=50)
    def supported_phases(self):
        return [PluginPhase.POST_SOURCE_PREP]
    def execute(self, context):
        mode = os.environ.get("DRILL_MODE")
        if not mode:
            return
        source = Path(context.config.code_dir)
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=source, text=True).strip()
        expected = "https://vcsstar.squizzlezig.com/xtestingx/mirror.git"
        assert git("remote", "get-url", "origin") == expected, "wrong origin"
        assert os.environ["REACTORCIDE_CI_SOURCE_URL"] == expected, "wrong CI repository"
        sha = git("rev-parse", "HEAD")
        assert sha == os.environ["REACTORCIDE_SHA"], "wrong source revision"
        if mode == "check":
            assert (source / "proof-result").read_text().strip() == "pass", "controlled test failure"
        if mode == "tag":
            assert os.environ.get("DRILL_WRITER"), "release credential missing"
            helper = '!f() { if test "$1" = get; then echo username=git; echo "password=$DRILL_WRITER"; fi; }; f'
            git("-c", "credential.helper=", "-c", "credential.https://vcsstar.squizzlezig.com.helper="+helper, "push", "--atomic", "origin", sha+":refs/tags/zest-retest-1129-2349/package/v0.0.1", sha+":refs/tags/zest-retest-1129-2349/website/v0.0.1")
