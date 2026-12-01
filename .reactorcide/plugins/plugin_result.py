from pathlib import Path
import os
import time
from src.plugins import Plugin, PluginPhase
class Proof(Plugin):
    def __init__(self):
        super().__init__(name="proof", priority=50)
    def supported_phases(self):
        return [PluginPhase.POST_SOURCE_PREP]
    def execute(self, context):
        kind=os.environ.get("PROOF_JOB")
        if kind=="push": time.sleep(45)
        if kind=="release" and (Path(context.config.code_dir)/"release-result").read_text().strip()=="fail":
            raise RuntimeError("intentional fixture release failure")
