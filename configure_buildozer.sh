#!/bin/bash
set -e

# Chemen Android SDK/NDK yo
ANDROID_HOME=$HOME/Android
SDK_PATH=$ANDROID_HOME/cmdline-tools
NDK_PATH=$ANDROID_HOME/ndk/android-ndk-r21e

# Verifye si buildozer.spec egziste
if [ ! -f buildozer.spec ]; then
  echo "❌ Fichye buildozer.spec pa jwenn nan dosye sa."
  exit 1
fi

echo "⚙️ Ap modifye buildozer.spec ak SDK/NDK chemen yo..."

# Mete SDK/NDK nan buildozer.spec
sed -i "s|^#* *android.sdk_path =.*|android.sdk_path = $SDK_PATH|" buildozer.spec
sed -i "s|^#* *android.ndk_path =.*|android.ndk_path = $NDK_PATH|" buildozer.spec
sed -i "s|^#* *android.ndk_version =.*|android.ndk_version = 21e|" buildozer.spec
sed -i "s|^#* *android.api =.*|android.api = 31|" buildozer.spec
sed -i "s|^#* *android.minapi =.*|android.minapi = 21|" buildozer.spec

echo "✅ buildozer.spec mete ajou!"
