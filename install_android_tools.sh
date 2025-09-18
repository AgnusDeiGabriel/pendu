#!/bin/bash
set -e

# Kreye dosye Android lan
ANDROID_HOME=$HOME/Android
mkdir -p $ANDROID_HOME
cd $ANDROID_HOME

echo "📥 Telechaje Android SDK command line tools..."
wget -q https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip -O cmdline-tools.zip
mkdir -p cmdline-tools
unzip -o cmdline-tools.zip -d cmdline-tools
rm cmdline-tools.zip

echo "📥 Telechaje Android NDK r21e..."
wget -q https://dl.google.com/android/repository/android-ndk-r21e-linux-x86_64.zip -O android-ndk-r21e.zip
mkdir -p ndk
unzip -o android-ndk-r21e.zip -d ndk
rm android-ndk-r21e.zip

# Mete SDK path nan anviwònman
export ANDROID_HOME=$ANDROID_HOME
export PATH=$ANDROID_HOME/cmdline-tools/bin:$PATH

echo "📦 Enstale platform-tools + build-tools + platforms..."
yes | $ANDROID_HOME/cmdline-tools/bin/sdkmanager \
    "platform-tools" \
    "platforms;android-31" \
    "build-tools;31.0.0"

echo "✅ Tout bagay fini!"
echo "SDK: $ANDROID_HOME/cmdline-tools"
echo "NDK: $ANDROID_HOME/ndk/android-ndk-r21e"
