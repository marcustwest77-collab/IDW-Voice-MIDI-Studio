"""Check what a real scripts/package-audio-lab.ps1 run left behind.

The stub step in CI proves package-audio-lab.ps1 passes the right arguments and
paths to a stand-in EXE. This reads the outputs of the real PyInstaller bundle
instead: the report the packaged Audio Lab wrote after running its own self-test,
the windows it captured, and the speech fixture it recognised.
"""
from pathlib import Path
import struct
import sys
import wave

ROOT = Path(__file__).resolve().parents[1]
GATES = (
    'PASS real Basic Pitch inference',
    'PASS packaged MIDI editing',
    'PASS bundled Vosk speech recognition',
    'PASS packaged Tk GUI startup',
)
PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
MIN_BUNDLE_BYTES = 50 * 1024 * 1024
MIN_PREVIEW_BYTES = 10 * 1024
MIN_PREVIEW_SIZE = (400, 200)
MIN_FIXTURE_BYTES = 20 * 1024


def fail(message):
    print('::error::' + message)
    sys.exit(1)


def preview_size(path):
    raw = path.read_bytes()
    if not raw.startswith(PNG_SIGNATURE):
        fail('%s is not a PNG, so the packaged window did not capture anything' % path.name)
    width, height = struct.unpack('>II', raw[16:24])
    if width < MIN_PREVIEW_SIZE[0] or height < MIN_PREVIEW_SIZE[1]:
        fail('%s is only %dx%d, too small to be a packaged window' % (path.name, width, height))
    return width, height


def main():
    exe = ROOT / 'audio-lab-dist' / 'IDW-Audio-Lab' / 'IDW-Audio-Lab.exe'
    if not exe.is_file():
        fail('the real run left no audio-lab-dist/IDW-Audio-Lab/IDW-Audio-Lab.exe')
    bundle_bytes = sum(item.stat().st_size for item in exe.parent.rglob('*') if item.is_file())
    if bundle_bytes < MIN_BUNDLE_BYTES:
        fail('the bundle is only %.1f MiB, so the model and speech dependencies were not '
             'packaged' % (bundle_bytes / 1024 / 1024))

    report = ROOT / 'audio-lab-packaged-test.txt'
    if not report.is_file():
        fail('the packaged EXE wrote no report at audio-lab-packaged-test.txt')
    text = report.read_text(encoding='utf-8', errors='replace')
    print(text)
    if 'Traceback' in text:
        fail('the packaged EXE reported a traceback instead of passing')
    missing = [gate for gate in GATES if gate not in text]
    if missing:
        fail('the report does not name %s, so the real bundle did not run %s'
             % (', '.join(missing), 'that check' if len(missing) == 1 else 'those checks'))

    previews = []
    for pattern in ('IDW-V*-Take-Editor.png', 'IDW-V*-Lyrics.png'):
        found = sorted(ROOT.glob(pattern))
        if len(found) != 1:
            fail('the packaged EXE left %d %s files instead of one' % (len(found), pattern))
        if found[0].stat().st_size < MIN_PREVIEW_BYTES:
            fail('%s is only %d bytes, so the packaged window was not rendered'
                 % (found[0].name, found[0].stat().st_size))
        previews.append((found[0].name, preview_size(found[0])))

    fixture = ROOT / 'speech-test.wav'
    if not fixture.is_file() or fixture.stat().st_size < MIN_FIXTURE_BYTES:
        fail('the official speech fixture is missing or truncated at speech-test.wav')
    with wave.open(str(fixture), 'rb') as wav:
        channels, width, frames = wav.getnchannels(), wav.getsampwidth(), wav.getnframes()
    if channels != 1 or width != 2 or frames <= 0:
        fail('speech-test.wav is %d channel(s), %d byte(s) per sample and %d frames'
             % (channels, width, frames))

    drawn = ' and '.join('%s (%dx%d)' % (name, size[0], size[1]) for name, size in previews)
    print('The real Audio Lab bundle (%.0f MiB) ran its packaged self-test: the report names '
          'the model, MIDI, speech and GUI gates, and the EXE wrote %s'
          % (bundle_bytes / 1024 / 1024, drawn))


if __name__ == '__main__':
    main()
