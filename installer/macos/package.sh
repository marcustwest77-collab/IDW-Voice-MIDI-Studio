#!/usr/bin/env bash
set -euo pipefail

BUILD_ROOT="${1:-build/IDWVoiceMIDIStudio_artefacts/Release}"
OUT_DIR="${2:-release/Installer}"
VERSION="9.2.0"
SHORT_VERSION="${VERSION%.*}"
# The three docs a user reads, the same set the Windows packages ship. The Audio
# Lab notes are version-named, so this list follows VERSION above.
DOCS=('USER_MANUAL.md' 'FL_STUDIO_SETUP.md' "V${SHORT_VERSION}-AUDIO-LAB.md")
PKG_NAME="IDW-Voice-MIDI-Studio-Setup-macOS-arm64.pkg"
DMG_NAME="IDW-Voice-MIDI-Studio-macOS-arm64.dmg"

rm -rf release/pkgroot release/dmgroot
mkdir -p \
  release/pkgroot/Applications \
  release/pkgroot/Library/Audio/Plug-Ins/VST3 \
  release/pkgroot/Library/Audio/Plug-Ins/Components \
  "release/pkgroot/Library/Application Support/IDW Voice MIDI Studio" \
  release/dmgroot \
  "$OUT_DIR"

cp -R "$BUILD_ROOT/Standalone/IDW Voice MIDI Studio.app" release/pkgroot/Applications/
cp -R "$BUILD_ROOT/VST3/IDW Voice MIDI Studio.vst3" release/pkgroot/Library/Audio/Plug-Ins/VST3/
cp -R "$BUILD_ROOT/AU/IDW Voice MIDI Studio.component" release/pkgroot/Library/Audio/Plug-Ins/Components/
for doc in "${DOCS[@]}"; do
  cp "docs/$doc" "release/pkgroot/Library/Application Support/IDW Voice MIDI Studio/$doc"
done

pkgbuild \
  --root release/pkgroot \
  --identifier com.idwent.idwvoicemidistudio.pkg \
  --version "$VERSION" \
  --install-location / \
  "$OUT_DIR/$PKG_NAME"

cp "$OUT_DIR/$PKG_NAME" release/dmgroot/
for doc in "${DOCS[@]}"; do
  cp "docs/$doc" release/dmgroot/
done
cat > release/dmgroot/README.txt <<EOF
IDW Voice MIDI Studio V$SHORT_VERSION

This installer places:
- Standalone app in /Applications
- VST3 in /Library/Audio/Plug-Ins/VST3
- Audio Unit in /Library/Audio/Plug-Ins/Components
- User manuals in /Library/Application Support/IDW Voice MIDI Studio

The plugin also includes a built-in HELP / QUICK START guide and factory preset bank.

This CI-generated package is unsigned until Developer ID certificates and notarization credentials are configured.
EOF

hdiutil create \
  -volname "IDW Voice MIDI Studio" \
  -srcfolder release/dmgroot \
  -ov \
  -format UDZO \
  "$OUT_DIR/$DMG_NAME"

# pkgutil reports an unsigned package as a failure ("Status: no signature", exit 1),
# so the status is classified instead of discarded: a verifying signature is
# reported, the intentionally unsigned CI package is reported as unsigned, and
# anything else - a revoked or expired certificate, a damaged signature, a
# package pkgutil cannot read - fails the run.
signature_status=0
signature_report="$(pkgutil --check-signature "$OUT_DIR/$PKG_NAME" 2>&1)" || signature_status=$?
printf '%s\n' "$signature_report"
if [ "$signature_status" -eq 0 ]; then
  echo "$PKG_NAME is signed and its signature verifies."
elif [ "$signature_status" -eq 1 ] && printf '%s' "$signature_report" | grep -q 'Status: no signature'; then
  echo "$PKG_NAME is unsigned, as this CI package is until a Developer ID certificate is configured."
else
  echo "pkgutil --check-signature failed for $PKG_NAME (exit $signature_status):" >&2
  printf '%s\n' "$signature_report" >&2
  exit 1
fi

hdiutil verify "$OUT_DIR/$DMG_NAME"
