Unicode True
RequestExecutionLevel user
Name "skin check"
OutFile "../../dist/skin-check-setup.exe"
InstallDir "$LOCALAPPDATA\Programs\SkinCheck"
Icon "../../build/icon.ico"
UninstallIcon "../../build/icon.ico"
SetCompressor /SOLID lzma
!define UninstallKey "Software\Microsoft\Windows\CurrentVersion\Uninstall\SkinCheck"
Page instfiles
UninstPage uninstConfirm
UninstPage instfiles
Section
  SetOutPath "$INSTDIR"
  File "../../build/web/index.html"
  File "../../build/web/OFL.txt"
  File "../../build/icon.ico"
  WriteUninstaller "$INSTDIR\uninstall.exe"
  IfFileExists "$PROGRAMFILES32\Microsoft\Edge\Application\msedge.exe" edge browser
  edge:
    CreateShortCut "$SMPROGRAMS\skin check.lnk" "$PROGRAMFILES32\Microsoft\Edge\Application\msedge.exe" '--app="file:///$INSTDIR\index.html"' "$INSTDIR\icon.ico"
    Goto registered
  browser:
    CreateShortCut "$SMPROGRAMS\skin check.lnk" "$INSTDIR\index.html" "" "$INSTDIR\icon.ico"
  registered:
  WriteRegStr HKCU "${UninstallKey}" "DisplayName" "skin check"
  WriteRegStr HKCU "${UninstallKey}" "DisplayVersion" "1.0.0"
  WriteRegStr HKCU "${UninstallKey}" "DisplayIcon" "$INSTDIR\icon.ico"
  WriteRegStr HKCU "${UninstallKey}" "UninstallString" '"$INSTDIR\uninstall.exe"'
  WriteRegDWORD HKCU "${UninstallKey}" "NoModify" 1
  WriteRegDWORD HKCU "${UninstallKey}" "NoRepair" 1
SectionEnd
Section "Uninstall"
  Delete "$SMPROGRAMS\skin check.lnk"
  Delete "$INSTDIR\index.html"
  Delete "$INSTDIR\OFL.txt"
  Delete "$INSTDIR\icon.ico"
  Delete "$INSTDIR\uninstall.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "${UninstallKey}"
SectionEnd
