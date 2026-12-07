---
name: equipment-overview
description: Locate equipment domain concepts, relationships, operating modes, communication, control authority, state transitions and constraints before investigating a change.
---
# 장비 도메인 지도

저장소 루트의 [docs/domain/overview.md](../../../docs/domain/overview.md)를 먼저 읽는다. 이 저장소의 도메인 모델은 가상 예제이므로 실제 장비 판단의 근거로 사용하지 않는다.

| 조사 대상 | 연결 Skill | 관련 지식 |
|---|---|---|
| 운전 모드·상태 | `operation-mode` | 시퀀스, 제어 권한, 재개 조건 |
| 통신 | `communication` | 통신 상대, 운전 모드, 이상 처리 |
| 이상·복구 | `error-recovery` | 인터록, 상태 전이, 제어 권한 |

- 관련 개념 간 의존성을 따라 필요한 Skill과 원본 사양을 읽는다.
- 기종·옵션·버전에 따라 다른 동작인지 확인한다.
- 제약, 불변 조건, 배타 조건은 원본 근거에서 확인한다.
- 도메인 지도는 탐색용이다. 상세 사양의 원본으로 간주하지 않는다.
