[app]
title = Tuxemon
package.name = tuxemon
package.domain = org.tuxemon
version = 0.4.35
source.dir = .
source.include_exts = py,png,jpg,jpeg,webp,bmp,gif,ogg,wav,mp3,flac,ttf,otf,json,yaml,yml,tmx,tsx,xml,txt,ini,cfg,po,mo,csv,md,dat,atlas,glsl,frag,vert,toml
source.exclude_dirs = .git,.github,tests,docs,buildconfig,scripts,bin,.buildozer
source.exclude_patterns = *.pyc
requirements = python3==3.11.5,hostpython3==3.11.5,sdl2,openssl,libffi,setuptools,pygame-ce==2.5.7,babel,cbor,websockets,pillow,packaging,pyscroll,pytmx==3.32,requests,natsort,pyyaml,prompt_toolkit,pygame-menu-ce==4.5.2,pydantic==2.10.6,pydantic-core==2.27.2
orientation = landscape
fullscreen = 1
android.permissions = INTERNET
android.api = 35
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
