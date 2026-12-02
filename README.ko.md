# ask-the-decider

[English](README.md) · 한국어

예전 이름은 `decision-questionnaire`입니다.

혼자 내릴 수 없는 결정을, 답을 아는 한 사람에게 보낼 짧은 질문지로 바꿉니다. `ask-the-decider` 스킬은 사용자에게 보내는 일만 묻습니다. 누가 받는지, 무엇을 돌려받아야 하는지, 언제까지인지, 답을 어디에 쓰는지입니다. 그다음 받는 사람이 대화를 보지 않고도 답할 수 있는 질문을 씁니다.

- **사용자가 시험을 보지 않습니다.** 받는 사람만 아는 사실을 사용자에게 묻지 않습니다. 보내는 일만 묻고, 나머지는 에이전트가 직접 찾습니다.
- **질문마다 홀로 섭니다.** 질문에 필요한 맥락은 질문 안에 넣습니다. 그래서 답 대신 되묻는 질문이 오지 않습니다.
- **고른 답만 받지 않고 이유를 받습니다.** 선택 질문마다 "Why:" 줄을 남깁니다. 이유 없는 답은 의견이고, 필요한 것은 그 이유입니다.
- **선택지 밖의 자리를 남깁니다.** "기타", "모름", "빠진 선택지가 있는가"를 늘 둡니다.
- **결정은 사용자가 합니다.** 질문지는 조언을 구할 뿐, 투표나 허락을 받지 않습니다.
- **고리를 닫습니다.** 답이 오면 에이전트가 기록하고, 무엇을 정했는지 받는 사람에게 알리는 메모 초안을 씁니다.

## 생김새

```
받는 사람 → 돌려받을 것 → 빈칸 → 초안 → 점검과 다시 읽기 → 고리 닫기
```

| 참고 문서 | 정하는 것 |
|---|---|
| [framing.md](skills/ask-the-decider/references/framing.md) | 받는 사람, 돌려받을 것과 쓰임새, 정해짐·열림·밖의 틀, 시간의 틀 |
| [questions.md](skills/ask-the-decider/references/questions.md) | 질문 규칙, 약한 질문과 나은 질문, 회의 방식 |
| [template.md](skills/ask-the-decider/references/template.md) | 질문지 파일 양식 |
| [after.md](skills/ask-the-decider/references/after.md) | 답 기록, 결정, 받는 사람에게 보내는 메모 |

스킬의 한국어 전문은 [SKILL.ko.md](skills/ask-the-decider/SKILL.ko.md)에 있습니다. 에이전트는 [SKILL.md](skills/ask-the-decider/SKILL.md)를 읽습니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/ask-the-decider
/plugin install ask-the-decider@ask-the-decider
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/ask-the-decider
```

또는 [`skills/ask-the-decider/`](skills/ask-the-decider/) 폴더를 에이전트의 스킬 폴더에 복사합니다. Claude Code는 `~/.claude/skills/`입니다.

## 쓰는 법

이 스킬은 사용자가 직접 부릅니다. 에이전트가 스스로 시작하지 않습니다.

```text
$ask-the-decider 출시 지역을 정해야 하는데, 트래픽과 계약 조건은 고객사 운영 책임자만 알아. 그 사람에게 보낼 질문지를 만들어줘.
```

스킬이 하는 일은 다음과 같습니다.

1. 누가 받는지, 무엇을 돌려받아야 하는지, 언제까지인지, 어디에 쓰는지 묻습니다.
2. 찾을 수 있는 것은 찾고, 빈칸만 남깁니다.
3. 현재 폴더에 `questionnaire-<slug>.md`를 씁니다.
4. 받는 사람의 눈으로 읽고 사용자에게 보여 줍니다. 맥락 줄마다 정해짐, 가정, 열림 꼬리표를 답니다.
5. 답이 오면 기록하고 돌려보낼 메모 초안을 씁니다. 아무것도 직접 보내지 않습니다.

## 시험

```sh
python3 -m unittest discover -s tests
```

## 출처

규칙은 스킬 작업 묶음 동안 오너 한 사람에게 결정을 물으면서 정했고, 책 한 권과 대조했습니다.

- Andrew Harmel-Law, *Facilitating Software Architecture*, 4장 "The Architecture Advice Process", 12장 "The Art of Deciding"

주제가 아니라 보내는 일을 묻는다는 생각은 Matt Pocock의 [`mattpocock/skills`](https://github.com/mattpocock/skills)(MIT)에 있는 `to-questionnaire` 스킬에서 출발했습니다. 문장은 새로 썼습니다. 읽은 절, 실제로 겪은 일에서 나온 규칙, 미리 정한 규칙은 [sources.ko.md](skills/ask-the-decider/references/sources.ko.md)에 있습니다.

## 라이선스

[MIT](LICENSE)
