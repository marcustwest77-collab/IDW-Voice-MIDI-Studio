import os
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
# Matches 9.2 and 9.2.0 but not 9.25 or 9.2.1, and still matches inside names that
# continue after a dot ("...V9.2.settings") or a hyphen ("IDW-V9.2-Preview.png").
VERSION_TOKEN = re.compile(r'(?<![\d.])' + re.escape(SHORT) + r'(?:\.' + re.escape(PATCH) + r')?(?!\d)(?!\.\d)')

# Every hardcoded version label that reaches a user, so bumping CMakeLists.txt
# cannot leave a stale number in an installer, a package name or the UI.
SHIPPED_LABELS = {
    'Companion/audio_lab.py': ["VERSION = '%s'" % SHORT, 'IDW-V%s-Lyrics.png' % SHORT],
    'Source/StandaloneApp.cpp': ['return "%s";' % FULL],
    'Source/SettingsMigration.h': ['currentSettingsName = "IDW Voice MIDI Studio V%s"' % SHORT],
    'Source/PluginEditor.cpp': ['"IDW V%s "' % SHORT, 'drawText("V%s"' % SHORT,
                                'IDW Voice MIDI Studio %s setup report' % FULL, '/ VERSION %s' % SHORT],
    'installer/windows/IDWVoiceMIDIStudio.iss': ['#define AppVersion "%s"' % FULL,
                                                  'docs\\V%s-AUDIO-LAB.md' % SHORT],
    'installer/macos/package.sh': ['VERSION="%s"' % FULL],
    'scripts/build-windows.ps1': ["'IDW-V%s-Windows-'" % SHORT, 'start "IDW V%s"' % SHORT,
                                  "'IDW-V%s-Preview.png'" % SHORT, "'IDW-V%s-Minimum.png'" % SHORT,
                                  "'IDW-V%s-Studio.png'" % SHORT, "'IDW-V%s-Instrument.png'" % SHORT,
                                  "'IDW-V%s-Connection.png'" % SHORT, 'IDW-V%s-* previews' % SHORT,
                                  "'V%s-AUDIO-LAB.md'" % SHORT],
    'scripts/package-audio-lab.ps1': ['IDW-V%s-Take-Editor.png' % SHORT, 'IDW-V%s-Lyrics.png' % SHORT],
    '.github/workflows/build.yml': ['build/IDW-V%s-*.png' % SHORT],
    'Tests/ProcessorTests.cpp': ['IDW-V%s-Preview.png' % SHORT, 'IDW-V%s-Connection.png' % SHORT],
    'START-HERE.txt': ['IDW VOICE MIDI STUDIO V%s' % SHORT, 'docs/V%s-AUDIO-LAB.md' % SHORT],
    'START-HERE.html': ['<title>IDW V%s setup</title>' % SHORT,
                        '<h1>IDW Voice MIDI Studio V%s</h1>' % SHORT,
                        'href="docs/V%s-AUDIO-LAB.md"' % SHORT],
    # The manual's settings file and folder names are not pinned here: they are
    # derived from Source/SettingsMigration.h by labels_for() below.
    'docs/USER_MANUAL.md': ['It documents version %s.' % SHORT, 'this V%s package' % SHORT,
                            '`docs/V%s-AUDIO-LAB.md`' % SHORT],
    'docs/FL_STUDIO_SETUP.md': ['# IDW V%s + FL Studio' % SHORT],
    'README.md': ['this V%s package' % SHORT, '`docs/V%s-AUDIO-LAB.md`' % SHORT],
}

# Version names that belong to history, not to the current release: they must
# stay as written when the version moves, so they are exempt but not required.
HISTORICAL_LABELS = {
    'docs/USER_MANUAL.md': ['unreleased V%s development build' % SHORT],
}

