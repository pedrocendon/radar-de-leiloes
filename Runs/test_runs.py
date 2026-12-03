import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from Runs.runs import ROOT, run_locked


class RunsTests(unittest.TestCase):
    def test_prepare_and_legacy_launcher_use_the_project_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / 'project'
            package = project / 'Runs'
            package.mkdir(parents=True)
            for name in ('__init__.py', '__main__.py', 'runs.py'):
                shutil.copy2(ROOT / 'Runs' / name, package / name)
            shutil.copy2(ROOT / 'run.py', project / 'run.py')
            shutil.copy2(ROOT / 'config.example.json', project / 'config.example.json')

            result = subprocess.run(
                [sys.executable, '-B', '-m', 'Runs', '--prepare'],
                cwd=project, capture_output=True, timeout=15,
            )
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
            config = project / 'config.json'
            self.assertEqual(config.read_bytes(), (project / 'config.example.json').read_bytes())
            self.assertEqual((project / 'references.json').read_text(encoding='utf-8'), '[]\n')
            self.assertTrue((project / 'data').is_dir())

            config.write_text('{"saved_preferences": true}', encoding='utf-8')
            result = subprocess.run(
                [sys.executable, '-B', str(project / 'run.py'), '--prepare'],
                cwd=directory, capture_output=True, timeout=15,
            )
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
            self.assertEqual(config.read_text(encoding='utf-8'), '{"saved_preferences": true}')
            self.assertFalse((Path(directory) / 'config.json').exists())

    def test_search_can_retry_after_collection_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            with patch('engine.run', side_effect=[OSError('collection failed'), ['result']]) as collect:
                with self.assertRaisesRegex(OSError, 'collection failed'):
                    run_locked(base)
                self.assertEqual(run_locked(base), ['result'])
            self.assertEqual(collect.call_count, 2)
