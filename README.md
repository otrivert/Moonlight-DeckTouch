# Deck Moonlight Touch

Steam Deck OLED 내장 컨트롤러를 Moonlight V+에서 사용하기 위한 비공식 Linux x86-64 패치입니다. Windows Foundation-Sunshine의 가상 DualSense에서 손을 떼도 좌상단 입력이 남는 현상을 완화합니다. STALKER 2 지도와 인벤토리에서 확인했습니다. 호스트 버그의 원인은 확정되지 않았습니다.

## 지원 범위

- Steam Deck OLED 내장 패드 28de:1205, SDL 3.4.18, Moonlight V+ 6.6.1 x86_64의 아래 빌드만 지원합니다.
- 원본 AppImage SHA-256은 `0519d5899a6c91bf041c6c280f639e06708c8d45573f01ff19e76390603b0ad9`입니다. 같은 버전명이라도 해시가 다르면 설치를 중단합니다. 검사를 건너뛰지 마세요.
- 네이티브 자이로와 기존 버튼을 유지합니다. L4=L3, R4=X, L5=Y, R5=A입니다. 버튼 이름은 SDL 기준입니다.
- 왼쪽 패드는 꾹 누르면 8방향 십자패드로 작동합니다. 오른쪽은 단일 터치패드로 터치와 드래그, 압력 클릭을 지원합니다. View는 Create입니다.
- 호스트에서 DualSense 및 Passthrough를 선택하세요. MAKO는 선택 사항입니다.

## 설치

1. [Moonlight V+ 프로젝트](https://github.com/Weicoz/moonlight-qt-plus)에서 받은 신뢰할 수 있는 원본 AppImage의 실행 권한을 켭니다. 이 저장소에는 원본 앱이나 수정 바이너리가 없습니다.
2. 이 저장소를 홈 폴더에 풀고 해당 폴더에서 Konsole을 엽니다. Bash, Python 3, GNU binutils와 coreutils가 필요합니다. 관리자 권한은 사용하지 않습니다.
3. 아래 명령으로 설치합니다. 파일 위치가 다르면 두 번째 인수를 바꾸세요.

```bash
bash install.sh "$HOME/Downloads/Moonlight-VPlus-6.6.1-x86_64.AppImage"
./play.sh
```

4. Steam에 비 Steam 게임으로 이 폴더의 `play.sh`를 추가합니다. 실행 옵션은 비우고 Proton 강제 사용은 끕니다. 내장 컨트롤러가 보이지 않으면 이 항목의 Steam Input을 비활성화합니다. MAKO가 이미 설치된 경우에만 실행 옵션에 `/home/deck/.local/bin/mako-run %command%`를 넣습니다. 계정 경로는 환경에 맞게 바꾸세요.
5. 설정은 이 폴더의 private 아래에 따로 저장하므로 호스트 페어링이 필요할 수 있습니다. 스트리밍을 새로 시작하고 Windows Steam 컨트롤러 테스트에서 첫 터치 전, 드래그 도중, 손을 뗀 후를 비교해 보세요.

## 작동 방식과 복구

설치 시 원본을 runtime 아래에 추출하고 별도 SDL 및 Moonlight 사본에 x86-64 명령을 추가합니다. 오른쪽 클릭과 왼쪽 방향 입력은 압력 5000에서 시작하고 3000 미만에서 해제합니다. 내장 패드 연결·재연결 및 오른쪽 터치 종료 때 두 접촉점에 UP을 요청합니다. 터치 종료 시 마지막 좌표를 보존합니다. 동시 멀티터치용 패치가 아닙니다.

기존 Steam 항목과 원본 AppImage로 돌아가면 패치가 적용되지 않습니다. 이 배포판은 설치한 버전만 실행합니다. 업데이트는 새 빌드용 패치가 필요합니다. 설치된 폴더는 페어링 정보를 포함할 수 있으므로 공유하지 마세요. 배포에는 깨끗한 소스만 사용하세요.

## 개발자 검증

설치 후 저장소 루트에서 실행합니다. 메모리에 로컬 기계어를 실행하고 가상 컨트롤러 및 모의 패킷 큐로 검사합니다. 실제 호스트 수신과 게임 동작은 별도 확인이 필요합니다.

```bash
cd runtime
python3 -I ../verify-release.py
SDL_JOYSTICK_HIDAPI=0 LD_LIBRARY_PATH="$PWD/dpadlib" python3 -I ../verify-dpad.py
```

참고 프로젝트는 [SDL Steam Deck 드라이버](https://github.com/libsdl-org/SDL/blob/release-3.4.18/src/joystick/hidapi/SDL_hidapi_steamdeck.c), [Moonlight V+](https://github.com/Weicoz/moonlight-qt-plus), [Foundation-Sunshine](https://github.com/AlkaidLab/foundation-sunshine)입니다. 각 프로젝트의 라이선스는 해당 저장소에서 확인하세요. 공식 배포판이 아니며 하드웨어와 빌드에 따라 동작이 다를 수 있습니다.
