import re
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'Companion'))
import audio_lab


def cmake_version():
    text = (ROOT / 'CMakeLists.txt').read_text(encoding='utf-8')
    match = re.search(r'project\s*\(\s*IDWVoiceMIDIStudio\s+VERSION\s+(\d+)\.(\d+)\.(\d+)', text)
    if not match:
        raise AssertionError('CMakeLists.txt has no project(IDWVoiceMIDIStudio VERSION major.minor.patch) line')
    return match.groups()


MAJOR, MINOR, PATCH = cmake_version()
SHORT = MAJOR + '.' + MINOR
FULL = SHORT + '.' + PATCH

# Every hardcoded version label that reaches a user, so bumping CMakeLists.txt
# cannot leave a stale number in an installer, a package name or the UI.
SHIPPED_LABELS = {
    'Companion/audio_lab.py': ["VERSION = '%s'" % SHORT, 'IDW-V%s-Lyrics.png' % SHORT],
    'Source/StandaloneApp.cpp': ['return "%s";' % FULL],
    'Source/SettingsMigration.h': ['currentSettingsName = "IDW Voice MIDI Studio V%s"' % SHORT],
    'Source/PluginEditor.cpp': ['"IDW V%s "' % SHORT, 'drawText("V%s"' % SHORT,
                                'IDW Voice MIDI Studio %s setup report' % FULL, '/ VERSION %s' % SHORT],
    'installer/windows/IDWVoiceMIDIStudio.iss': ['#define AppVersion "%s"' % FULL],
    'installer/macos/package.sh': ['VERSION="%s"' % FULL],
    'scripts/build-windows.ps1': ["'IDW-V%s-Windows-'" % SHORT, 'start "IDW V%s"' % SHORT,
                                  'IDW-V%s-Preview.png' % SHORT],
    'scripts/package-audio-lab.ps1': ['IDW-V%s-Take-Editor.png' % SHORT, 'IDW-V%s-Lyrics.png' % SHORT],
    '.github/workflows/build.yml': ['build/IDW-V%s-*.png' % SHORT],
    'Tests/ProcessorTests.cpp': ['IDW-V%s-Preview.png' % SHORT, 'IDW-V%s-Connection.png' % SHORT],
    'START-HERE.txt': ['IDW VOICE MIDI STUDIO V%s' % SHORT],
    'START-HERE.html': ['<title>IDW V%s setup</title>' % SHORT],
    'docs/USER_MANUAL.md': ['It documents version %s.' % SHORT],
}


class VersionTests(unittest.TestCase):
    def test_audio_lab_matches_the_plugin_version(self):
        self.assertEqual(audio_lab.VERSION, SHORT,
                         'Companion/audio_lab.py VERSION must match project(... VERSION) in CMakeLists.txt')

    def test_window_and_cli_use_that_version(self):
        self.assertIn('V' + audio_lab.VERSION, audio_lab.window_title())
        self.assertIn(audio_lab.VERSION, audio_lab.make_parser().description)

    def test_shipped_labels_use_the_cmake_version(self):
        for name, labels in SHIPPED_LABELS.items():
            text = (ROOT / name).read_text(encoding='utf-8')
            for label in labels:
                with self.subTest(file=name, label=label):
                    self.assertIn(label, text,
                                  '%s has a version label that no longer matches %s in CMakeLists.txt'
                                  % (name, FULL))


if __name__ == '__main__':
    unittest.main()
