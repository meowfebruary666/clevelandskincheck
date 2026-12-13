"""Build an unsigned iPhone archive with Xcode or LLVM 19."""
from pathlib import Path
import platform
import plistlib
import subprocess
import shutil
import zipfile

def run(*args):
    subprocess.run(args, check=True)

run('python3', 'packaging/bundle.py')
root = Path('build/ios')
app = root/'Payload/SkinCheck.app'
app.mkdir(parents=True, exist_ok=True)
binary = app/'SkinCheck'
source = 'packaging/ios/main.m'
if platform.system() == 'Darwin':
    run('xcrun', '--sdk','iphoneos','clang','-arch','arm64','-miphoneos-version-min=16.0',
        '-Os','-fobjc-arc',source,'-framework','Foundation','-framework','UIKit',
        '-framework','WebKit','-o',binary)
else:
    # Darwin link interfaces only. The device provides the system libraries.
    libraries = {
        '/usr/lib/libSystem.B.dylib':['dyld_stub_binder'],
        '/usr/lib/libobjc.A.dylib':['__objc_empty_cache','_objc_alloc','_objc_alloc_init',
            '_objc_autoreleasePoolPop','_objc_autoreleasePoolPush','_objc_msgSend',
            '_objc_release','_objc_retain','_objc_retainAutoreleasedReturnValue','_objc_storeStrong',
            '_objc_unsafeClaimAutoreleasedReturnValue','_OBJC_CLASS_$_NSObject',
            '_OBJC_METACLASS_$_NSObject'],
        'Foundation':['_OBJC_CLASS_$_NSBundle'],
        'CoreFoundation':['___CFConstantStringClassReference'],
        'UIKit':['_UIApplicationMain','_OBJC_CLASS_$_UIViewController',
                 '_OBJC_CLASS_$_UIWindow'],
        'WebKit':['_OBJC_CLASS_$_WKWebView','_OBJC_CLASS_$_WKWebViewConfiguration']
    }
    stubs = []
    for name,symbols in libraries.items():
        path = name if name.startswith('/') else f'/System/Library/Frameworks/{name}.framework/{name}'
        stub = root/(Path(name).name+'.tbd')
        stub.write_text(f"""--- !tapi-tbd
tbd-version: 4
targets: [ arm64-ios ]
install-name: '{path}'
exports:
  - targets: [ arm64-ios ]
    symbols: [ {', '.join(symbols)} ]
...
""")
        stubs.append(stub)
    run('clang-19','-target','arm64-apple-ios16.0','-Os','-fobjc-arc','-c',source,'-o',root/'main.o')
    run('ld64.lld-19','-arch','arm64','-platform_version','ios','16.0','17.0',
        '-no_adhoc_codesign','-o',binary,root/'main.o',*stubs)
binary.chmod(0o755)
for size,scale in [(120,2),(180,3)]:
    icon = app/f'Icon60@{scale}x.png'
    if platform.system() == 'Darwin':
        run('sips', '-z', str(size), str(size), 'packaging/icon.png','--out',icon)
    else:
        run('convert','packaging/icon.png','-resize',str(size),icon)
info = dict(CFBundleName='skin check', CFBundleDisplayName='skin check',
    CFBundleExecutable='SkinCheck',CFBundleIdentifier='app.skincheck.tracker',
    CFBundleShortVersionString='1.0.1',CFBundleVersion='2',CFBundlePackageType='APPL',
    CFBundleInfoDictionaryVersion='6.0',CFBundleDevelopmentRegion='en',LSRequiresIPhoneOS=True,
    UIDeviceFamily=[1],MinimumOSVersion='16.0',UILaunchScreen={},UIUserInterfaceStyle='Dark',
    UIApplicationSceneManifest={
        'UIApplicationSupportsMultipleScenes': False,
        'UISceneConfigurations': {
            'UIWindowSceneSessionRoleApplication': [{
                'UISceneConfigurationName':'main',
                'UISceneClassName':'UIWindowScene',
                'UISceneDelegateClassName':'ShopSceneDelegate'
            }]
        }
    },
    CFBundleSupportedPlatforms=['iPhoneOS'], UIRequiredDeviceCapabilities=['arm64'],
    CFBundleIcons={'CFBundlePrimaryIcon':{'CFBundleIconFiles':['Icon60']}})
(app/'Info.plist').write_bytes(plistlib.dumps(info))
for name in ['index.html','OFL.txt']:
    shutil.copyfile(Path('build/web')/name,app/name)
with zipfile.ZipFile('dist/skin-check-unsigned.ipa','w',zipfile.ZIP_DEFLATED) as archive:
    for file in app.iterdir():
        archive.write(file,file.relative_to(root))
