#!/bin/bash
# apk_build.sh <version> <versionCode>
# يبني APK Weg ويوقّعه بمفتاح Weg من الخزنة. لو الأدوات مش موجودة بينزّلها تاني.
set -e
V="${1:-6.5}"; VC="${2:-56}"
ROOT=/downloads/weg
SDK=/downloads/andsdk
BT=$SDK/android-14
AJ=$SDK/platforms/android-34/android.jar
KS=/home/sandbox/.weg-signing

mkdir -p $SDK
if [ ! -x "$SDK/jdk-17.0.21.1+2/bin/javac" ]; then
  echo "downloading jdk17..."
  (cd $SDK && curl -sL --max-time 300 -o jdk17.tar.gz "https://api.adoptium.net/v3/binary/latest/17/ga/linux/x64/jdk/hotspot/normal/eclipse" && tar xzf jdk17.tar.gz)
fi
if [ ! -x "$BT/d8" ]; then
  echo "downloading build-tools 34..."
  (cd $SDK && curl -sL --max-time 300 -o bt34.zip "https://dl.google.com/android/repository/build-tools_r34-linux.zip" && unzip -q -o bt34.zip)
fi
if [ ! -f "$AJ" ]; then
  echo "downloading platform 34..."
  (cd $SDK && mkdir -p platforms && curl -sL --max-time 300 -o plat34.zip "https://dl.google.com/android/repository/platform-34-ext7_r03.zip" && cd platforms && unzip -q -o ../plat34.zip)
fi
JAVA_HOME=$SDK/jdk-17.0.21.1+2
export JAVA_HOME

cd $ROOT/src && python3 build.py
cp $ROOT/src/index.html $ROOT/apk/assets/index.html

cd $ROOT/apk
sed -i "s/android:versionCode=\"[0-9]*\"/android:versionCode=\"$VC\"/" AndroidManifest.xml
sed -i "s/android:versionName=\"[0-9.]*\"/android:versionName=\"$V\"/" AndroidManifest.xml
rm -rf build base.apk aligned.apk "Weg-$V.apk"
mkdir -p build/classes build/dex
$JAVA_HOME/bin/javac -encoding UTF-8 -source 8 -target 8 -bootclasspath $AJ -d build/classes src/com/zekom/weg/MainActivity.java
$BT/d8 --lib $AJ --min-api 21 --output build/dex/ build/classes/com/zekom/weg/*.class
cp build/dex/classes.dex .
$BT/aapt package -f -M AndroidManifest.xml -S res -A assets -I $AJ -F base.apk
$BT/aapt add base.apk classes.dex >/dev/null
$BT/zipalign -f 4 base.apk aligned.apk
if [ -f "$KS/weg.jks" ] && [ -f "$KS/pw" ]; then
  $BT/apksigner sign --ks "$KS/weg.jks" --ks-pass "file:$KS/pw" --out "Weg-$V.apk" aligned.apk
  $BT/apksigner verify --print-certs "Weg-$V.apk" | head -4
  ls -l "Weg-$V.apk"
else
  echo "NO KEY: aligned.apk built but not signed (need $KS/weg.jks + $KS/pw from the vault)"
fi