# The sweep walks the whole repository so a new shipped folder or file is covered
# without editing a glob. Only these paths are skipped, because their old version
# names are history or internal and must not move: the source of truth, the tests,
# internal release notes and docs that describe earlier releases. A version-named
# doc (such as the Audio Lab notes) becomes history once the version moves, so it
# is listed here too.
EXCLUDED_PATHS = (
    'CMakeLists.txt',
    'Tests',
    'RELEASE_CHECKLIST.md',
    'docs/CHANGES-4.1.md',
    'docs/REPOSITORY_REVIEW.md',
    'docs/SYNTAX-CHECK.txt',
    'docs/V5-CHECKS.txt',
    'docs/V5-START-HERE.html',
    'docs/V5-TEST-CHECKLIST.md',
    'docs/V5-VALIDATION.md',
    'docs/V6-LOCAL-CHECKS.txt',
    'docs/V6-UPGRADE.md',
    'docs/V6.1-UPGRADE.md',
    'docs/V6.2-UPGRADE.md',
    'docs/V6.3-UPGRADE.md',
    'docs/V6.4-UPGRADE.md',
    'docs/V6.5-UPGRADE.md',
    'docs/V6.6-UPGRADE.md',
    'docs/V9.2-AUDIO-LAB.md',
    'docs/VALIDATION-4.1.md',
    'docs/VALIDATION.md',
    'docs/VERSION_3.md',
)
EXCLUDED_DIRS = ('.git', '.review', '.venv', '__pycache__', 'node_modules',
                 'build', 'release', 'audio-lab-build', 'audio-lab-dist')


def blank_comments(text, suffix):
    """Replace comments with spaces so offsets and line numbers stay valid."""
    out = list(text)
    if suffix in ('.cpp', '.h', '.hpp', '.iss'):
        line_marker = '//' if suffix != '.iss' else ';'
        start = 0
        length = len(text)
        while start < length:
            line_end = text.find('\n', start)
            line_end = length if line_end < 0 else line_end
            marker = text.find(line_marker, start, line_end)
            if marker < 0 and suffix != '.iss':
                marker = text.find('/*', start, line_end)
            if marker < 0:
                start = line_end + 1
                continue
            if suffix != '.iss' and text.startswith('/*', marker):
                close = text.find('*/', marker + 2)
                close = length if close < 0 else close + 2
                end = close
            else:
                end = line_end
            for index in range(marker, end):
                if out[index] != '\n':
                    out[index] = ' '
            start = end if end > line_end else line_end + 1
    elif suffix in ('.py', '.sh', '.ps1', '.yml', '.yaml'):
        offset = 0
        for line in text.splitlines(keepends=True):
            marker = line.find('#')
            if marker >= 0:
                for index in range(offset + marker, offset + len(line.rstrip('\n'))):
                    if out[index] != '\n':
                        out[index] = ' '
            offset += len(line)
    return ''.join(out)


def shipped_files():
    """Yield (path, text) for every file the sweep audits, newest folders included."""
    excluded = set(EXCLUDED_PATHS)
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        for filename in sorted(filenames):
            path = Path(dirpath) / filename
            name = path.relative_to(ROOT).as_posix()
            if name in excluded or any(name.startswith(entry + '/') for entry in excluded):
                continue
            try:
                yield name, path.read_text(encoding='utf-8')
            except (UnicodeDecodeError, OSError):
                continue


SETTINGS_HEADER = 'Source/SettingsMigration.h'
MANUAL = 'docs/USER_MANUAL.md'


def settings_names():
    """The settings names exactly as Source/SettingsMigration.h defines them."""
    text = (ROOT / SETTINGS_HEADER).read_text(encoding='utf-8')
    names = dict(re.findall(r'inline constexpr const char\* (\w+)\s*=\s*"([^"]*)"', text))
    missing = {'currentSettingsName', 'legacySettingsName', 'devBuildSettingsFileName'} - set(names)
    if missing:
        raise AssertionError('%s no longer defines %s' % (SETTINGS_HEADER, ', '.join(sorted(missing))))
    return names


def settings_labels():
    """Names the manual must use, built from the header instead of pinned text."""
    names = settings_names()
    current = names['currentSettingsName']
    return ['`%s.settings`' % current,               # the properties file
            '%APPDATA%' + '\\' + current + '\\',     # the folder Windows keeps it in
            '`%s.settings`' % names['legacySettingsName'],
            '`%s`' % names['devBuildSettingsFileName']]


def labels_for(name):
    labels = list(SHIPPED_LABELS.get(name, [])) + list(HISTORICAL_LABELS.get(name, []))
    if name == MANUAL:
        labels += settings_labels()
    return labels


