# Decision Questionnaire

혼자 내릴 수 없는 결정을, 답을 아는 한 사람에게 보낼 짧은 질문지로 바꿉니다.

Decision Questionnaire는 Claude Code, Codex 같은 코딩 에이전트용 스킬 `to-questionnaire`입니다. 에이전트는 내가 모르는 내용을 나에게 캐묻지 않습니다. 나에게는 보내는 일만 묻습니다. 누구에게 보내는지, 무엇을 돌려받아야 하는지, 언제까지인지입니다. 그다음 내가 아는 것과 받는 사람이 아는 것 사이의 빈틈을 겨냥해 질문을 씁니다.

[English](README.md) | 한국어

## 막아 주는 문제

- 다른 사람만 아는 사실을 에이전트가 나에게 캐묻는 일
- 질문 하나에 두 가지를 물어 답이 반만 오는 일
- 내가 직접 찾아볼 수 있는 것까지 질문지에 넣는 일
- 대화 밖에서는 뜻이 통하지 않는 질문
- 결정을 막는 질문이 목록 맨 아래에 있는 일

## 무엇을 얻는가

| 제공 기능 | 작동 방식 | 얻는 이점 |
|---|---|---|
| 보내는 일만 묻는 인터뷰 | 받는 사람, 돌려받을 것, 마감만 묻습니다 | 내가 실제로 아는 것만 답합니다 |
| 빈틈 거르기 | 나나 에이전트가 답할 수 있는 질문을 뺍니다 | 받는 사람의 시간이 그 사람만 아는 것에 쓰입니다 |
| 혼자 읽혀도 되는 선택지 질문 | 선택지마다 그것을 고르면 무엇을 할지 적습니다 | 답이 바로 결정이 됩니다 |
| 비동기·회의 두 방식 | 회의용에는 꼭 답해야 할 질문과 시간 배분을 표시합니다 | 문서 하나를 메일로도, 회의에서도 씁니다 |

## 작업 흐름

**Recipient → Return → Gap → Draft → Check** 순서로 진행합니다.

1. 누가 받는지, 그 사람이 무엇을 아는지 묻습니다.
2. 무엇을 돌려받아야 하는지, 언제까지인지 묻습니다.
3. 찾아볼 수 있는 것은 모두 찾아보고, 빈틈만 남깁니다.
4. 현재 디렉터리에 `questionnaire-<slug>.md`를 씁니다.
5. 돌려받을 항목마다 질문이 있는지, 질문마다 혼자 읽혀도 뜻이 통하는지 확인합니다.

## 설치

```sh
npx skills add robfold/decision-questionnaire
```

또는 저장소를 복제하고 `skills/to-questionnaire`를 사용자 skills 디렉터리로 복사합니다.

```sh
git clone https://github.com/robfold/decision-questionnaire.git
cd decision-questionnaire
mkdir -p ~/.agents/skills
cp -R skills/to-questionnaire ~/.agents/skills/
```

## 사용

이 스킬은 직접 불러야 합니다. 에이전트가 스스로 시작하지 않습니다.

```text
$to-questionnaire 출시 지역을 정해야 하는데, 트래픽과 계약 한도는 고객사 운영 책임자만 알아. 그분께 보낼 질문지를 만들어 줘.
```

## 경계

- 보내지 않습니다. 파일만 씁니다. 누구에게 어떻게 보낼지는 사용자가 정합니다.
- 주제 자체를 묻는 인터뷰는 하지 않습니다. 그 일은 의도 인터뷰 스킬이 맡습니다.
- 맥락, 마감, 받는 사람이 아는 것을 지어내지 않습니다.
- 설문 도구, 폼, 통계 기능을 만들지 않습니다.

## 출처

- Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)에 있는 [`to-questionnaire`](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire) 스킬을 다시 설계했습니다. "주제가 아니라 보내는 일을 묻는다"는 생각과 탐색용 질문지 형식을 가져왔습니다. 문장은 새로 썼습니다.

## 라이선스

MIT. Copyright (c) 2026 Matt Pocock, Copyright (c) 2026 Rob.
