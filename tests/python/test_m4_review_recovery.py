"""Receipt interruption and real worker-lifecycle regressions; no Blender required."""
import importlib.util
import json
from pathlib import Path
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts/blender'))
from m4_review_receipts import atomic_json,read_entries

class ReviewReceiptInterruption(unittest.TestCase):
    def test_truncated_receipt_forces_work_to_be_repeated(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'receipt.json'
            path.write_text('[{"camera":')
            self.assertEqual(read_entries(path),[])

    def test_failed_replace_preserves_previous_complete_receipt(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'receipt.json'
            original=[{'camera':'HQ-01-detail','status':'old'}]
            path.write_text(json.dumps(original))
            with patch.object(Path,'replace',side_effect=OSError('interrupted replacement')):
                with self.assertRaises(OSError):atomic_json(path,[{'camera':'HQ-02-detail'}])
            self.assertEqual(read_entries(path),original)

@unittest.skipUnless(sys.platform=='linux','Linux production supervisor')
class ReviewWorkerLifecycle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec=importlib.util.spec_from_file_location('m4_supervisor',ROOT/'scripts/m4-run-review.py')
        cls.runner=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.runner)

    def exercise(self,keep_parent):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);heartbeat=root/'heartbeat';pidfile=root/'child-pid'
            child=("import time\n"+f"p={str(heartbeat)!r}\n"+
                   "while True:\n with open(p,'ab',buffering=0) as f:f.write(b'x')\n time.sleep(.03)\n")
            parent=("import subprocess,sys,time\nfrom pathlib import Path\n"+
                    f"child=subprocess.Popen([sys.executable,'-c',{child!r}])\n"+
                    f"Path({str(pidfile)!r}).write_text(str(child.pid))\n"+
                    f"heartbeat=Path({str(heartbeat)!r})\n"+
                    "deadline=time.monotonic()+5\n"+
                    "while not heartbeat.exists() and time.monotonic()<deadline:time.sleep(.01)\n"+
                    "assert heartbeat.exists(),'fixture child did not start'\n"+
                    ("while True:time.sleep(.1)\n" if keep_parent else ""))
            try:
                command=[sys.executable,'-c',parent]
                if keep_parent:
                    with self.assertRaises(subprocess.TimeoutExpired):
                        self.runner.run_command(command,root/'worker.log',3)
                else:self.runner.run_command(command,root/'worker.log',10)
                self.assertTrue(heartbeat.exists())
                # This checks activity, not /proc PIDs: /proc may expose a different namespace.
                time.sleep(.15);before=heartbeat.stat().st_size;time.sleep(.2)
                self.assertEqual(before,heartbeat.stat().st_size,'Fixture descendant survived cleanup')
            finally:
                if pidfile.exists() and heartbeat.exists():
                    before=heartbeat.stat().st_size;time.sleep(.1)
                    if heartbeat.stat().st_size!=before:
                        try:os.kill(int(pidfile.read_text()),signal.SIGKILL)
                        except ProcessLookupError:pass

    def test_successful_wrapper_cannot_leave_descendant_running(self):
        self.exercise(False)

    def test_timeout_stops_wrapper_and_descendant(self):
        self.exercise(True)

if __name__=='__main__':unittest.main()