# The Windows installer, the portable Windows package, the macOS package and the
# CI checks that verify them must ship the same docs. They are written in
# different languages, so a change to one can silently leave the others behind:
# this reads each list and compares the sets.
INSTALLER = 'installer/windows/IDWVoiceMIDIStudio.iss'
WINDOWS_SCRIPT = 'scripts/build-windows.ps1'
MACOS_SCRIPT = 'installer/macos/package.sh'
WORKFLOW = '.github/workflows/build.yml'
# The folder both channels install the user docs into, as the .iss writes it.
INSTALLER_DOCS_DEST = r'{app}\docs'
QUOTED_NAME = re.compile(r"""["']([^"']+)["']""")


def array_docs(text, marker):
    """(line number, quoted names) for each array literal that follows marker.

    The Windows and CI lists are PowerShell arrays and the macOS list is a bash
    one, so all are read the same way. The quotes delimit the names, either
    quote style, so a list that moved or was rewritten shows up as zero arrays
    or as the names it actually holds instead of as an empty list. An entry left
    unquoted is not read by this parser, so it is rejected loudly rather than
    disappearing from the comparison: a doc named only without quotes would
    otherwise ship with nothing checking it.
    """
    arrays = []
    start = text.find(marker)
    while start != -1:
        end = text.find(')', start)
        line = text.count('\n', 0, start) + 1
        if end == -1:
            raise AssertionError('%r at line %d is never closed by ")"; read %r'
                                 % (marker, line, text[start:start + 160]))
        body = text[start + len(marker):end]
        unquoted = re.sub(r'[\s,;]', '', QUOTED_NAME.sub('', body))
        if unquoted:
            raise AssertionError('%r at line %d has an entry this check cannot read because it is '
                                 'not quoted: %r; quote every name in the list so none of them '
                                 'is invisible to the doc-set comparison'
                                 % (marker, line, unquoted))
        arrays.append((line, QUOTED_NAME.findall(body)))
        start = text.find(marker, end)
    return arrays


def docs_dest(path):
    """A docs folder name as Windows resolves it: case and a trailing backslash
    do not make a different folder, so {app}\\Docs\\ is still {app}\\docs."""
    return path.lower().rstrip('\\')


def installer_docs():
    """Doc file names the Windows installer puts in its docs folder."""
    names = set()
    parsed = []
    for line in (ROOT / INSTALLER).read_text(encoding='utf-8').splitlines():
        # Source: "..\..\docs\USER_MANUAL.md"; DestDir: "{app}\docs"; Flags: ignoreversion
        fields = [field.strip() for field in line.split(';')]
        if not fields[0].lower().startswith('source:'):
            continue
        source = fields[0].split(':', 1)[1].strip().strip('"')
        dests = [field.split(':', 1)[1].strip().strip('"')
                 for field in fields[1:] if field.lower().startswith('destdir:')]
        parsed.append((source, dests))
        if [docs_dest(dest) for dest in dests] != [docs_dest(INSTALLER_DOCS_DEST)]:
            continue
        parts = source.replace('\\', '/').split('/')
        if len(parts) < 2 or parts[-2] != 'docs':
            continue
        names.add(parts[-1])
    if not names:
        raise AssertionError('%s has no [Files] entry landing in %s; the source and destination of '
                             'every Source line it does have: %r'
                             % (INSTALLER, INSTALLER_DOCS_DEST, parsed))
    return names


def portable_docs():
    """Doc file names build-windows.ps1 copies into the portable Windows zip."""
    arrays = array_docs((ROOT / WINDOWS_SCRIPT).read_text(encoding='utf-8'), '$docs = @(')
    if len(arrays) != 1:
        raise AssertionError('%s must have exactly one $docs = @(...) list, found %d'
                             % (WINDOWS_SCRIPT, len(arrays)))
    return set(arrays[0][1])


