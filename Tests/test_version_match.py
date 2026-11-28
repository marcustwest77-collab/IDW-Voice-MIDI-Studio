import re
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'Companion'))
import audio_lab


def plugin_version():
    text = (ROOT / 'CMakeLists.txt').read_text(encoding='utf-8')
    match = re.search(r'project\s*\(\s*IDWVoiceMIDIStudio\s+VERSION\s+(\d+)\.(\d+)', text)
    if not match:
        raise AssertionError('CMakeLists.txt has no project(IDWVoiceMIDIStudio VERSION major.minor) line')
    return '%s.%s' % match.groups()


class VersionTests(unittest.TestCase):
    def test_audio_lab_matches_the_plugin_version(self):
        self.assertEqual(audio_lab.VERSION, plugin_version(),
                         'Companion/audio_lab.py VERSION must match project(... VERSION) in CMakeLists.txt')

    def test_window_and_cli_use_that_version(self):
        self.assertIn('V' + audio_lab.VERSION, audio_lab.window_title())
        self.assertIn(audio_lab.VERSION, audio_lab.make_parser().description)


if __name__ == '__main__':
    unittest.main()
