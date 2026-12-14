[app]
title = main
package.name = amain
package.domain = com.webapp
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt,ttf,otf,wav,mp3,ogg,gif,webp,xml,csv
source.exclude_dirs = .git,.github,bin,.buildozer,__pycache__,venv,.venv
version = 1.0
requirements = python3,kivy,requests,urllib3,chardet,idna,certifi
orientation = all
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.numeric_version = __VC__
android.release_artifact = apk
icon.filename = %(source.dir)s/_app_icon.png

[buildozer]
log_level = 2
warn_on_root = 1