def macos_docs():
    """Doc file names installer/macos/package.sh installs and puts in the DMG."""
    arrays = array_docs((ROOT / MACOS_SCRIPT).read_text(encoding='utf-8'), 'DOCS=(')
    if len(arrays) != 1:
        raise AssertionError('%s must have exactly one DOCS=(...) list, found %d'
                             % (MACOS_SCRIPT, len(arrays)))
    if not arrays[0][1]:
        raise AssertionError('%s has an empty DOCS=(...) list' % MACOS_SCRIPT)
    return {name.replace('${SHORT_VERSION}', SHORT).replace('$SHORT_VERSION', SHORT)
            for name in arrays[0][1]}


def workflow_docs():
    """(line number, doc names) for each expected-docs list the CI checks compare with.

    The Windows checks are PowerShell and the macOS check is bash, so both
    spellings are read, each with the version variable the workflow expands.
    """
    text = (ROOT / WORKFLOW).read_text(encoding='utf-8')
    arrays = array_docs(text, '$expectedDocs = @(') + array_docs(text, 'EXPECTED_DOCS=(')
    if not arrays:
        raise AssertionError('%s has no $expectedDocs = @(...) or EXPECTED_DOCS=(...) list' % WORKFLOW)
    return [(line, {name.replace('$projectVersion', SHORT).replace('$EXPECTED_SHORT', SHORT)
                    for name in names})
            for line, names in arrays]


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

    def test_manual_settings_names_match_settings_migration(self):
        names = settings_names()
        manual = (ROOT / MANUAL).read_text(encoding='utf-8')
        for label in settings_labels():
            with self.subTest(label=label):
                self.assertIn(label, manual,
                              '%s must use the settings names from %s' % (MANUAL, SETTINGS_HEADER))
        described = set(re.findall(r'IDW Voice MIDI Studio V[0-9.]+\.settings', manual))
        expected = {names['currentSettingsName'] + '.settings',
                    names['legacySettingsName'] + '.settings',
                    names['devBuildSettingsFileName']}
        self.assertEqual(described, expected,
                         '%s describes settings file names that %s does not use' % (MANUAL, SETTINGS_HEADER))

    def test_no_unlisted_version_labels_in_shipped_files(self):
        problems = []
        for name, text in shipped_files():
            blanked = blank_comments(text, os.path.splitext(name)[1])
            allowed = []
            for label in labels_for(name):
                start = blanked.find(label)
                while start != -1:
                    allowed.append((start, start + len(label)))
                    start = blanked.find(label, start + 1)
            for match in VERSION_TOKEN.finditer(blanked):
                if any(start <= match.start() < end for start, end in allowed):
                    continue
                line = text.count('\n', 0, match.start()) + 1
                problems.append('%s:%d  %s' % (name, line, text.splitlines()[line - 1].strip()[:110]))
        self.assertEqual(problems, [],
                         'Version labels in shipped files that SHIPPED_LABELS does not list:\n'
                         + '\n'.join(problems))

    def test_user_docs_match_across_installer_portable_macos_and_ci(self):
        # Four places name the docs a user receives: the Windows installer, the
        # portable zip script, the macOS package script, and the workflow checks
        # that verify the downloads from the inside. One of them falling behind is
        # how internal review notes reach a download, or a doc goes missing from
        # one platform while the others still ship it.
        channels = [('the installer (%s)' % INSTALLER, installer_docs()),
                    ('the portable zip (%s)' % WINDOWS_SCRIPT, portable_docs()),
                    ('the macOS package (%s)' % MACOS_SCRIPT, macos_docs())]
        channels += [('the CI check at %s:%d' % (WORKFLOW, line), docs)
                     for line, docs in workflow_docs()]
        reference_name, reference = channels[0]
        for name, docs in channels[1:]:
            self.assertEqual(
                docs, reference,
                '%s ships %s but %s ships %s; every channel must ship the same docs'
                % (name, sorted(docs), reference_name, sorted(reference)))

    def test_excluded_paths_still_exist(self):
        # A renamed or deleted doc leaves a stale entry that exempts nothing, and
        # its old version names quietly rejoin the sweep. Keep the list honest.
        missing = [entry for entry in EXCLUDED_PATHS if not (ROOT / entry).exists()]
        self.assertEqual(missing, [],
                         'EXCLUDED_PATHS entries that no longer exist, so they exclude nothing:\n'
                         + '\n'.join(missing))


if __name__ == '__main__':
    unittest.main()
