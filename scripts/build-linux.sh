#!/bin/bash
set -e
JUCE_PATH="${1:-}"
if [ -n "$JUCE_PATH" ]; then
  CMAKE_JUCE_ARG="-DIDW_JUCE_PATH=$JUCE_PATH"
elif [ -f ThirdParty/JUCE/CMakeLists.txt ]; then
  CMAKE_JUCE_ARG=""
else
  echo "No local ThirdParty/JUCE checkout found; CMake will fetch JUCE 9.0.2 automatically (requires internet access)."
  CMAKE_JUCE_ARG=""
fi
# include(CTest) already defaults BUILD_TESTING to ON, but it is passed here so a
# reused build-linux cache cannot leave the suite this script exists to run unbuilt.
cmake -S . -B build-linux -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=ON $CMAKE_JUCE_ARG
# No --target: the default target builds the five test programs along with the
# plugin, so ctest always has the executables it registers.
cmake --build build-linux --config Release --parallel 2
ctest --test-dir build-linux -C Release --output-on-failure
