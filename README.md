# DeckTouch 2.0.2

[설치 ZIP · Download ZIP](https://github.com/otrivert/DeckTouch/releases/download/v2.0.2/DeckTouch-2.0.2.zip) · [릴리스 · Releases](https://github.com/otrivert/DeckTouch/releases) · [소스 및 테스트 · Source and tests](https://github.com/otrivert/DeckTouch/releases/download/v2.0.2/DeckTouch-2.0.2-source.zip)

> v2.0.2은 모의 검사를 통과했으며 Steam Deck 실기 확인은 진행 전입니다.  
> v2.0.2 passed offline tests. Testing on a physical Steam Deck is pending.

## 왜 만들었나요? · Why DeckTouch?

스트리밍 중 지도나 인벤토리를 닫을 때 손을 뗀 뒤에도 터치가 남거나, 패드를 건드리면 조준이 함께 움직이는 문제를 줄이기 위해 만들었습니다.

DeckTouch was built to reduce lingering touches after leaving a map or inventory and to keep trackpad input from moving your aim unintentionally.


Moonlight V+용 비공식 Decky 플러그인입니다. 게임이 자이로를 지원하지 않아도 Steam Input으로 조준하면서 덱의 트랙패드를 DualSense 터치패드로 쓸 수 있습니다. 원본 AppImage 수정이나 Windows 보조 프로그램이 필요 없습니다.

This unofficial Moonlight V+ Decky plugin pairs Steam Input aiming in games without gyro support with DualSense touchpad controls. No AppImage changes or Windows helper needed.

## 호환성 · Compatibility

- Steam Deck OLED 내장 컨트롤러 · Built-in controller (28de:1205)
- SteamOS x86-64 · Decky Loader · Python 3
- [Moonlight V+](https://github.com/Weicoz/moonlight-qt-plus) Linux AppImage (SDL2 / SDL2-compat)
- 네이티브 모션과 터치는 호스트의 DualSense 에뮬레이션 및 게임 지원이 필요합니다.  
  Native motion and touch require DualSense emulation on the host and support in the game.

## 기존 사용자 · Switching from Moonlight-DeckTouch

Moonlight를 종료하고 프로필을 백업한 뒤, Steam 실행 옵션을 원래대로 복원하고 Moonlight-DeckTouch를 제거한 다음 아래 순서대로 DeckTouch를 설치하고 실행 옵션을 다시 적용하세요.

Quit Moonlight, back up your profiles, restore the original Steam launch options, uninstall Moonlight-DeckTouch, then install DeckTouch and reapply the launch options as described below.

## 설치 · Installation

1. Moonlight를 완전히 종료하고 기존 Steam 실행 옵션을 복사해 두세요. 업데이트 전에는 **프로필 관리 → 백업 및 복원**에서 프로필을 내보내고 이전 ZIP도 보관하세요.  
   Quit Moonlight and save your Steam launch options. Before upgrading, export profiles under **Profiles → Backup & Restore** and keep the previous ZIP.
2. Decky Loader 개발자 메뉴에서 위 설치 ZIP을 압축 그대로 선택하세요.  
   In Decky Loader’s developer menu, install the ZIP above without extracting it.
3. 원본 AppImage에 실행 권한을 주고 Steam에 비 Steam 게임으로 추가하세요. Proton 강제 사용은 끄세요.  
   Make the original AppImage executable, add it to Steam as a non-Steam game and disable forced Proton compatibility.

## 실행 옵션 · Launch options

**… → Decky → DeckTouch → 관리 → 실행 옵션**에서 원본 AppImage 항목과 모드를 고르고 **적용** 후 Steam 저장 확인을 기다리세요. 수동 설정은 Steam 속성에 아래 한 줄을 붙여넣고 별도 인수를 유지하세요.

In **… → Decky → DeckTouch → Maintenance → Launch options**, select the original AppImage and mode. Press **Apply** and wait for Steam confirmation. For manual setup, paste one command into Steam Properties and keep custom arguments.

**단독 · Standalone**
```bash
python3 -I "$HOME/homebrew/plugins/DeckTouch/bin/run.py" %command%
```

**MAKO 병용 · With MAKO** (별도 설치 및 실행 권한 필요 · Requires a separate, executable mako-run)
```bash
/home/deck/.local/bin/mako-run python3 -I "$HOME/homebrew/plugins/DeckTouch/bin/run.py" %command%
```

**고급 설정 → DeckTouch 사용**을 켜고 Steam에서 Moonlight를 실행하세요.  
Turn on **Advanced → Enable DeckTouch** and launch Moonlight from Steam.

## 기능과 예시 · Features and examples

홈에서 자이로와 트랙패드 패스스루를 각각 선택하세요. 켜면 DeckTouch가 직접 읽고 끄면 Steam Input을 우선합니다.  
On Home, set each passthrough to ON for direct input or OFF to prioritize Steam Input.

| 자이로 · Gyro | 패드 · Pads | 사용 예시 · Example |
|---|---|---|
| ON | ON | 게임 자이로 조준과 DualSense 터치 · In-game gyro aim and DualSense touch |
| OFF | ON | Steam 자이로를 오른쪽 스틱에 할당 · Map gyro to right stick in Steam |
| ON | OFF | 게임 자이로와 Steam 패드 배치 · Native gyro with Steam trackpad bindings |
| OFF | OFF | Steam Input 게임패드 배치 활성화 · Enable a Steam Input gamepad layout |

프로필 2는 두 패드를 터치패드 좌우로 나눕니다. 프로필 3은 왼쪽 스크롤, 오른쪽 마우스입니다. **매크로**에서 R4에 즉시 발동과 A 자동 두 번을 지정하면 한 번 눌러 A가 두 번 입력됩니다.  
Profile 2 splits touch across both pads. Profile 3 scrolls on the left and moves the pointer on the right. Under **Macros**, set R4 to trigger immediately and send A twice per press.

### 입력 설정 · Input mapping

- 후면 버튼·스틱·트랙패드의 43개 입력에 누르기, 길게 누르기, 두 번 누르기를 지정하세요. 반복, 토글, 동시 출력, 최대 8단계 순차 입력을 지원합니다. 수동 프로필은 최대 24개입니다.  
  Map 43 rear button, stick and trackpad inputs to a press, long press or double press. Choose repeat, toggle, simultaneous output or sequences of up to eight steps. Save up to 24 manual profiles.
- **예시** — 매크로 → 왼쪽 패드 → 원형 → 8번 ↖에서 누르기, 1초 유지, ←를 고르세요. 유지 시간을 1250ms로 바꾸면 짧게 터치해도 왼쪽 방향키가 1.25초간 눌립니다.  
  **Example** — Under Macros, set the left pad to Radial and choose sector 8 ↖. Select Press, Hold 1 s and D-pad Left. Change Duration to 1250 ms to hold Left for 1.25 seconds with a tap.

## 복구와 한계 · Recovery and limits

입력이 없으면 스트리밍 중 **입력 진단**을 확인하세요. 경로가 바뀌거나 DeckTouch를 끄면 Moonlight를 완전히 종료한 뒤 다시 실행하세요. 제거 전에는 Steam 실행 옵션을 복원하세요. 롤백은 이전 ZIP을 재설치하고 백업을 가져오세요.  
If input fails, check **Diagnostics** midstream. Restart Moonlight after switching routes or disabling DeckTouch. Restore Steam launch options before uninstalling. To roll back, reinstall the previous ZIP and import your backup.

게임별 자동 전환과 레이어는 없습니다. 햅틱은 Steam Input 설정을 따릅니다. Flatpak, SDL3 직접 사용 및 정적 링크 빌드는 호환을 보장하지 않습니다.  
No per-game auto-switching or layers. Steam Input controls pad haptics. Flatpak, native SDL3 and statically linked builds may be incompatible.

현재 버전의 소스와 빌드 방법은 상단의 소스 및 테스트 ZIP에 있습니다. 저장소 루트의 이전 설치 스크립트는 사용하지 마세요.  
Use the linked source and tests ZIP for the current build. Skip the legacy installation scripts in the repository root.
