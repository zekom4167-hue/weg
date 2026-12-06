#!/bin/bash
# build.sh <version> <versionCode>  -> apk/Weg-<version>.apk (signed with weg.jks)
set -e
V="$1"; VC="$2"
BT=/home/sandbox/android-sdk2/build-tools/34.0.0
AJ=/home/sandbox/android-sdk2/platforms/android-34/android.jar
KS=/home/sandbox/.weg-signing
export JAVA_HOME=/home/sandbox/jdk17
export PATH=$JAVA_HOME/bin:$PATH
cd /downloads/weg/apk
cp ../index.html assets/index.html
sed -i "s/android:versionCode=\"[0-9]*\"/android:versionCode=\"$VC\"/" AndroidManifest.xml
sed -i "s/android:versionName=\"[0-9.]*\"/android:versionName=\"$V\"/" AndroidManifest.xml
rm -f base.apk aligned.apk unsigned.apk
"$BT/aapt" package -f -M AndroidManifest.xml -S res -A assets -I "$AJ" -F base.apk
(cd dex && "$BT/aapt" add ../base.apk classes.dex >/dev/null)
"$BT/zipalign" -f 4 base.apk aligned.apk
"$BT/apksigner" sign --ks "$KS/weg.jks" --ks-pass "file:$KS/pw" --out "Weg-$V.apk" aligned.apk
"$BT/apksigner" verify --print-certs "Weg-$V.apk" | head -4
ls -l "Weg-$V.apk"
